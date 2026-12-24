# Check upgrades and retire unnecessary work

For an external finding verify the release, local build, active profile,
feature gates and actual task path. Record applicable, not applicable or
unknown and the evidence. A new upstream feature does not prove local use.
For drift trace source → installation → discovery → loading → effect.
Preserve local differences for review.

On a periodic review start with recurring failures or high-cost components.
Map each to the task it serves, owner, native alternatives and original
reason. Check for overlapping triggers, obsolete instructions and workarounds.
Low use alone is not grounds to remove a rare safeguard. Propose a reversible
removal and a matched regression case, including a failure path. Route a
controlled comparison to harness-eval when available. Do not uninstall.

After deployment compare the recorded change time with actual activation.
Check the affected task and neighboring behavior in comparable sessions.
Separate changes in workload, model, client and cost. Report denominators,
retries and scope violations, not just rates. Mark verified only if the
agreed checks passed; otherwise record insufficient evidence or recommend
rollback with the failing case. Diagnosis does not authorize rollback.
