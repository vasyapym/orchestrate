# questions — the wishes part of orchestrate

Before work starts and where it forks, this part asks the user what they want of the result — nothing else. The thinker decides whatever the user has not claimed (`thinker.md`), so a question here is the user's cheap chance to claim a decision, never a duty to make one: every question can be answered "the thinker decides". From grill-me it keeps three things — ask only what can be asked now, offer an answer with each question, never ask for a fact — and reverses the fourth: grill-me visits every branch; this part stops early, because every branch it leaves already has an owner. A few clicks, not an interview.

## What it asks

Wishes: what the result is for, how far it may go, how it should feel, what must stay, what matters most. Not means — libraries, structure, data shapes, algorithms, internal names, step order, tests — unless the task or the user's notes name them: means are the thinker's: your doubt about them rides in the brief as an open question — except a choice that is local and one commit undoes: decide it yourself and state it in a line (decision.md's rule); nothing rides.

Ask a question only if it passes all five:

1. **Open** — the task, the notes, `WISHES.md`, the declarations and disk do not settle it. A fact is looked up, never asked.
2. **A wish, not a solution** — its answers name what the result does or feels like for someone, never a thing to build. "Should a visitor grasp the product at once, or be drawn in first?" is a question; "a carousel or a still image?" is not.
3. **One click** — a few short options can answer it.
4. **Load-bearing** — different answers give different work. If every answer leads to the same brief, drop it.
5. **Not a shape** — a choice of architecture, pattern, data model or concept whose shape, name or meaning would be costly to take back is `decision.md`'s, never a question here. A genuine question about the result is not disqualified by touching a name — only by the cost of taking it back.

Zero questions is a valid result.

## When it runs

- **Round start** — after the restatement, before the thinker's brief, in the same call as the session's opening questions, after them (a second call straight after, if the tool will not take them together). A task with no room for wishes — a bug with a known symptom, a mechanical change — gets none: say so in a line, and no "More?" closes.
- **The user's word** — `/o-ask <notes>`, or the part asked for by name, at any time.
- **A turning point** — two only: the thinker's reply carries `ask:` lines; or you are about to choose between results on the user's behalf, and the task, `WISHES.md` and the thinker's decisions do not say which. The five tests still apply.

One call per moment: at most four wish questions, three at a turning point. Between two briefs, at most one call the user did not ask for. More comes only on the user's word — the closing question, or anything they write that asks for it. "Stop asking" ends the part for the round: `ask:` lines are then told with the divergences, not asked.

## The user's notes

Notes come with `/o-ask`, or sit in the task. Read them for two things and reword neither:

- **statements** ("dark, minimalist") are settled, whatever they are about — never ask them back;
- **doubts and named topics** ("not sure about the hero") get their questions first, ahead of any angle the user did not name.

Where the user does not know, do not press. Offer to have it shown first: "two or three directions, I pick". Wanting to choose is a wish; the directions are the thinker's.

## The angles

The thinker's, fixed. You supply the task's nouns and the options each angle describes; you add no angle of your own. Fill the budget with the user's named topics first; general comes before specific inside that group, then inside the remaining angles.

1. **aim** — when the task does not say what it is for, or for whom. "What should be better for <who> once this is done?" Options: two or three purposes the task could serve.
2. **reach** — "How far should this go?" Options: three steps, least to most, in the task's terms — the smallest change that does it / a clear step / rethink it freely.
3. **feel** — only where the result has a face: design, wording, tone, names the user will see. Few people have words for this, so ask by contrast: "Which is closer?" Options: two or three plain opposites from the task's domain (calm — dense, quiet — loud, familiar — surprising). End by inviting a reference: something they like, or cannot stand — a direction, not a thing to copy.
4. **keep** — only where something exists. "What must stay exactly as it is?" Several may be chosen; selected keeps stand, and "Thinker decides" among them covers only what is not selected. Options: things observed on disk, named as the user sees them.
5. **first** — "If only one thing could come out right, what?" Options: the parts the task or the thing itself names.
6. **spot** — a place or topic the user named. "<spot>: what should it do for <who>?" Options: the offer of directions and two effects on the person using it (to explain, to set a mood, to move to action — the two that fit the spot), four at most with "Thinker decides". Where the user said they are unsure, offer the directions up front in the question text ("if you like, I show two or three directions"); recommend them only where the user's words ask to choose.

At a turning point the angle is given: an `ask:` line is put as the thinker wrote it once it passes the five tests, the stop rule and the call cap — "as written" is not an order to forward an ineligible line or to invent a replacement; one that fails a test is recorded with why, not asked, and the thinker's choice stands. A choice between results is put as those results.

## One question, in the tool's form

A wish question:

- `header` — the angle or topic, a word or two.
- `question` — one sentence, in the language the session speaks with the user, in the user's words for things.
- `options` — at most four, "Thinker decides" among them. `label`: one to five words. `description`: what the user would notice in the result — never how it is made.
- The first option carries "(Recommended)". Recommend an answer only where the user's own words point to it, and quote them in its description: no quote, no recommendation. With nothing to quote, the first option is "Thinker decides (Recommended)" — "left to the thinker's taste; you see the result". Otherwise "Thinker decides" goes last.
- `multiple` — keep only.
- Never write an own-answer option: the tool adds it.
- A question whose options depend on another answer in the same call waits for the next call.

An `ask:` line becomes one question with two options: "As the thinker chose (Recommended)", described by the decision's own line; and the line's other answer, described by what the plan becomes. Nothing is added.

At round start and on the user's word, a call that asked at least one wish question closes with one more question — header "More?": "Want to be asked more about something? Choose or write it; otherwise the work starts." Options: "Enough, start (Recommended)", then up to three angles or topics the call skipped. Several may be chosen: a topic chosen alongside "Enough" still gets its follow-up — "Enough" ends the call only when chosen alone. What the user chooses or writes gets one more call of the same form. A turning point has no closing question, and a call with zero wish questions closes with a line, not a "More?".

## What the answers become

Straight after the call, write `round-<k>/WISHES.md` — beside the briefs when there is no round folder; one file a round, appended under a line naming the date and the moment:

- the user's notes, verbatim and whole;
- one line per answer: angle or topic · the question as asked · the answer as given — every selected option's label and description as shown, and any written words, in the user's language · your English rendering where needed, labelled yours · `settled` or `left to the thinker`.

Copy, do not interpret: a vague answer stays vague — reading it is the thinker's work. "I don't know" is `left to the thinker`. Then say in a line what was recorded and where.

- `settled` is a settled user decision — a fact; a reviewer is told it is not up for review; departing from it is a divergence (`thinker.md`).
- `left to the thinker` widens the thinker's bounds, and the topic is not asked again this round unless the user raises it. Mid-round, take the result nearest the thinker's stated reasons only where a stated reason distinguishes the results — say so, and carry the choice in the next brief to the thinker, if one follows. Where no reason distinguishes them, the choice stays the thinker's: leave it open, and if the work depends on it, stop for the thinker under the existing reopen rules.
- Not asked means unknown — never "the user does not care".

Every brief of the round that asks for judgment carries `WISHES.md` whole, by command, under facts. A later round on the same task carries the earlier file on as it stands and asks only what is new. An answer that contradicts a decision in force is the user's word (`thinker.md`): say what it retires before going on, and mark the retired entry in `WISHES.md` itself — a `retired by` note on its line; the answers themselves are never rewritten.

Run alone, outside a session, the part asks and returns the record in chat for the user to carry; no closer runs, and nothing else of the loop starts.
