#!/bin/sh
# Codex adapter. UNTESTED: Codex was not logged in on 2026-12-22, so the event
# shape below is a guess (a command item that reads /<name>/SKILL.md). Run the
# selftest and one real trial after `codex login`, then fix this filter and add
# fixtures/codex.jsonl.
case ${1:-} in
run) # run SANDBOX QUERY
  cd "$2" && exec codex exec --json --skip-git-repo-check \
    ${MODEL:+-m "$MODEL"} "$3" ;;
hit) # hit OUTFILE SANDBOX NAME
  jq -n -R -e --arg n "$4" '
    first(inputs | fromjson?
      | select(((.item.command? // "") | tostring) | contains("/" + $n + "/SKILL.md"))) | true' \
    "$2" >/dev/null 2>&1 ;;
esac
