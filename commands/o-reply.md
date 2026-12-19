---
description: take an orchestrate reply — inlines the reply part (core, reply)
---
!`cat ~/.config/opencode/skills/orchestrate/declarations/core.md`

!`cat ~/.config/opencode/skills/orchestrate/declarations/reply.md`

First act: arm the next paste — the reply arrives as a bare paste in its own message (or a reply-file path the owner gives); run the HARVEST command from the hand-over message only when the reply is already pending. Evals enabled: after harvest/receipt call `weval orchestrate receive` before cleanup, and `weval orchestrate dispose` at the integration decision (adapter sheet; never rerun acquisition). $ARGUMENTS
