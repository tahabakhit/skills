#!/bin/sh
# Synthetic command_execution fixture only. Verify with a sanitized live
# codex exec --json stream before relying on this selection signal.
case ${1:-} in
run) # run SANDBOX QUERY
  cd "$2" && exec codex exec --json --skip-git-repo-check \
    ${MODEL:+-m "$MODEL"} "$3" ;;
hit) # hit OUTFILE SANDBOX NAME
  jq -n -R -e --arg n "$4" '
    first(inputs | fromjson?
      | select(.type == "item.started" or .type == "item.completed")
      | select(.item.type == "command_execution")
      | select(((.item.command? // "") | tostring) | contains("/" + $n + "/SKILL.md"))) | true' \
    "$2" >/dev/null 2>&1 ;;
esac
