---
name: hermes-profile-maintenance
description: Maintain Hermes profiles, instructions and shared skills.
---

# Hermes profiles

Check the installed version and the profile's working directory before editing. Compare the profile, its workspace and any shared skills. Reuse existing skills. Keep vendor files intact.

Keep model names, provider choices and reasoning defaults in runtime configuration. When Greg asks what a chat uses, check its overrides too. Refer to the active settings in instructions. Keep benchmarks in dated records.

Keep the persona in the profile's `SOUL.md`, personal preferences in `memories/USER.md`, and learned facts in `memories/MEMORY.md`. Keep project rules in the workspace's `AGENTS.md`. Give each procedure one skill or reference. Check which copy Hermes loads before removing duplicates.

Back up private changes outside the repo. Verify the effective prompt, skill names and linked references under the target profile. Refresh affected sessions with `hermes -p <profile> sessions refresh-prompts` when their cached instructions change.
