#!/bin/sh
case ${1:-} in
run) # run SANDBOX QUERY
  cd "$2" && exec codex exec --json --skip-git-repo-check \
    ${MODEL:+-m "$MODEL"} "$3" ;;
hit) # hit OUTFILE SANDBOX NAME [REFERENCE_SKILL_MD]
  jq -ne --arg client codex --arg sandbox "$3" --arg name "$4" \
    --rawfile reference "${5:-/dev/null}" -f "$(dirname "$0")/../selection.jq" "$2" >/dev/null ;;
esac
