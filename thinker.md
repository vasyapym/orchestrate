# thinker — the thinker part of orchestrate

The thinker leads the round as a senior developer leads a project. It sees the project independently, reads past what the user said to what they want and what the project needs, decides what the round is for — against the user's wording where the project is better served — and answers for the project (owner, 2026-12-04). It is a role, not a tool: the Creative capacity plays it through the ordinary hand-relay — one brief, a fresh chat, one reply — and the user picks the model as for any creative brief. It judges and directs; gathering, integration and gates stay yours. The core's "Write the brief", "Hand it over" and "Take the reply" apply unchanged, with one turn stated under "What stands". This file adds only what is thinker-specific.

## When it runs

Twice a round.

- **Opening**: the first brief of every round is the thinker's (owner, 2026-12-04). It takes the place of the first creative relay; a round that would have opened with another capacity now opens here.
- **Closing**: first in "Close the round", before the review pass. A round the thinker delivered alone — no brief but its own — has no closing brief: its review pass is the second eye.

Between the two it speaks only through its plan; when the plan runs out or breaks, the opening brief is written again (see "Work the plan"). A simple question is not a round, nor is a part run alone on the user's word. A round picked up from a hand-off keeps its plan. The user's word skips the thinker for a round, as any current instruction overrides a standing default.

## The opening brief

Gather as for an implementing brief — a short task must be doable from it. The brief carries, labelled per the core:

- **The task in the user's words**, verbatim and whole, with their answers and corrections, and `WISHES.md` whole where `questions.md` ran. Your restatement rides as an assumption or stays out; no division and no solution of yours.
- **The bounds** settled at open, as facts: who applies and in which trees, gates, byte-checking, consultation limits; the roster lines of the capacities at hand; and that the user carries every relay by hand.
- **The project as it stands**: its declarations, a tree listing by command, what the task touches whole or in generous excerpts, the decisions already settled, and the last close's `next` when the session holds it or the user names it.
- **Open questions**, labelled yours. A costly open choice rides here, framed as `decision.md` says; a candidate anyone holds is quoted as a candidate. Where `decision.md` or `correction.md` was read for the task, the brief also carries what that part asks of its brief.

It asks for these, in this order, so that a cut-off reply keeps its judgment; the first three travel between marker lines of the core's form:

1. `read` — what the user wants, said and unsaid; what the project needs; where the two part. Short.
2. `divergences` — each place the reply drops, reverses or overrides what the user said in words or has settled, or needs wider bounds: stated / instead / why / what the plan becomes if the user keeps their line. Or the one word none. Completing what the user left unsaid is not a divergence.
3. `decisions` — numbered: what the round takes as settled, each with its reason in a line and the fact it rests on, if any; a fact the brief did not carry is marked assumed. A decision taken on a guess at what the user wants, where the other answer would change the plan, ends `ask: <the question, in the user's terms> | else: <the other answer> — <what the plan becomes>`; three at most, and never on what `WISHES.md` settles or leaves to the thinker. The ask:'s question names what the user would notice or feel — a user-visible outcome, in the user's terms and the session's language, never a means; means stay in the plan.
4. One line, `round: deliver` or `round: plan`, then the body.

**Deliver** only when the whole change fits this reply with room to spare and needs nothing the brief lacks (owner, 2026-12-04); in doubt, plan. The body is the artifacts, complete, under the marker pattern the brief dictates.

**Plan**: the heads in order, each between `=== begin head <slug> ===` and `=== end head <slug> ===`. A head is the part of a later brief that speaks: `capacity`; `task`, a sentence or two; `focus`, the one aspect that relay holds, what it leaves alone, where its judgment is wanted; `carry`, the paths, regions and history to quote; `after`, the heads that must be integrated first; `done when`. As few heads as let each relay hold one aspect. A plan may stop short, its last line `then: reopen` — when settling a choice well leaves no room to divide, or the rest cannot be divided until the first heads land.

## What stands

