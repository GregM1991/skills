---
name: kody-portability
description: Use when comparing agent tools, adding a capability, or deciding what to share through Kody across providers and harnesses.
---

T3 Code is Greg's main workspace. Keep T3 orchestration and use each agent for its strengths. Greg wants to set up each integration once and reuse it from Claude, Codex, Antigravity and future agents. Treat a provider or harness change as a test of reuse. Recommend a migration only when Greg asks for one.

1. Start with a task Greg repeats. Identify what each agent would have to sign into, install, learn or build again. Check live Kody discovery, existing packages and actual harness access.
2. Prefer one upstream login, MCP registration or API integration in Kody where supported. Each authorised agent needs a way to reach Kody. Distinguish that connection from the upstream login. Keep permissions scoped and sensitive state isolated.
3. Put reusable deterministic steps, tests and instructions for using them with the shared package. Keep its history in the source repository. Use shared memory for durable preferences and thin local skills for discovery. Keep judgement, interactive controls and specialist features with the agent or T3. A separate service can supply a capability through Kody.
4. Verify that another authorised agent in a fresh session can discover and run the same operation without another upstream login, copied credentials, new server configuration or a rewritten script. Distinguish listed tools from successful workflows. Report gaps and the smallest useful next step.
