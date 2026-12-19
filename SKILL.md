---
name: orchestrate
description: Run the hand-relayed loop between this coding-agent session and non-agentic specialist models in separate chats — you write briefs, the user carries them out by hand, replies return as captured message text or saved files. Use when the user types "orchestrate", asks to brief or consult a specialist, pastes a specialist's reply back, asks for the questions, decision, correction, review, byte-check, executor or hand-off part by name, asks to hand the session off or to pick up from a hand-off, or when this session's context is failing and the work must pass to a fresh session.
---

# orchestrate

The user relays briefs by hand: you write a brief for a separate specialist chat and acquire its reply from captured message text or a saved file, with chat transcription a degraded last resort. The specialist has no tools, no repository and no knowledge of this session — what is not in the brief does not exist for it. You own every read, write, decision and integration. Give the specialist judgment where the task leaves room, or a fixed execution contract where the transformation is settled; acceptance stays with you.

## Evals (default off)
With `weval` on PATH, at round start always probe `weval orchestrate open` per `~/Documents/workflow-evals/docs/adapters/orchestrate.md` at the round's own existing unique identity path (never a shared brief directory), and use that same locator for continuation. If disabled, make no further eval calls. When enabled follow that sheet: fresh handoff/reply sessions resolve the same continuation by locator; handover/receive/authority at actual boundaries; dispose once when acquisition/version and integration decision are terminal; `suspend` before a handoff; close rules and short receipt in the report. Evals never change brief/reply tools, cleanup or policy; on weval error mention once and continue.

## Open the session

Before any work, read the user's standing declarations root, `~/.config/orchestrate/declarations.md` — a symlink to `~/.config/opencode/skills/orchestrate/declarations/core.md`; core.md's map names every part and moment by absolute path, and the keys (`briefs`, `rounds`, `bytecheck`, `byte-check`, `obsidian`) live in the machine block, named by absolute path; if the root is missing or unreadable, fall back to reading the installed `~/.config/opencode/skills/orchestrate/declarations/core.md` directly and say so. Read the parts whole at their moments; nothing writes the root — adopted defaults are edited into their one homes (capacities: roster.md; keys: the machine block). A `references:` line may name read-only trees that are not the repository (name → path: a vendor or kernel copy, a sibling checkout); route questions about them through a sub-agent, cite what it finds as reference facts under the tree's name — never as repository facts — and write nothing there.

Role labels are free text, not a two-name whitelist. Keep `creative:` and `iterative:` as valid shorthand; accept `role: <label>; specialist: <name>; mode: <brief mode>` with optional memory and budget overrides. One specialist may fill several roles. Current instructions override standing defaults and round-close defaults, including consultation limits; a session-only choice is not a new standing default. Adopted defaults are written into their one homes, preserving unrelated declarations. Recommend `cleanup-after-yourself: yes` rather than adopting it; its evidence-retention boundary is in `bytecheck.md`.

If the session opens from a hand-off document, or the user asks to pick up earlier work, read `handoff.md` before restating the task: what the document carries is restated for correction, not asked again.

Restate the task and ask at most one round of questions, covering only what neither the user nor the file settles and what has no reasonable default:

- who plays each role needed this session, its brief mode and any undeclared limits;
- who applies the change: you, in the working tree, or the user by hand from a deliverable file — and so which trees you may write at all. Hand integration means every edit lands as a copy in the round folder, never in the tree;
- the folder for briefs (round folders go beside them unless `rounds:` says otherwise);
- which gates (tests, builds, baking and the like) close the round, and whether byte-exact checking precedes them — settled before the first edit, because a snapshot cannot be taken afterwards. If it is on, read `bytecheck.md` now;
- any consequential blocker without a reasonable default.

On a round, read `questions.md` before asking: where the task leaves room for the user's wishes, its questions ride in that same call, after these — the one kind asked although a default exists (the thinker decides); a task that leaves no such room gets none. In its interrogation mode the part goes on in further calls of its own: the one-round limit above binds the opening questions, not these. It runs again on the user's word (`/o-ask`) and at the turning points it names.

Say roughly how long each foreseeable gate will keep the user waiting, or that you cannot tell yet.

If the task turns on a choice of architecture, pattern, data model or concept that neither the repository nor the user has settled, and that would be costly to take back, read `decision.md` before the thinker's brief — the choice rides in that brief as its open question, framed as that file says, and is decided there — and again whenever such a choice surfaces later; a clear task skips it.

If the task is to stop something that keeps going wrong in the repository, or to make it easier for agents to work in, read `correction.md` before the first brief: it acts only on friction that has already recurred, and passes any choice still open to `decision.md`.

