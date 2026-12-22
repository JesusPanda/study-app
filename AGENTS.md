# Repository Agent Rules (`AGENTS.md`)

## STRICT RULE: Paid `GEMINI_API_KEY` — Use Antigravity Instead of Calling Models Over the API

- **NEVER** use `GEMINI_API_KEY` to call paid Google generative models (`gemini-4-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-3.*`, `gemini-2.5-*`, etc.) over the Gemini REST API for any task that can be done by Antigravity or delegated to Antigravity / T3 Code subagents (`invoke_subagent` / `delegate_task`).
- **ONLY** use `GEMINI_API_KEY` when the API itself is explicitly needed and approved (e.g., the zero-output-token Decisions API `v1beta/decisions` / `gemini-decision-2`, API-only endpoints Antigravity cannot perform, or runtime keys inside an app).
- Do not automatically run build commands; tell the user to run them.
