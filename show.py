"""Print only what matters from Claude Code's stream-json output."""
import json
import sys

full = len(sys.argv) > 1 and sys.argv[1] == "full"

for line in sys.stdin:
    try:
        event = json.loads(line)
    except ValueError:
        continue
    if event.get("type") == "result" and event.get("is_error"):
        print("Game stopped:", event.get("result") or event.get("subtype"))
    if event.get("type") != "assistant" or event.get("parent_tool_use_id"):
        continue  # subagent chatter and tool results
    for block in event["message"]["content"]:
        if block["type"] == "text" and block["text"].strip():
            print(block["text"].strip().replace("```", ""), flush=True)
            print()
        elif full and block["type"] == "tool_use":
            detail = block["input"].get("subagent_type") or block["name"]
            print(f"  -> {detail}", flush=True)
