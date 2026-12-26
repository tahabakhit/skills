"""Exercise the generated script with disposable files and fake services only."""
import os
import pty
import select
from pathlib import Path
import subprocess
import termios
import tempfile
import unittest

TEMPLATE = Path(__file__).resolve().parents[1] / "skills/walkthrough/templates/walkthrough.sh"
LIB = TEMPLATE.read_text().split("# STAGES:", 1)[0]
BASH = os.environ.get("TEST_BASH", "bash")

class WalkthroughTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = self.root / ".env"

    def run_script(self, script, answers="", status=0, *, interactive=False):
        env = {"HOME": str(self.root), "PATH": os.environ["PATH"],
               "TMPDIR": str(self.root), "NO_COLOR": "1"}
        if interactive:
            # Use the actual terminal checks. Only public test replies are
            # preloaded; no interactive test logs contain credentials.
            master, slave = pty.openpty()
            try:
                attrs = termios.tcgetattr(slave)
                attrs[3] &= ~termios.ECHO
                termios.tcsetattr(slave, termios.TCSANOW, attrs)
                os.write(master, answers.encode())
                result = subprocess.run([BASH, "-c", script], cwd=self.root, env=env,
                                        stdin=slave, stdout=slave, stderr=slave, timeout=5)
                self.assertTrue(select.select([master], [], [], 1)[0], "No terminal output")
                output = os.read(master, 8192).decode()
            finally:
                os.close(slave)
                os.close(master)
        else:
            result = subprocess.run([BASH, "-c", script], cwd=self.root, env=env,
                                    input=answers, capture_output=True, text=True, timeout=5)
            output = result.stdout + result.stderr
        self.assertEqual(result.returncode, status, output)
        self.assertNotIn("dummy_token", output)
        if status:
            self.assertNotIn("Setup complete", output)
        return output

    def test_confirmation_and_eof(self):
        for reply in ("y", "Yes", "YES", "yesterday", "yes please", "no", ""):
            self.run_script(LIB + 'confirm "Continue?"', reply + "\n",
                            0 if reply.lower() in ("y", "yes") else 1)
        for gate in ("pause", "confirm", "ask INPUT", "ask_secret TOKEN"):
            self.run_script(LIB + gate + ' "Prompt"', status=130)

    def test_example(self):
        script = TEMPLATE.read_text()
        self.assertIn("dashboard", self.run_script(script.replace('main "$@"', 'main --plan')))
        self.assertIn("terminal required", self.run_script(script, "y\ny\n", 1))
        example = script
        self.assertIn("Setup complete", self.run_script(example, "yes\nyes\n", interactive=True))
        self.run_script(example, "no\n", 130, interactive=True)
        self.run_script(example, "y\nno\n", 2, interactive=True)

    def test_plan_is_inert(self):
        preview = LIB + """
TITLE=Preview
probe() { touch probed; return 1; }
apply() { touch applied; }
stages() { stage required "Configure" probe apply; }
main --plan
"""
        self.assertIn("Configure", self.run_script(preview))
        self.assertEqual(list(self.root.iterdir()), [])

    def test_resume_rechecks_and_optional_refusal(self):
        script = LIB + """
TITLE=Resume
probe() { [[ -e ready ]]; }
apply() { echo applied >> calls; touch ready; }
stages() {
  stage required "Prepare" probe apply
  stage optional "Extra" pending optional
}
pending() { return 1; }
optional() { touch unexpected; }
main --resume
"""
        self.assertIn("1 optional skipped", self.run_script(script, "y\ny\nn\n", interactive=True))
        self.assertIn("Already satisfied", self.run_script(script, "y\nn\n", interactive=True))
        (self.root / "ready").unlink()
        self.run_script(script, "y\nn\n", 130, interactive=True)
        self.assertEqual((self.root / "calls").read_text(), "applied\n")
        self.assertFalse((self.root / "unexpected").exists())

    def test_unknown_state_blocks_action(self):
        self.run_script(LIB + """
TITLE=Unknown
probe() { return 2; }
apply() { touch unexpected; }
stages() { stage required "Prepare" probe apply; }
main
""", "yes\n", 2, interactive=True)
        self.assertFalse((self.root / "unexpected").exists())

    def test_remote_url_never_launches(self):
        for mode in (LIB + "remote=1", "SSH_CONNECTION=fake\n" + LIB):
            result = self.run_script(mode + """
wslview() { touch launched; }
open_url https://example.org/
""")
            self.assertIn("https://example.org", result)
            self.assertFalse((self.root / "launched").exists())

    def test_optional_ui(self):
        menu = 'choose REGION "Region" north south; [[ $REGION == south ]]'
        self.run_script(LIB + menu, "2\n")
        self.run_script(LIB + menu, "0\n", 130)
        self.run_script(LIB + 'plain=0; gum() { echo south; }; ' + menu)
        self.run_script(LIB + 'plain=0; gum() { return 1; }; ' + menu, status=130)
        self.assertIn("local-qr", self.run_script(LIB + """
remote=1 qr=1
qrencode() { cat >/dev/null; echo local-qr; }
open_url https://example.org/
"""))

    def test_no_implicit_secret_defaults(self):
        self.env.write_text("TOKEN='local-only'\n")
        self.run_script(LIB + 'ask_secret TOKEN "Token:"', "\n", 2)
        self.run_script(LIB + 'ask_secret TOKEN "Token:"; [[ $TOKEN == dummy_token ]]',
                        "dummy_token\n")
        self.assertEqual(self.env.read_text(), "TOKEN='local-only'\n")

    def test_atomic_upsert_and_local_reuse(self):
        self.run_script(LIB + """write_env OTHER safe
write_env KEY old
write_env KEY "can't"
ask KEY "Prompt" --local
[[ $KEY == "can't" ]]
""", "\n")
        self.assertEqual(self.env.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.env.read_text().count("KEY="), 1)
        self.assertIn("OTHER='safe'", self.env.read_text())
        before = self.env.read_bytes()
        for command in ("grep", "mv"):
            self.run_script(LIB + command + '() { return 2; }; write_env KEY replacement', status=1)
            self.assertEqual(self.env.read_bytes(), before)
            self.assertEqual(list(self.root.iterdir()), [self.env])

    def test_protect_ambiguous_inputs(self):
        for text in ('KEY="a$B"\n', "KEY=first\nKEY=last\n", "export KEY=first\n"):
            self.env.write_text(text)
            self.env.chmod(0o600)
            self.run_script(LIB + 'ask_secret KEY "Input" --local; write_env KEY "$KEY"', "\n", 1)
            self.run_script(LIB + "write_env KEY replacement", status=1)
            self.assertEqual(self.env.read_text(), text)

    def test_unsafe_destinations(self):
        other = self.root / "other"
        other.write_text("ORIGINAL=1\n")
        self.env.symlink_to(other)
        self.run_script(LIB + "write_env KEY replacement", status=1)
        self.assertEqual(other.read_text(), "ORIGINAL=1\n")
        self.env.unlink()
        self.env.touch()
        self.env.chmod(0o644)
        self.run_script(LIB + "write_env KEY replacement", status=1)
        self.assertEqual(self.env.read_bytes(), b"")

    def test_gh_target_and_stdin(self):
        stub = LIB + """
gh() {
  case $1 in
    api) echo tester ;;
    repo) echo org/demo ;;
    *) echo "$*" >> args; [[ $(cat) == dummy_token ]] ;;
  esac
}
"""
        self.run_script(stub + "set_secret org/wrong KEY dummy_token", status=2)
        self.run_script(stub + "set_secret org/demo KEY dummy_token", "no\n", 130)
        self.assertFalse((self.root / "args").exists())
        for fn in ("set_secret", "set_var"):
            self.run_script(stub + fn + " org/demo KEY dummy_token", "y\n")
        self.assertEqual((self.root / "args").read_text().splitlines(),
                         ["secret set KEY --repo github.com/org/demo", "variable set KEY --repo github.com/org/demo"])
        self.assertFalse(self.env.exists())

    def test_failed_gh_is_not_success(self):
        self.run_script(LIB + """
TITLE=CI
gh() { return 1; }
probe() { return 1; }
apply() { set_secret org/demo KEY dummy_token; }
stages() { stage required "Configure" probe apply; }
main
""", "yes\n", 2, interactive=True)
