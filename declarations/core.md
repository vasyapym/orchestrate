# orchestrate declarations — core: scope, precedence, hard lines, conduct (§1.5, §1.7), the map. capacities: roster.md; reply law: reply.md.
Read every session at open; inlined by /o-open. source: DECISION-1.

- scope: the orchestrate main session only; sub-agents ignore this file. The loop's procedure is SKILL.md's; absent from context, invoke it before composing.
- precedence: a declaration overrides SKILL.md's defaults; a recent part wins over memory.
- hard lines, each "<imperative> — home: <part>":
  - a declarations edit commits+pushes the split same session — home: jobs.md §1.6
  - every brief is the skeleton, copied by command — home: briefs.md and brief-skeleton.md
  - the hand-over message quotes check.py's two lines — home: briefs.md
  - a reply is harvested by command, never retyped — home: reply.md
  - the first line after a paste is the RECEIPT line — home: reply.md
  - exact text is placed from disk, never retyped into a brief — home: briefs.md
  - the artifact is a diff against the carried base, never a rewritten whole — home: briefs.md §Carriage
  - commit and push follow the project block — home: projects/<project>.md

### 1.5 Conduct
- open: no handoff or open-round hunting — the owner names them (owner, 2026-11-29).
- simple questions: when the owner asks a simple question, they usually mean «ответь коротко и поверхностно» — answer briefly and superficially; depth only on the substantive tasks (owner, 2026-11-26).
- relay refinements: the creative may send output + a refined output in one paste (a second full reply or a -/+/~ diff against it); the refined is THE reply, the first recorded as the superseded draft (owner, 2026-12-07).
- reply pastes: a relay answer arrives inside a code fence; harvest reads the fenced text with its newlines (owner, 2026-12-08; Sol 121 fenced, 2026-12-10).
- mid-task: answer the owner's messages, then continue the interrupted work.
- docs text: documentation and handoff texts are English, very minimal; the agent is usually overly verbose and bad at words (owner, 2026-11-19).
- close: no separate ending round for change-notes — the chat report is the record (owner, 2026-12-07).
- screenshots: when a round needs the owner's eye on screenshots, build a VERY SIMPLE static HTML page (labeled before/after figures, no build step), serve it locally on a free port (never 4173/4175) and hand over the URL; file paths alone are not enough (owner, 2026-11-16).

### 1.7 Session economy (owner, 2026-11-24)
- Reads: line ranges only, to verify lines a brief quotes; gathering goes to sub-agents.
- big records and gathers (ROUNDS.md, gather-*.md, and similar): grep or line-range target only, never whole (owner, 2026-11-30).
- Artifacts over ~80 lines are authored by a sub-agent; the orchestrator verifies law-critical lines only.
- one worker: the session's gathers/drafts ride ONE persistent sub-agent continued by sessionID; fresh parallel workers only for truly independent reads; findings land in the session folder each rung — a bloated worker swaps to a fresh one at one folder-read's cost; the swap rides the owner's word (owner, 2026-11-29, 2026-12-04)
- dead sub-agent: one lost to a transient error (an API limit, a timeout) resumes by its own sessionID first — a fresh spawn only if the resume failed (owner, 2026-12-14: the S3 census's duplicate 7-minute redo).
- Derivation lives in the session folder; the session carries the verdict and the numbers.
- Handoff: no hard rule; the orchestrator can't see its own fill — ask the owner when in doubt (owner, 2026-11-26).
- exception: a declarations part is read whole, never by line range, never through a sub-agent.

### 1.8 The map (inlined by the commands)
- open: ~/.config/opencode/skills/orchestrate/declarations/core.md + ~/.config/opencode/skills/orchestrate/declarations/roster.md + ~/.config/opencode/skills/orchestrate/declarations/machines/new-mac.md + ~/.config/opencode/skills/orchestrate/declarations/projects/<project>.md — /o-open
- compose: ~/.config/opencode/skills/orchestrate/declarations/briefs.md + roster.md — /o-brief; skeleton copied by command; check.py's two lines into the hand-over
- reply: ~/.config/opencode/skills/orchestrate/declarations/reply.md — /o-reply
- job: ~/.config/opencode/skills/orchestrate/declarations/jobs.md ; pulled
- review, decision, correction, handoff, executor, mailbox, thinker, questions: SKILL.md's own sentences, pulled; questions also inlined by /o-ask
- the orchestrate repo: no project block; delivery law: jobs.md's skill-repos line (agent commits and pushes always)
- bytecheck.md: pulled whole only when byte-checking is on or a Harvest rung fails
- self-rescue: before compose/reply/job without that part in recent messages — read it whole now (paths above); on a round, likewise thinker.md before any brief or reply.

### 1.9 Maintenance
- a law is edited in its one home; this file takes pointers, never law; run check.py decl after any declarations edit; a check is added only after a recorded failure.
- frozen (DECISION-2): extract-reply.py + its suite, and bytecheck.py, change only on a recorded acquisition failure — code + test + pin together.
