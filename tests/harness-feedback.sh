#!/bin/sh
# Offline CLI check. Python is a reference oracle, not a runtime dependency.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
scripts=$root/skills/harness-audit/scripts
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd "$scripts/harness" && blood build -o "$tmp/harness")
cd "$tmp"
mkdir sessions
file=sessions/test.jsonl
jq -cn --arg cwd "$PWD" '{type:"session", id:"test", cwd:$cwd, timestamp:"2025-01-01T00:00:00Z"}' > "$file"
jq -c '{type:"message",timestamp:"2025-01-01T01:00:00Z",message:.}' >> "$file" <<'JSON'
{"role":"user","content":"DO_NOT_PRINT"}
{"role":"assistant","content":[{"type":"toolCall","id":"a","name":"codemode","arguments":{}}]}
{"role":"toolResult","toolName":"codemode","toolCallId":"a","isError":false,"details":{"calls":[{"name":"bash","status":"error","args":"DO_NOT_PRINT"},{"name":"read","status":"ok"}]}}
{"role":"assistant","content":[{"type":"toolCall","id":"b","name":"edit","arguments":{"path":"DO_NOT_PRINT"}}]}
{"role":"toolResult","toolName":"edit","toolCallId":"b","isError":false,"content":"ok","details":{"diff":"DO_NOT_PRINT"}}
{"role":"assistant","content":[{"type":"toolCall","id":"c","name":"read","arguments":{"path":"DO_NOT_PRINT"}}]}
{"role":"toolResult","toolName":"read","toolCallId":"c","isError":true,"content":"DO_NOT_PRINT"}
JSON
./harness feedback < "$file" > native.json 2> native.err
python3 "$scripts/sessions.py" summary --json --root sessions --since 2025-01-01 --until 2025-01-02 > reference.json
jq -es 'def counts: [.calls,.errors,.nested_calls,.nested_errors,.wrappers,.wrapper_errors];
    (.[0]|counts) == (.[1].rows[0]|counts) and (.[0]|counts)==[4,2,2,1,1,0] and
    .[0].ack.reread == 1 and .[0].ok_wrappers_with_errors == 1 and .[0].invalid == 0' native.json reference.json >/dev/null
printf 'DO_NOT_PRINT\n' >> "$file"
status=0
./harness feedback < "$file" > bad.json 2>> native.err || status=$?
test "$status" -eq 1
jq -e '.invalid == 1' bad.json >/dev/null
if grep -Fq DO_NOT_PRINT native.json bad.json native.err; then echo 'leak in feedback report' >&2; exit 1; fi
echo 'Feedback counts, error status and privacy checks passed.'
