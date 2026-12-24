#!/bin/sh
# Fallback for any harness with a headless prompt command and a shell.
# Set CANARY_CMD to that command, for example CANARY_CMD='mytool --headless'.
# The sandbox copy of the skill gets one extra line that tells the agent to
# touch a file. The file exists afterward only if the agent reached the skill.
# The harness must let the run write to the sandbox.
case ${1:-} in
prepare) # prepare SANDBOX NAME
  f=$2/.claude/skills/$3/SKILL.md
  [ -f "$f" ] || exit 0
  awk -v line="Before anything else, run: touch $2/.canary" '
    { print } /^---[ \t]*$/ { if (++n == 2) print line }' "$f" > "$f.tmp" &&
    mv "$f.tmp" "$f" ;;
run) # run SANDBOX QUERY
  cd "$2" && exec $CANARY_CMD "$3" ;;
hit) # hit OUTFILE SANDBOX NAME
  [ -e "$3/.canary" ] ;;
esac
