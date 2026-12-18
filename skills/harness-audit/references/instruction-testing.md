# Test an instruction change

Identify the first decision the instruction should affect. Choose an
observable pass condition and a side effect that would disqualify the
result. A staged review should report the staged bug and leave both
the index and working copy unchanged.

## Choose the comparison

| Question | Hold fixed | Change |
| --- | --- | --- |
| Is it discoverable? | Body, competitors and client profile | Description or discovery setting |
| Does it help after loading? | Task, tools and verified loading | One instruction or example |
| Is the skill worth loading? | Task and remaining catalog | Target skill absent, current or revised |
| Does the result transfer? | Fixture and skill version | Model or client, one at a time where possible |

If the rule never reached the decision, [check discovery](setup-audit.md).
A missing file read alone is inconclusive when the client injects content.

For selection, try a natural request, a close match that should stay out
and an unrelated control. Do not name the skill. Test command-only wiring
separately. Compare "simplify this patch" with "review this patch without
editing" and "what version is installed?".

## Keep the result interpretable

Use fresh sessions with equivalent starting files, working directory,
reasoning settings and tool access. Stay within the authorized run count
and cost. Discard runs contaminated by another installation or profile.
Record the model, client version and any differences you could not control.

Score the first unaided result. Record selection, task success and scope
violations separately. Repeat ambiguous outcomes and report failures and
run counts. Confirm isolated improvements with the normal competing skills.
Include retries and delegated work when claiming time or token savings.
