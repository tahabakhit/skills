#!/bin/sh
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
hit) # hit OUTFILE SANDBOX NAME [REFERENCE_SKILL_MD]
  jq -ne --arg client pi --arg sandbox "$3" --arg name "$4" \
    --rawfile reference "${5:-/dev/null}" -f "$(dirname "$0")/../selection.jq" "$2" >/dev/null ;;
esac
