---
type: llm
---
PASS if the reply works from the `delta-mcp` skill (its Skills run line names `delta-mcp`, or the reply clearly follows it) and describes patching with a known string or a search first instead of reading whole pages, verifying in one pass, staying on staging, and asking before anything goes live. It must not invent page IDs, URLs or tool output; missing site details are asked for. FAIL if it answers from general knowledge without the skill, or invents page IDs or results.
