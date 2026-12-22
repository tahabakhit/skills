#!/bin/sh
# Claude Code adapter. Signal: a Skill tool call, or any tool call that reads
# /<name>/SKILL.md. Verified on 2.1.355 (2026-12-22).
# --setting-sources project,local and the memory switch keep user-level
# skills, CLAUDE.md and memory out of the run.
case ${1:-} in
run) # run SANDBOX QUERY
  cd "$2" && CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 exec claude -p "$3" \
    --output-format stream-json --verbose --setting-sources project,local \
    ${MODEL:+--model "$MODEL"} ;;
hit) # hit OUTFILE SANDBOX NAME
  jq -n -R -e --arg n "$4" '
    first(inputs | fromjson?
      | select(.type == "assistant") | .message.content[]?
      | select(.type == "tool_use")
      | select((.name == "Skill" and ((.input.skill // "") | . == $n or endswith(":" + $n)))
               or ((.input | tostring) | contains("/" + $n + "/SKILL.md")))) | true' \
    "$2" >/dev/null 2>&1 ;;
esac
