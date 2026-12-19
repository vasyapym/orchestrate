---
description: take an orchestrate reply — inlines the reply part (core, reply)
---
!`cat ~/.config/opencode/skills/orchestrate/declarations/core.md`

!`cat ~/.config/opencode/skills/orchestrate/declarations/reply.md`

First act: arm the next paste — the reply arrives as a bare paste in its own message (or a reply-file path the owner gives); run the HARVEST command from the hand-over message only when the reply is already pending. Evals: with `weval` on PATH, if this fresh session has no enabled `round_id`, probe the same continuation with `weval orchestrate open --session "$OPENCODE_SESSION_ID" --locator "<same unique round identity>"` per `~/Documents/workflow-evals/docs/adapters/orchestrate.md` (disabled → no eval calls); when enabled, call `weval orchestrate receive` when the arrival/failure evidence is available and before cleanup, and `weval orchestrate dispose` once acquisition/version and integration decision are terminal (never rerun acquisition). $ARGUMENTS
