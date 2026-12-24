# Plan a reversible rollout

Identify the authoritative checkout, installed artifact, effective profile
and client version. Compare them before editing. Preserve local modifications;
do not overwrite a divergent installation. Record the exact prior revision,
settings and a private rollback copy outside discovery paths. Check for
shadowing and competing installations.

Specify what would block rollout, the first limited target and the rollback
trigger. Verify in isolation with the normal neighboring tools and one
negative case. Obtain authority for the target before applying anything.
Deploy only the tested changes. Reload in a fresh session, check discovery,
warnings and the actual behavior. Distinguish static, isolated and live checks.

If the trigger fires, stop expansion, restore only affected artifacts after
checking for intervening edits, reload and repeat the failing check. Record
the change or reversal and remaining uncertainty. Give harness-audit a time
boundary, comparable workload and follow-up criterion. Keep status applied
until real behavior is confirmed.
