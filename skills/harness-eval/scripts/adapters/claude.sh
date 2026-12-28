#!/bin/sh
case ${1:-} in
run) # run SANDBOX QUERY
  cd "$2" && CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 exec claude -p "$3" \
    --output-format stream-json --verbose --setting-sources project,local \
    ${MODEL:+--model "$MODEL"} ;;
hit) # hit OUTFILE SANDBOX NAME [REFERENCE_SKILL_MD]
  jq -ne --arg client claude --arg sandbox "$3" --arg name "$4" \
    --rawfile reference "${5:-/dev/null}" -f "$(dirname "$0")/../selection.jq" "$2" >/dev/null ;;
esac
