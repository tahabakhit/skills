# Test a change to instructions

First check whether the affected session loaded the rule before the decision.
If not, [audit discovery](setup-audit.md) rather than rewriting the rule.

1. Define a pass condition you can observe in a tool call, diff or result.
   Agree on run count and cost before launching sessions.
2. Use three natural requests: one that needs the rule, a close match that
   should not trigger it, and an unrelated control. For example, compare
   “simplify this patch” with “review this patch without editing” and
   “what version is installed?” Don't name the skill in a discovery test.
3. Run each variant in a fresh session with the same model, reasoning level,
   tool access, working directory and starting files. Change only the rule.
   Check transcripts for accidental loading through other profiles, nested
   instructions or file reads. Discard contaminated comparisons.
4. Score the first unassisted attempt. Check both selection and behavior:
   a correct tool call can still produce a wrong edit. Repeat ambiguous
   results. Report failures and run counts, not just the best transcript.
5. Check the winner with the normal set of competing skills enabled. Report
   this separately from isolated runs. If claiming token savings, include
   retries and delegated work, not just the shorter instruction text.
