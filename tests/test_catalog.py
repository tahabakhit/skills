"""Check the skill and prompt catalogs without running a model."""

import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PROMPTS = ROOT / "prompts"
README = ROOT / "README.md"
TRIGGERS = ROOT / "tests/triggers.md"
OUTCOMES = ROOT / "tests/outcomes.md"


def rows(path):
    for line in path.read_text().splitlines():
        if not line.startswith("| ") or line.startswith(("| ---", "| Skill |", "| Area |", "| Prompt |")):
            continue
        yield [cell.strip() for cell in line.strip("|").split("|")]


class CatalogTests(unittest.TestCase):
    def test_catalog(self):
        names = []
        for area, link, policy, purpose in rows(README):
            with self.subTest(link=link):
                self.assertTrue(area and purpose)
                self.assertRegex(link, r"^\[([a-z0-9]+(?:-[a-z0-9]+)*)\]\(skills/\1/SKILL\.md\)$")
                name = link[1:link.index("]")]
                names.append(name)
                directory = SKILLS / name
                self.assertTrue((directory / "LICENSE").read_text().strip())
                start, header, body = (directory / "SKILL.md").read_text().split("---\n", 2)
                self.assertEqual(start, "")
                self.assertTrue(body.strip())
                metadata = yaml.safe_load(header)
                self.assertEqual(metadata["name"], name)
                self.assertTrue(metadata["description"].strip())
                self.assertIn(policy, {"Automatic", "User intent", "Command-only"})
                self.assertIs(
                    metadata.get("disable-model-invocation", False),
                    policy == "Command-only",
                )
                # Codex reads invocation policy from a sidecar, not frontmatter.
                sidecar = directory / "agents/openai.yaml"
                config = yaml.safe_load(sidecar.read_text()) if sidecar.exists() else {}
                self.assertIs(
                    config.get("policy", {}).get("allow_implicit_invocation", True),
                    policy != "Command-only",
                    str(sidecar),
                )
        self.assertCountEqual(names, [p.name for p in SKILLS.iterdir() if p.is_dir()])

    def test_prompt_catalog(self):
        self.assertTrue((PROMPTS / "LICENSE").read_text().strip())
        names = []
        for link, example, purpose in rows(ROOT / "docs/prompts.md"):
            with self.subTest(link=link):
                self.assertRegex(link, r"^\[([a-z0-9]+(?:-[a-z0-9]+)*)\]\(\.\./prompts/\1\.md\)$")
                name = link[1:link.index("]")]
                names.append(name)
                self.assertEqual(example.strip("`").split()[0], f"/{name}")
                self.assertTrue(purpose)
        # Every Markdown file in the directory becomes a command, even a README.
        self.assertCountEqual(names, [p.stem for p in PROMPTS.glob("*.md")])
        self.assertFalse(list(PROMPTS.rglob("SKILL.md")))

    def test_standalone_prompts(self):
        for path in PROMPTS.glob("*.md"):
            with self.subTest(prompt=path.name):
                start, header, body = path.read_text().split("---\n", 2)
                self.assertEqual(start, "")
                metadata = yaml.safe_load(header)
                self.assertTrue(metadata["description"].strip())
                self.assertLessEqual(set(metadata), {"description", "argument-hint", "placement"})
                self.assertIn(metadata.get("placement"), {None, "append", "prepend"})
                # The plain-text guide documents one request slot and no other inputs.
                text, slots = re.subn(r"\$ARGUMENTS\b|\$\{@:-[^}]+\}", "", body)
                self.assertEqual(slots, 1)
                self.assertTrue(text.strip())
                self.assertNotRegex(text, r"/skill:|\bSKILL\.md\b|\$[@0-9{]")

    def test_standalone_handoff_contract(self):
        family = list(SKILLS.glob("harness-*/SKILL.md"))
        contracts = set()
        for skill in family:
            self.assertIn("(references/workspace.md)", skill.read_text())
            contracts.add((skill.parent / "references/workspace.md").read_text())
        self.assertEqual(len(contracts), 1)

    def test_local_links(self):
        docs = [README, TRIGGERS, OUTCOMES, *(ROOT / "docs").glob("*.md")]
        for doc in [*docs, *SKILLS.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                url = urlsplit(link)
                if url.scheme or not url.path:
                    continue
                target = (doc.parent / url.path).resolve()
                # A single installed skill cannot depend on sibling directories.
                base = ROOT
                if doc.is_relative_to(SKILLS):
                    base = SKILLS / doc.relative_to(SKILLS).parts[0]
                with self.subTest(doc=doc, link=link):
                    self.assertTrue(target.is_relative_to(base))
                    self.assertTrue(target.exists())

    def test_outcome_cases(self):
        names = []
        for name, request, outcome in rows(OUTCOMES):
            names.append(name)
            with self.subTest(name=name):
                self.assertTrue(request and outcome)
        self.assertCountEqual(names, [p.parent.name for p in SKILLS.glob("*/SKILL.md")])

    def test_trigger_cases(self):
        names = []
        for name, positive, near, unrelated in rows(TRIGGERS):
            names.append(name)
            with self.subTest(name=name):
                self.assertTrue(positive and near and unrelated)
                self.assertEqual(len({positive, near, unrelated}), 3)
                header = (SKILLS / name / "SKILL.md").read_text().split("---\n", 2)[1]
                if yaml.safe_load(header).get("disable-model-invocation", False):
                    self.assertEqual(positive, f"/skill:{name} {near}")
        self.assertCountEqual(names, [p.parent.name for p in SKILLS.glob("*/SKILL.md")])


if __name__ == "__main__":
    unittest.main()