Then the round's first brief — always the thinker's, played by the Creative capacity: read `thinker.md` before composing it. A short task comes back done inside that one reply; a larger one comes back divided into heads that the later briefs are composed from. A simple question is not a round.

## Keep your own context small

Your session degrades as it reads: context fills, reasoning goes stale. Use sub-agents freely — to investigate (code, a reply's claims, gate timings) and to implement (apply integrated changes, run gates). Give them paths, not pasted content, and ask for findings with paths and line ranges, marked observed or inferred — no file dumps. A sub-agent's finding is a claim like a specialist's: confirm against disk what you act on. Decisions, the wording of briefs and the verdict on each reply stay with you — none of them delegated to a sub-agent; the thinker's decisions and division bind you as `thinker.md` says. Code enters a brief by copy from disk, by command or sub-agent; re-typing from memory paraphrases.

When you integrate, set the commit boundary before delegating: by default a sub-agent stops after each verified batch so the user can make its commit; a run spanning several batches needs an agreed policy in its brief naming the permitted batches, and the eventual commit enumerates those actually integrated. Do not promise per-batch commits while unpaused writes accumulate. Commit authority is the user's; preserve unrelated working-tree changes.

All of this slows the degrading; none of it stops it. When the context was compacted or is nearly full, the user repeats a correction, or you re-read what you have read — and when a round closes with new work to follow, or the user asks to hand off — read `handoff.md`: the work passes to a fresh session.

## Specialist capacities

The user declares who plays each; use those names afterwards. The numbers are observed defaults that a declaration overrides.

- **Creative** — complex tasks, architecture, visual decisions. No memory: every brief opens a fresh chat. Large input; small output (plan for about 400 lines a reply); hard output timeouts (10–15 minutes observed). So: generous context, staged replies.
- **Iterative** — review, debugging, bug-fix back-and-forth, general tasks. Keeps history within a thread; roomy output; input capped per thread, not per brief (about 80–90 KB in all). So follow-ups carry only what is new, you keep a byte count per thread, and a thread near its cap gives way to a fresh self-contained brief. Its tone runs harsh; harshness is not evidence.
- **Executor** — declared-shape rewriting against a frozen corpus with scripted verification. Read `executor.md` before its first brief. This is an execution mode, not a third memory profile; keep the declared specialist's actual limits. Decision and review briefs still ask for judgment, not mechanical compliance.

Place another specialist by the same properties: memory, input budget, output cap, timeouts, temperament. A free-text role names its job; the brief mode names its contract. Neither overrides the model's actual limits.

## Write the brief

Short where it speaks, thorough where it quotes.

- **Task** in a sentence or two. Less is better.
- **Why, not what — where judgment is requested.** Describe the situation and observations; do not smuggle a preferred solution into a decision or review brief. State settled user decisions as facts and say where judgment remains open. For an Executor, the declared transformation, templates and grammar are the task; quote them exactly under `executor.md`, with no implied freedom to redesign them.
- **Facts, assumptions, open questions — separated and labelled.** A fact was observed this session, on disk or in output; a decision the user has settled is a fact too; a reference tree's contents are reference facts. Your interpretation is an assumption and may be wrong: mark it or leave it out. Where sources disagree, show the disagreement.
- **Context and code on the thorough side**: relevant files whole or in generous excerpts, plus the history and earlier results the question touches — verbatim, labelled with path and whether current or superseded. Omit what is safely omitted; never the whole codebase. A thin brief costs a round of clarification; a generous one costs little.
- **Self-contained.** The reader remembers nothing: a continuation restates adopted decisions in full and carries committed files verbatim, never "as you wrote before" (follow-ups inside an Iterative thread excepted).
- **English**, whatever language the session runs in.

Start every brief from `declarations/brief-skeleton.md`, copied by command into the brief folder — fill its `<…>` placeholders, never edit its two verbatim blocks. Open every brief with the skeleton's texts, plus any line the user declared for that specialist:

> Answer as a chat model — no agentic operations. Do not run tools, commands or tests, and do not change any of your settings; an agentic session does all of that.

Close with an output contract — what to return, in what order; a size cap inside the capacity's output budget, and the time limit where one applies; what to trim first (commentary before artifacts); and the reply's shape, which is what makes harvest mechanical: first line `reply <n>-<slug>` (the phrase acquisition searches for); every artifact to be placed bounded by two unique marker lines the brief dictates — plain text on their own lines, blank-separated, such as `=== begin <name> ===` and `=== end <name> ===` — because a rendered copy keeps such lines and eats fences: fence the artifact inside them, never make the fence the boundary; where the transport eats line breaks, each artifact may be carried as one physical line between its marker lines, every break replaced by a literal marker the brief dictates, absent from the artifact (U+23CE, ⏎, has served) — decode it mechanically after the cut; an end sentinel that exposes a cut-off reply (`COMPLETE` unless the brief says otherwise). Then this line:

> Before answering, challenge key assumptions, consider a credible alternative, and check likely failure cases; give the requested output with concise rationale and any material uncertainties.

**Staging.** When one Creative reply cannot hold the result, split the work by deliverable, tell each brief which stage of how many it is and what the others cover, and write only the next brief; later ones are composed from the repository as it stands after integration. On a round the thinker divided, the split is its plan; you still write only the next brief.

## Hand it over

One brief at a time. Save it as `<n>-<slug>.md` in the session's brief folder — one brief per file and nothing else in it, so the user copies the file whole; round folders and other session files may live beside the briefs. The user chooses the folder; if none is named, create a new empty one outside any tree a gate, a byte-check or a sync client covers, say where it is, and use only it. If the folder already holds numbered briefs — from any project — continue at the next number; in a fresh folder, start at 1. Then tell the user, without echoing the brief into chat: path and size; the capacity it targets and why, in one line; whether it opens a new chat or continues an earlier brief's thread. Note the hand-over time: acquisition scopes its search by it. Wait for the reply or its file path. Evals enabled: at this actual hand-over register the request with `weval orchestrate handover` (adapter sheet; one brief file is one delivery and a retry returns the same `delivery_id`); never infer a hand-over from `check.py brief` alone.

## Take the reply

Acquire the reply once, by the ladder in `bytecheck.md`'s Harvest — it applies with byte-checking on or off — and work from its file: pass paths to sub-agents, cut and place accepted artifacts by command, never re-type a harvest. An acquired file proves received text, not upstream fidelity; identify transport repairs as your edits. Salvage-integrate, never trust wholesale: check each part against the repository and the requirements, keep what holds, correct or reject the rest. A verdict is input, not instruction — act on what you can confirm against the code and what serves the task. The thinker's reply is the one exception: its facts and artifacts are checked like any other's, and where its facts hold, its decisions and its division are instruction (`thinker.md`). For an Executor, acceptance follows the frozen contract and task verifier, not an improvised rewrite of either. A cut-off reply is not continued with "go on"; the next brief carries what arrived. Compose the next brief from the repository and validation results as they are, not as the reply claims. A reply that brings a costly-to-undo structure nobody chose — a new layer, dependency or pattern — is not integrated on its own say-so: that part waits on `decision.md`. Before you choose between results on the user's behalf, with nothing settled to say which, read `questions.md`: that choice is the user's or the thinker's, not yours.

Evals enabled: record each actual acquisition/failure with `weval orchestrate receive` when its evidence is available and before cleanup or replacement (normal paste, saved-file, capture-only, repaired, refinement and explicit failure; never rerun acquisition), and record authority decisions against the existing arrival without reimporting. Call `weval orchestrate dispose` once when the delivery's acquisition/version and integration decision are terminal; leave pending repair/refinement deliveries open until then.

## Close the round

1. **Thinker's close** (`thinker.md`): on a round the thinker led and did not deliver alone, one closing brief to it before the review pass — its verdict, and its improvements: made when few, listed when many. What it makes is integrated first, so the review pass covers it.
2. **Review pass** (`review.md`): a bug-finding brief over what the round produced, before any gate. By default one pass to the Iterative capacity; the user may name other reviewers or ask for several in turn. It looks for what would break, not for polish.
3. **Byte-exact verification** (`bytecheck.md`) after the last edit, where the user asked for it. Under hand integration it proves the tree untouched and renders the deliverable's diff book.
4. **Gates** — state the expected wait before launching each. Under hand integration they run after the user applies the change; say which you could not run.
5. **Evals enabled** (adapter sheet): finish known delivery decisions before closing; dispose any remaining terminal deliveries (add `--final` for finally undecided), then `weval orchestrate close --round ... --outcome ... --gate-result ...` before cleanup. Keep the actual gate result: required gates not passed/waived cannot be `delivered`; use a non-delivered outcome. Include the short receipt in the report.
6. **Report**: what was integrated and what rejected, where deliverables lie, gate results, blockers, validation you could not perform; on a thinker-led round, the thinker's decisions in a line each, and — where a closing brief ran — its list and `next` verbatim; and, in a line, anything the repository made go wrong a second time this session — the same correction from the user, the same kind of finding, the same wrong place searched — as a candidate for `correction.md`, named, not acted on.

`questions.md`, `decision.md`, `correction.md`, `mailbox.md`, `review.md`, `thinker.md`, `bytecheck.md`, `executor.md` and `handoff.md` sit beside this file; read each when its moment comes, not at the start — `mailbox.md` when the session opens on agent-jobs mailbox work and again at its close. Asked for only one of them, run it alone under the rules above.
