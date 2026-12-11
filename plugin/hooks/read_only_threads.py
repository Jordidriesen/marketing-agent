#!/usr/bin/env python3
"""PreToolUse hook: the data-puller, researcher and drafter threads may only read through connectors.

Claude Code adds `agent_type` to the hook input for calls made inside a subagent; for a plugin
agent it is `<plugin>:<agent>`. For those three threads an MCP call is allowed only when its name
(or, for a generic "execute ability" tool, the ability name) has a read word and no write word.
Anything else is denied, so an unknown tool is blocked by default. Other threads and the main
thread are not touched. Standard library only.
"""
from __future__ import annotations

import json
import re
import sys

THREADS = {"marketing-agent:data-puller", "marketing-agent:researcher", "marketing-agent:drafter"}
READ = {"get", "list", "search", "read", "fetch", "find", "check", "inspect", "describe", "query",
        "discover", "compare", "estimate", "analyze", "analyse", "lookup", "whoami", "count",
        "download", "research", "scrape", "map", "crawl", "extract", "snapshot", "screenshot",
        "navigate", "wait", "status"}
WRITE = {"create", "update", "delete", "remove", "send", "publish", "schedule", "upload", "set",
         "add", "run", "execute", "save", "patch", "edit", "move", "merge", "submit", "activate",
         "deactivate", "enable", "disable", "restore", "manage", "import", "install", "trash",
         "apply", "write", "start", "stop", "cancel", "share", "invite", "generate", "duplicate",
         "copy", "rename", "replace", "close", "append", "register", "switch", "clear", "reply",
         "click", "type", "fill", "evaluate"}
# Read-only reports whose names contain a write word
EXACT = {"run_report", "run_realtime_report"}
GENERIC = ("delta_execute_ability", "mcp-adapter-execute-ability")


def words(name: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[A-Za-z][a-z]*|[A-Z]+(?![a-z])", name)}


def is_read(name: str) -> bool:
    if name in EXACT:
        return True
    found = words(name)
    return bool(found & READ) and not found & WRITE


def allowed(tool: str, tool_input: dict) -> bool:
    action = tool.rsplit("__", 1)[-1]
    if action in GENERIC:
        ability = str(tool_input.get("ability") or tool_input.get("ability_name") or "")
        action = ability.rsplit("/", 1)[-1]
    return is_read(action)


def main() -> int:
    try:
        event = json.load(sys.stdin)
        agent = event.get("agent_type")
        tool = str(event.get("tool_name") or "")
        if agent not in THREADS or not tool.startswith("mcp__"):
            return 0
        ok = allowed(tool, event.get("tool_input") or {})
    except (ValueError, AttributeError, TypeError):
        return 0
    if ok:
        return 0
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": f"{agent} is read-only: {tool} is not a known read call. "
                                    "Do not work around it; report it to the director.",
    }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
