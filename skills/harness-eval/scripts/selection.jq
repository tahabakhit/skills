# Stream the headless client's events, retaining IDs, not command output.
# Exit 0/1 = hit/miss, 10 = attempted but failed, 11 = inconclusive.
def target: endswith("/" + $name + "/SKILL.md");

def path_signal:
  select(type == "string" and target)
  | ltrimstr($sandbox + "/") | ltrimstr("./")
  | if . == (".agents/skills/" + $name + "/SKILL.md") or
       . == (".claude/skills/" + $name + "/SKILL.md")
    then "attempt" else "unknown" end;

# A leading cat in a batch needs stronger evidence than the batch exit code.
# Reject additional operands, substitutions, redirects and pipelines.
def shell_signal:
  select(type == "string" and contains("/" + $name + "/SKILL.md"))
  | sub("^(/[^ ]*/)?(ba|z)?sh -l?c '(?<cmd>[^']+)'$"; "\(.cmd)")
  | if test("^(echo|printf)\\s") and (test("[;&|`$<>\\n]") | not) then empty
    elif test("^cat[ \\t]") then
      sub("^cat[ \\t]+(--[ \\t]+)?"; "")
      | . as $args
      | sub("[ \\t]*(;|&&|\\n)[\\s\\S]*$"; "")
      | (. != $args) as $compound
      | sub("^['\"](?<path>[^'\"]+)['\"]$"; "\(.path)")
      | if test("[\\s|&`$<>]") or (target | not) then "unknown"
        else path_signal | if . == "attempt" and $compound then "compound" else . end end
    else "unknown" end;

# Use the evaluator's source, never the potentially edited sandbox file.
def full_body:
  ($reference | rtrimstr("\n")) as $body
  | (if type == "array" then .[0].text else . end)
  | ($body != "" and type == "string" and (. == $body or startswith($body + "\n")));

def result($failed):
  if $failed == false then "success" elif $failed == true then "failed" else "unconfirmed" end;

def events:
  if $client == "pi" then
    if .type == "tool_execution_start" then
      {id: .toolCallId, signal: (
        if .toolName == "read" then (.args.path | if type == "array" then .[] else . end | path_signal)
        elif .toolName == "bash" then .args.command | shell_signal
        elif (.args | tostring | contains("/" + $name + "/SKILL.md")) then "unknown"
        else empty end)}
    elif .type == "tool_execution_end" then {id: .toolCallId, signal: result(.isError), output: .result.content}
    elif .type == "agent_end" then {signal: "done"} else empty end
  elif $client == "claude" then
    if .type == "result" then {signal: (if .is_error then "unknown" else "done" end)}
    elif .type == "assistant" or .type == "user" then
      .message.content[]? | objects
      | if .type == "tool_use" then
          {id, signal: (if .name == "Skill" and .input.skill == $name then "attempt"
            elif .name == "Skill" and ((.input.skill // "") | endswith(":" + $name)) then "unknown"
            elif .name == "Read" then .input.file_path | path_signal
            elif .name == "Bash" then .input.command | shell_signal
            else empty end)}
        # Claude can omit is_error on success. An absent result still stays pending.
        elif .type == "tool_result" then
          {id: .tool_use_id, output: .content,
           signal: (if has("is_error") then result(.is_error) else "success" end)}
        else empty end
    else empty end
  elif $client == "codex" then
    if .type == "turn.completed" then {signal: "done"}
    elif (.type == "item.started" or .type == "item.completed") and .item.type == "command_execution" then
      {id: .item.id, signal: (.item.command | shell_signal)},
      (select(.type == "item.completed") | .item
       | {id, output: .aggregated_output, signal: (if .status == "failed" then "failed"
           elif .exit_code != null then result(.exit_code != 0) else "unconfirmed" end)})
    else empty end
  else error("unsupported client") end;

reduce (inputs | events) as $event ({pending: {}};
  if $event.signal == "done" then .done = true
  elif $event.signal == "attempt" or $event.signal == "compound" then
    if $event.id then .pending[$event.id] = $event.signal else .unknown = true end
  elif $event.signal == "unknown" then .unknown = true
  elif $event.id and .pending[$event.id] then
    if .pending[$event.id] == "compound" and
       ($event.signal != "success" or ($event.output | full_body | not))
    then .unknown = true else .[$event.signal] = true end
    | del(.pending[$event.id])
  else . end)
| if .success then true
  elif .unknown or .unconfirmed or (.pending | length > 0) then null | halt_error(11)
  elif .failed then null | halt_error(10)
  elif .done then false
  else null | halt_error(11) end
