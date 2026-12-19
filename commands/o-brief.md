---
description: compose an orchestrate brief — inlines the compose parts (core, briefs, roster)
---
!`cat ~/.config/opencode/skills/orchestrate/declarations/core.md`

!`cat ~/.config/opencode/skills/orchestrate/declarations/briefs.md`

!`cat ~/.config/opencode/skills/orchestrate/declarations/roster.md`

First act: copy ~/.config/opencode/skills/orchestrate/declarations/brief-skeleton.md into the brief folder as `<n>-<slug>.md` by command, fill every `<…>` placeholder, run ~/.config/opencode/skills/orchestrate/check.py brief, and put its two lines (VERDICT and HARVEST) into the hand-over message. Evals: with `weval` on PATH, if this fresh session has no enabled `round_id`, probe the same continuation with `weval orchestrate open --session "$OPENCODE_SESSION_ID" --locator "<same unique round identity>"` per `~/Documents/workflow-evals/docs/adapters/orchestrate.md` (disabled → make no eval calls); when enabled, at the actual hand-over register it with `weval orchestrate handover` against that round; never infer it from check.py alone. The ask: $ARGUMENTS
