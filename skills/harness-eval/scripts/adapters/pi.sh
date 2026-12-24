#!/bin/sh
# Pi adapter. Pi has no skill tool: it reads /<name>/SKILL.md with a shell or
# read tool call, so the signal is a tool call whose arguments name that file.
# Verified on 1.11.0 (2026-12-22).
case ${1:-} in
run) # run SANDBOX QUERY (NAME is set by run-trial)
  cd "$2" || exit 1
  sp=$2/.claude/skills/$NAME
  if [ -d "$sp" ]; then
    exec pi -p --mode json --no-session -nc --no-skills --skill "$sp" \
      ${MODEL:+--model "$MODEL"} "$3"
  fi
  exec pi -p --mode json --no-session -nc --no-skills \
    ${MODEL:+--model "$MODEL"} "$3" ;;
hit) # hit OUTFILE SANDBOX NAME
  jq -n -R -e --arg n "$4" '
    first(inputs | fromjson?
      | select(.type == "tool_execution_start")
      | select((.args | tostring) | contains("/" + $n + "/SKILL.md"))) | true' \
    "$2" >/dev/null 2>&1 ;;
esac