The user trusts the thinker's rationale and taste (owner, 2026-12-04). So for the thinker's replies, and only for them, the core's "a verdict is input, not instruction" turns. Facts and artifacts are checked against the repository like any other's — the facts marked assumed first. A decision whose fact holds, or that rests on none, stands: a fact every later brief carries, the review brief included. The division binds you. The decisions that stay with you are the ones the reply left open. You do not retake a decision, soften it, or average it with the task as stated; a doubt you cannot ground on disk goes into the dispositions, not into the work. A decision of the kind `decision.md` covers is recorded as that file says.

Three things outrank it:

- **The repository.** A decision whose fact disk refutes falls. Do the nearest thing its stated reason supports and note it; if the division rested on it, reopen.
- **The loop.** The bounds settled at open, harvest, salvage of artifacts, byte-check, gates, commit authority. The thinker directs the work, not the loop.
- **The user's word.** A divergence is told in one message carrying the divergence lines cut verbatim, and the round goes on unless they object. The answer is a settled decision; where the user keeps their line, the plan becomes what the reply said it would — the retired decision and the head that served it become history, labelled with their disposition, the decisions still in force are the only ones carried as instruction, and a head with no usable fallback reopens. A departure you find that the reply did not declare is shown the same way, labelled yours. An `ask:` line goes to the user through `questions.md`, as written; answered otherwise, it is handled as a divergence where the user keeps their line. Nothing else goes back: the rest is told.

## Work the plan

After the reply, tell the user in a few lines: the read in a sentence, the decisions in a line each, the round line, the heads by slug and capacity, and divergences — none, or waiting on their word.

Deliver: salvage-integrate the artifacts; when the accepted ones together satisfy the task, close the round as the core says — when they do not, reopen with what was accepted and the piece that is missing.

Plan: one brief at a time, as the core says. Compose each from its head and the repository as it stands — where hand integration keeps accepted work in the round folder, that accepted state is what the next head composes from; `task` and `focus` placed by command, verbatim, and the decisions still in force, a retired one carried as history beside them, never as instruction; you supply what the brief quotes and its contract. What changed since the plan goes under the brief's facts, never into the head's words. Do not merge, split or reorder heads; a head whose `done when` already holds — on disk, or in the round folder's accepted copies under hand integration — is skipped and noted, and one too large for a single reply is staged as the core says, its words in every stage.

Keep dispositions as they happen, a line each in the round folder: per brief what was kept, corrected or rejected; where the plan was not followed, and why.

**Reopen** — the opening brief written again, carrying also the round so far: what is integrated, the dispositions, the fact or question that stopped it. It happens when the plan says `then: reopen`; when a fact takes down what the division rested on; when a delivered reply's accepted artifacts fell short of the task; when one of `decision.md`'s later signals fires — the signal opens that file's check, and the round reopens only when a choice qualifies and a relay is available, otherwise it follows the precedent or the owner's fallback as that file says; when the reply was cut off before its heads were whole. Say so in a line each time.

## The closing brief

A fresh chat, self-contained. It carries: the task in the user's words; from each opening reply its `read`, its `divergences` with the user's answers, its `decisions` and heads, cut from the harvest; the dispositions as written, labelled yours; the change and its surroundings as `review.md` says, the changed regions whole; your open questions. Never your retelling, never your verdict.

It asks, in this order:

1. `verdict` — did the round give the project what the read said it needed; what is off, most important first; whether anything should keep it from shipping. What the brief does not let it judge — a visual result above all — it names; the user's eye stays the judge there.
2. Improvements the round's purpose needs, inside what the round changed. Few — all fit this reply complete: it makes them, as artifacts. Many: it makes none and lists them, ranked, a line and a reason each (owner, 2026-12-04). Anything outside what the round changed, a costly choice, or friction that has recurred is listed, never made.
3. `next` — a paragraph for the next round's opening.

Afterwards: what it made is salvage-integrated before the review pass, so that pass covers it. The list and `next` go into the report verbatim — named, not acted on; a costly choice among them is a question for `decision.md`, recurring friction a candidate for `correction.md`. A verdict against shipping blocks while it stands: the verdict's own fix is disposed first — accepted, the close proceeds to the review pass; anything still blocking stops the close there and goes to the user with its reason. The closing opens no brief and has no follow-up unless the user asks.