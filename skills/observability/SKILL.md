---
name: observability
description: Add structured logging, metrics, durable failure state and health checks to services, background jobs, retries and unattended processes.
---

# Observability

A fresh operator must be able to tell what failed, why the system chose its next action and where work stopped.

1. List plausible failures before adding signals. Include invalid inputs, unavailable dependencies, broken state transitions, lock contention, partial writes and stale data.
2. Log decisions such as dispatch, guard rejection, retry and abandonment. Use the existing logger. Emit one structured record per decision with timestamp, event, correlation ID, reason and the values that drove the choice. Sample or aggregate hot loops.
3. Preserve the error and its cause for the caller. Distinguish a failed lookup from an absent record. Persist unhandled failure details atomically in the existing runtime or status directory. Include the time, phase, work ID, retry count and safe error details. Keep secrets, tokens, personal data and raw request bodies out of every signal.
4. For long-running processes, expose a cheap, read-only health endpoint or status file. Show healthy, degraded or down, recent work and the few counters that drive alerts.
5. Remove temporary debug output and unused metrics. Simulate a plausible failure in isolation. Verify that a fresh reader can recover the reason from structured logs and durable state, the caller sees the failure, and any health surface reflects the degradation.
