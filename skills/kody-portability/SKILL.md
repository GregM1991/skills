---
name: kody-portability
description: Use when comparing agent tools, choosing where to add a capability, or assessing what Greg would lose by switching LLM providers or harnesses.
---

Greg wants to keep the same capabilities when he changes providers or harnesses. Use Kody as the common interface.

1. Describe the task Greg needs to complete. Check what Kody exposes and which operations work on his installation.
2. Check two changes separately. What stops working if Greg changes the model provider? What stops working if he leaves the harness? Include saved state, authentication and any step where Greg takes control.
3. Prefer a Kody capability that any authorised harness can call. A separate service can do the work. Identify any dependency that would still require the original provider or harness.
4. State what works today, what needs setup and how to verify the same task from a second harness. Keep permissions scoped to each agent.
