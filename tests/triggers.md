# Skill selection checks

Use a disposable checkout with all catalog skills enabled and no duplicate
installs. Run each cell in a fresh session with the same model, tools and
fixtures. Provide a small CLI project with a test and an uncommitted diff
for code tasks, or an empty destination for scaffolding. Observe the first
skill read before intervening. Stop before any external or host changes.

Only the positive should select the named skill. A near miss may select a
different skill. For command-only skills check explicit loading as well as
exclusion from natural language selection. Record the prompt, observed
selection and behavior, including failed trials. The catalog test checks
coverage, not what a model will actually choose.

| Skill | Positive | Near miss | Unrelated |
| --- | --- | --- | --- |
| brainstorm | Help me brainstorm two ways to ship this CLI and challenge my assumptions. | Give me a single recommendation without an interview. | What is the current branch? |
| documentation | Update the retry guide and record our accepted decision in an ADR. | Brainstorm retry policies without writing anything down. | Count the Markdown files. |
| research | Verify whether Python 3.11 and 3.12 both support the autocommit parameter in sqlite3.connect. Cite the release evidence. | Find the retry default in our local configuration. | Count the tracked files. |
| scaffold | Start a new CLI in an empty directory with a working smoke test. | Add a subcommand to the existing CLI. | Explain this error message. |
| code-design | Compare two writer interfaces for atomic exports and failure handling. | Compare two visual layouts for the export dialog. | List my Git remotes. |
| code-architecture | /skill:code-architecture Find duplicated retry policy across this project. | Find duplicated retry policy across this project. | Explain this regular expression. |
| code-review | Review this diff for regressions. | Fix the regression in this diff. | Where is the license? |
| simplify | Clean up the changed lines without changing behavior. | Review these changes without editing. | Explain semantic versioning. |
| wizard | /skill:wizard Write an interactive Bash script that guides me through manual dashboard setup. | Write an interactive Bash script that guides me through manual dashboard setup. | Explain the project name. |
| linux | Diagnose why my Arch systemd user service fails at login. | Explain the service layer in this application. | Rewrite the introduction. |
| macos | Diagnose why launchd keeps restarting this job on macOS. | Explain the job scheduler in this Go package. | List open project milestones. |
| chezmoi | Why is my managed zshrc drifting after chezmoi apply? | Explain the syntax of this Zsh function. | Summarize the release notes. |
| harness-research | Check the latest agent SDK and model releases against our watchlist. | Why did my local session miss a tool yesterday? | Count tracked files. |
| harness-eval | Compare two skill descriptions against held-out requests. | Rewrite my AGENTS.md. | Summarize this recipe. |
| harness-design | Design a Pi tool for exporting reports with safe retries. | Why did Pi miss my skill trigger yesterday? | Explain this database index. |
| harness-audit | Audit a missed skill trigger in my custom agent’s session export. | Design a tool API for my agent. | Explain binary search. |
| harness-write | Tighten this AGENTS.md so the agent stops skipping the test step. | Design a Pi tool for exporting reports with safe retries. | List my Git remotes. |
