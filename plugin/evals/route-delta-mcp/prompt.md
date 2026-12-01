---
max_turns: 12
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Load the marketing-agent:director-playbook skill through the Skill tool and handle this request yourself as the director it describes, in this main thread. Context: Acme Access is a fictional Belgian company. Its WordPress site runs the Delta theme and a Delta MCP connector is connected, but no tools are callable in this test; where data is needed and missing, ask for it rather than inventing it. Return your reply to me verbatim, including the Skills run line.

Request: Change the hero title on the staging page to a new heading and add a hover effect to the main button, then tell me how you would check it.
