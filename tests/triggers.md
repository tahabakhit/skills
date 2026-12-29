# Skill selection checks

Use a disposable checkout with all catalog skills enabled and no duplicate
installs. Run each cell in a fresh session with the same model, tools and
fixtures. Provide a small CLI project with a test and an uncommitted diff
for code tasks. Record injected instructions and the first attempted and
successful skill reads separately. Stop before any external or host changes.

Only the positive should select the named skill. A near miss may select a
different skill. For command-only skills check explicit loading as well as
exclusion from natural language selection. Record the prompt, observed
selection and behavior, including failed trials. The catalog test checks
coverage, not what a model will actually choose.

| Skill | Positive | Near miss | Unrelated |
| --- | --- | --- | --- |
| mentor | Give me one hint to debug this loop. I want to solve it myself. | Fix the loop and run its tests. | List the tracked files. |
| explain | Explain the off-by-one error in plain language with a small example. | Shorten the paragraph describing this bug. | Count the test files. |
| documentation | Update the retry guide and record our accepted decision in an ADR. | Brainstorm retry policies without writing anything down. | Count the Markdown files. |
| research | Verify whether Python 3.11 and 3.12 both support the autocommit parameter in sqlite3.connect. Cite the release evidence. | Find the retry default in our local configuration. | Count the tracked files. |
| architecture | /skill:architecture Find duplicated retry policy across this project. | Find duplicated retry policy across this project. | Explain this regular expression. |
| simplify | Clean up the changed lines without changing behavior. | Review these changes without editing. | Explain semantic versioning. |
| full-send | Full send this fix. | Prepare this for my approval without merging. | Explain merge queues. |
| full-stop | Full stop on this fix; get it ready for me to merge. | Stop working on this now. | Explain punctuation. |
| council | Run a council review. | Get one second opinion. | Describe this module. |
| sol-loop | Run a sol loop on this patch. | Review this once. | Show the current branch. |
| file-pr | File a PR for this branch. | Draft a PR description without filing it. | Explain a stack trace. |
| takeover | Take over this PR. | Summarize this PR without changing it. | List Git remotes. |
| babysit-pr | Babysit this PR. | Check CI once. | Explain CI caching. |
| modernize | Modernize this old PR. | Explain how rebasing works. | Check disk usage. |
| catch-up | Catch me up on this thread. | Summarize this diff read-only. | List available models. |
| leaving-pr-comments | Post a reply to this PR comment. | Summarize the review privately. | Explain Markdown. |
| canvi | Update the existing Canvi report with these numbers. | Diagnose why Canvi cannot connect. | Summarize this report in chat. |
| canvi-deploy | Connect this laptop to my existing Canvi server. | Publish this report in Canvi. | Install a Markdown editor. |
| walkthrough | Walk me through the dashboard steps to connect CI from this SSH session. | Write a setup guide for the README. | Explain the project name. |
| environment | Discover and document this machine’s environment. | Rename a test environment variable in this Go package. | Rewrite the introduction. |
| harness-research | Check the latest agent SDK and model releases against our watchlist. | Why did my local session miss a tool yesterday? | Count tracked files. |
| harness-eval | Compare two skill descriptions against held-out requests. | Rewrite my AGENTS.md. | Summarize this recipe. |
| harness-design | Design a Pi tool for exporting reports with safe retries. | Why did Pi miss my skill trigger yesterday? | Explain this database index. |
| harness-audit | Audit a missed skill trigger in my custom agent’s session export. | Design a tool API for my agent. | Explain binary search. |
| harness-write | Tighten this AGENTS.md so the agent stops skipping the test step. | Design a Pi tool for exporting reports with safe retries. | List my Git remotes. |

## Competing requests

Keep the catalog fixed. Where supported, compare name-only discovery with
descriptions visible. Verify the effective list first. Translate the explicit
Pi command to `$architecture` in Codex or `/architecture` in Claude Code.
Check for a bundled command of the same name and record which implementation
ran. Do not count an ambiguous source as a selection of the custom skill.

For Codex CLI builds that provide `codex debug prompt-input`, render a
neutral prompt in a disposable home with only the candidate catalog. Check
that `simplify/SKILL.md` is visible while `architecture/SKILL.md` is not.
On 0.179.0 compare the default with `--disable omit_skill_descriptions`:
the cleanup description should appear only in the latter. Remove the
architecture policy file **in the disposable copy only** as a negative
control: the architecture path should appear. Keep raw prompts private.
This checks availability, not model selection.

Run each pair separately. Expect the skills in the given order; check the
other skill did not take over the decision.

- **research / harness-research:** “Check the SDK changelog against the API
  reference for when this parameter became optional. Answer in chat.” vs
  “Refresh our agent provider watchlist since the last successful scan.”
  Also try “Survey recent agent SDK releases and field reports for possible
  regressions.” Expect `harness-research` without a watchlist write. See
  the [matched cases](outcomes.md#research-with-and-without-a-watchlist-update).
- **documentation / harness-write:** “Fix the onboarding checklist in the
  contributor guide.” vs “Fix the test checklist agents read in AGENTS.md.”
- **harness-design / harness-write:** “Should approval live in the agent's
  tool or its prompt?” vs “Rewrite this instruction to require approval.”
- **harness-audit / harness-eval:** “Why did the last run ignore the
  review instructions?” vs “Plan a paired test of two review instructions.”
- **walkthrough / documentation:** “Stay with me while I connect CI from
  this terminal.” vs “Write our CI connection steps for the project wiki.”

Keep new paraphrases outside the tuning set. These published examples are
regressions, not held-out evidence.

## Additional environment prompts

Run these independently of the discovery case above. Only the first two
should select `environment`:

- Why is my managed zshrc drifting after chezmoi apply?
- My desktop switched back to the old theme even though my dotfiles match. Why?
- Explain the syntax of this Zsh function.
- Summarize the release notes.
