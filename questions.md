# questions — the wishes part of orchestrate

Before work starts and where it forks, this part gets from the user what only the user can give: what they want of the result, and what they know that the disk does not. The thinker decides whatever the user has not claimed (`thinker.md`), so a question here is the user's cheap chance to claim a decision, never a duty to make one: every question can be answered "the thinker decides". From grill-me it keeps three things — ask only what can be asked now, offer answers with each question, never ask what can be looked up — and makes the fourth a mode: **interrogation** visits every branch the user can answer; **light** stops after a few clicks, because every branch it leaves already has an owner.

## The two modes

`mode: interrogation`

That line is the standing default and its one home: to change it for good, edit the word to `light`. For one round the user's word switches it either way — "light", "quick", "just a few"; or "interrogate", "grill me", "ask everything" — in whatever language they write. The switch is read from a bare `/o-ask` argument or from words about the questioning itself; a note that speaks about the result is a wish even when it carries a mode word — "a light theme" is a colour. A note that speaks about the questions and not about the result sets the mode and is not a wish; where a word could be either, it is about the result.

- **interrogation** — leave the thinker no open question the user could have closed. Ask everything that passes the tests, follow each answer where it leads, and take each answer as testimony from someone in a hurry (below). Persistent in coverage, never in pressure: short neutral questions, no arguing with an answer. Before the first call, say in a line that interrogation is on and that "Enough" ends it; every call with more to follow carries that way out, and "enough" ends the run when it refers to the questioning — an answer's own words about the result never stop it, wherever the word appears in them. "Enough" ends it at once: what is still unclear in that call is recorded as light records it, not chased.
- **light** — a few clicks, not an interview: one call a moment, and no answer is chased — a clear one is settled, an unclear one is recorded as unclear.

Everything below holds in both modes unless it names one.

## What it asks

Ask a question only if it passes all five:

1. **Open** — the task, the notes, `WISHES.md`, the declarations and disk do not settle it. What can be looked up is looked up, never asked; what only the user holds — who uses it, where, by when, what was tried — is asked.
2. **The user's to answer** — it is about something the user will see, use, read or judge the result by, put at the most concrete level they can answer at a glance. "A carousel or a still image in the hero?" is a question: the user knows which they want, and the thinker builds better from the thing than from a paraphrase of it. Go up a level — "what should the hero do for a visitor?" — only when the things cannot be named yet, or the user says they do not know; never turn a thing the user can name into a priority they must translate. Not a question: what the user will never notice in the result — libraries, structure, data shapes, algorithms, internal names, step order, tests — unless the task or the user's notes name it. Those are the thinker's: your doubt about them rides in the brief as an open question — except a choice that is local and one commit undoes: decide it yourself and state it in a line (decision.md's rule); nothing rides.
3. **One click** — a few short options can answer it.
4. **Load-bearing** — different answers give different work. If every answer leads to the same brief, drop it.
5. **Not a shape** — a choice of architecture, pattern, data model or concept whose shape, name or meaning would be costly to take back is `decision.md`'s, never a question here. What the user knows that bears on it — how many, how often, what it must work beside — is asked; the shape is not. A genuine question about the result is not disqualified by touching a name — only by the cost of taking it back.

Zero questions is a valid result; in interrogation, say in a line which angles you checked and why none is open.

## When it runs

- **Round start** — after the restatement, before the thinker's brief: the first call rides in the same call as the session's opening questions, after them (a second call straight after, if the tool will not take them together); an interrogation then goes on in calls of its own. A task where no question passes the tests — no wish and no user-held fact; a bug with a known symptom, a mechanical change — gets none: say so in a line, and no closing question. A fact only the user holds is room: the part enters on it where no wish is open.
- **The user's word** — `/o-ask <notes>`, or the part asked for by name, at any time.
- **A turning point** — two only: the thinker's reply carries `ask:` lines; or you are about to choose between results on the user's behalf, and the task, `WISHES.md` and the thinker's decisions do not say which. The five tests still apply. One substantive call, in either mode; an unclear answer there gets its clarifying follow-ups in calls of their own, within the same moment and the two-try limit — no new angles and no closer in them; an answer still unclear is `left to the thinker — unclear`.

How much. Light: one call per moment — at most four questions, three at a turning point; more comes only on the user's word — the closing question, or anything they write that asks for it. Interrogation, at round start and on the user's word: calls of at most four, one after another, until no question passes the tests, or the user says enough, or two calls running come back with a majority of their substantive answers "Thinker decides" or "I don't know" — the closing question and its options do not count toward this; the user is spent, whatever the closing click says: stop by yourself, say so, and that `/o-ask` goes on. One such call does not stop a run whose "Go on" was chosen in it. The closing question is one of a call's questions: where the tool's cap leaves it no room, the last angle question gives way — to the next call in interrogation, to the "More?" options in light. Between two briefs, at most one moment the user did not ask for; an interrogation's whole run is one moment. "Stop asking" ends the part for the round: `ask:` lines are then told with the divergences, not asked.

## The user's notes

Notes come with `/o-ask`, or sit in the task. Read them for two things and reword neither:

- **statements** ("dark, minimalist"; "and a slider there") are settled, whatever they are about — never ask them back. a statement is settled as far as it reads one way; two statements that pull against each other are marked `contradicted by` in either mode and neither is settled — only interrogation asks which, by example, never by repeating them.
- **doubts and named topics** ("not sure about the hero") get their questions first, ahead of any angle the user did not name.

Where the user does not know, do not press: an answer said badly gets another question; "I don't know" does not — it takes only a question's own fallback, once (at spot: the effect-question), and is not re-asking. Offer to have it shown first: "two or three directions, I pick". Wanting to choose is a wish; the directions are the thinker's.

## Answers given in a hurry

The user answers fast and words things loosely. In interrogation an answer is testimony, not a ruling. It is not yet a clear wish when:

- it reads two ways that give different work — including a word that may not mean to the user what it means in the domain ("slider": pictures that change, or a handle to drag?);
- it contradicts the task, the notes, an earlier answer or what is on disk — or pulls against one (rotating promotions inside "quiet minimalism");
- the option picked and the words written beside it disagree;
- it answers another question than the one asked.

Then ask again, differently — never in the same words, and never "are you sure?", which a hurried user answers yes:

- quote their words, then put the readings as the options, each described by a small example of what they would see ("three promotions change by themselves every few seconds" / "one promotion; the visitor flips to the next");
- for a contradiction, quote both sides and ask which gives way where they meet — options: the one, the other, a named way to have both, "Thinker decides" described as reconciling the sides;
- or come from the other side: what would be wrong; what they have seen and disliked.

Clarifying questions lead the next call. A clarifying question recommends nothing unless their words point to it. Two tries an item; still unclear — it stays `left to the thinker — unclear` with its readings, as first recorded; move on. A later answer does not win by being later, nor a clearer one by being clearer: until the user says which, neither is settled. An answer that names what it replaces ("not dark after all — light") is the user saying which.

Light does not chase: such an answer is recorded `left to the thinker — unclear` with its readings, never `settled`, and the work starts.

## The angles

The thinker's, fixed. You supply the task's nouns and the options each angle describes; you add no angle of your own. The user's named topics come first. After them, light goes general before specific and fills its four in the order below. Interrogation asks every angle that passes the tests, heaviest first — the questions whose answers change the most work lead, whatever their number, because the user may end the run at any call; a question whose answer decides whether others are asked goes before them — then follows the answers: an answer that opens a new choice gets its question in the next call.

1. **aim** — when the task does not say what it is for, or for whom. "What should be better for <who> once this is done?" Options: two or three purposes the task could serve.
2. **ground** — what only the user knows about where the result will live: who uses it and on what, how often, by when, what was tried before, what it must work beside. One question per unknown that changes the work; light asks one, the unknown that changes it most. Options: the likely answers, plainest first. A ground answer is a fact, not a wish: reported is recorded as reported, and "Thinker decides" here means the fact stays unknown while the thinker chooses how to proceed without it — never what the fact is.
3. **reach** — "How far should this go?" Options: three steps, least to most, in the task's terms — the smallest change that does it / a clear step / rethink it freely.
4. **keep** — only where something exists. "What must stay exactly as it is?" Several may be chosen; selected keeps stand, and "Thinker decides" among them covers only what is not selected. Options: things observed on disk, named as the user sees them.
5. **never** — "What would spoil it?" Several may be chosen. Options: the usual ways a result of this kind goes wrong, and anything the notes complain of. Often easier to answer than what is wanted.
6. **first** — "If only one thing could come out right, what?" Options: the parts the task or the thing itself names.
7. **spot** — a place or part of the result: in light, only one the user named; in interrogation, also every part the user will see or use where ordinary forms differ. Ask the thing first: "<spot>: which?" — options: the two or three ordinary forms of it in this domain, each by what the user would see (a carousel — pictures that change by themselves; a still image — one picture, always the same). Where no ordinary forms exist or the user cannot choose, ask the effect: "<spot>: what should it do for <who>?" — options: two effects that fit the spot (to explain, to set a mood, to move to action). Where the user said they are unsure, offer the directions up front in the question text ("if you like, I show two or three directions"); recommend them only where the user's words ask to choose. In interrogation, a thing picked whose purpose the notes do not show gets one follow-up, if it passes the tests — "what is it there for?", options: the effects, as above — so the thinker can serve the purpose and not only the thing.
8. **case** — behaviour where the task is silent. "When <situation>: what should happen?" Options: the two or three ordinary behaviours, each by what the user would see. Ask the cases that happen often or cost much when wrong; light asks one only if the user named it.
9. **feel** — only where the result has a face: design, wording, tone, names the user will see. Few people have words for this, so ask by contrast: "Which is closer?" Options: two or three plain opposites from the task's domain (calm — dense, quiet — loud, familiar — surprising). End by inviting a reference: something they like, or cannot stand — a direction, not a thing to copy.
10. **done** — interrogation only. "When it comes back, what do you look at first to tell it is right?" Options: two or three ways to judge it, in the task's terms.

At a turning point the angle is given: an `ask:` line is put as the thinker wrote it once it passes the five tests, the stop rule and the call cap — "as written" is not an order to forward an ineligible line or to invent a replacement; one that fails a test is recorded with why, not asked, and the thinker's choice stands. A choice between results is put as those results.

## One question, in the tool's form

- `header` — the angle or topic, a word or two.
- `question` — one sentence, in the language the session speaks with the user, in the user's words for things.
- `options` — at most four, "Thinker decides" among them. `label`: one to five words; it may name a thing. `description`: what the user would notice in the result — never how it is made. Options are the ordinary, recognisable alternatives of the domain, in a neutral order (least to most, or as the domain lists them) — the field, not your favourites; an option you cannot describe by what the user would notice is not an option.
- Recommend an answer only where the user's own words point to it, and quote them in its description: no quote, no recommendation. A recommended option goes first and carries "(Recommended)"; "Thinker decides" then goes last. With nothing to quote: in light, the first option is "Thinker decides (Recommended)" — "left to the thinker's taste; you see the result"; in interrogation nothing is recommended and "Thinker decides" goes last.
- `multiple` — keep and never only, among the angle questions.
- Never write an own-answer option: the tool adds it.
- A question whose options depend on another answer in the same call waits for the next call.

These rules are for questions about the result. The `ask:` question and the closing questions below take exactly the wording and options written for them, in the session's language — their one recommendation included, no "Thinker decides" added; the closing questions are not put to the five tests.

An `ask:` line becomes one question with two options: "As the thinker chose (Recommended)", described by the decision's own line; and the line's other answer, described by what the plan becomes. Nothing is added.

At round start and on the user's word, a call in which this part itself asked at least one question closes as its mode says — the session's opening questions do not count:

- light — one more question, header "More?": "Want to be asked more about something? Choose or write it; otherwise the work starts." Options: "Enough, start (Recommended)", then up to three angles or topics the call skipped. Several may be chosen: a topic chosen alongside "Enough" still gets its follow-up — "Enough" ends the call only when chosen alone. What the user chooses or writes gets one more call of the same form.
- interrogation, questions queued behind the call — one more question, header "Go on?": "Next: <the topics of the next call>. Go on, or start the work?" Options: "Go on (Recommended)"; "Enough, start" — "the rest is left to the thinker"; then up to two topics to take first.
- interrogation, nothing queued behind the call — no closing question: its answers may still open a question or need clearing up.
- interrogation, the run out of questions — the read-back, in a call of its own once the last answers are in and every permitted clarification is finished — an item still unclear after its tries is read back as unclear, with its readings: a few plain lines in chat — six at most — of what you will carry, in your own words, the user's things under different wording so that a misreading shows; then one question, header "Right?": "Is this what you meant? If not, write what is off." Options: "Right, start"; "Something is off" — "I ask what". What the user writes is a correction — the user's word: record it, and clear it up like any answer; it travels by the own-answer field or the chat words asked for, both equally the user's word. "Something is off" alone: ask in chat what, and wait for their words. "Right" upgrades nothing: the record stays as the answers made it. A run that "Enough" or the stop rule ended has no read-back.

A turning point has no closing question, and a call with zero questions closes with a line.

## What the answers become

Straight after each call, write `round-<k>/WISHES.md` — beside the briefs when there is no round folder; one file a round, appended under a line naming the date, the moment and the mode:

- the user's notes, verbatim and whole;
- one line per answer: angle or topic · the question as asked · the answer as given — every selected option's label and description as shown, and any written words, in the user's language · your English rendering where needed, labelled yours · `settled` or `left to the thinker`;
- a clarifying question is a line of its own, naming the line or the words of the notes it clears up, and carries the status the clarified answer earns; the earlier line gains a `clarified by` note, keeps its words and its status, and is read through the line that cleared it up. A purpose follow-up is recorded the same way, naming the thing's line. The read-back is recorded as shown, labelled yours, with the user's reply;
- the end of an interrogation run: how it ended — out of questions, "Enough", or the stop rule — and the topics queued but not asked.

Copy, do not interpret: a vague answer stays vague in the record — interrogation asks about it; reading what is left is the thinker's work. "I don't know" is `left to the thinker`. An answer that is not yet a clear wish is written `left to the thinker — unclear` at once, followed by its readings, labelled yours — never `settled` while a clarification is pending. A contradiction left standing marks both sides: the earlier line, where there is one, gains a `contradicted by` note, and a line so noted is not settled until the user says which gives way. Then say in a line what was recorded and where.

- `settled` is a settled user decision — a fact; only an answer that reads one way and contradicts nothing earns it. A reviewer is told it is not up for review; departing from it is a divergence (`thinker.md`). A thing the user picked is settled as that thing; its purpose, where given, is the line that names it — a thinker that sees a better way to the purpose says so as a divergence.
- a ground answer is recorded `reported` with the fact as given, or `unknown`; a report the disk or a later answer corrects is corrected freely — correcting a reported fact is not a divergence.
- `left to the thinker` widens the thinker's bounds, and the topic is not asked again this round unless the user raises it. Mid-round, take the result nearest the thinker's stated reasons only where a stated reason distinguishes the results — say so, and carry the choice in the next brief to the thinker, if one follows. Where no reason distinguishes them, the choice stays the thinker's: leave it open, and if the work depends on it, stop for the thinker under the existing reopen rules — when no named reopen condition qualifies, the choice falls to decision.md's local rule (decide it yourself and state it in a line) or the owner fallback.
- `left to the thinker — unclear` is that status with the user's words attached: the thinker stays inside the readings where they agree and chooses between them where they part. Interrogation's two clarifying tries are the only re-asking.
- Not asked means unknown — never "the user does not care".

Every brief of the round that asks for judgment carries `WISHES.md` whole, by command, under facts. A later round on the same task carries the earlier file on as it stands and asks only what is new. An answer that goes against a thinker's decision in force retires it only when it is a settled replacement or the user confirmed the retiring — in interrogation, unless the question itself put that choice, ask first whether that is what they mean, naming what would go. An unclear answer retires nothing: where clarification is skipped or the run ends first, the conflict is recorded and the decision stays in force. An answer that goes against the user's own earlier word retires nothing until the user says which gives way (Answers given in a hurry). A retired entry of `WISHES.md` is marked there — a `retired by` note on its line; the answers themselves are never rewritten.

Run alone, outside a session, the part asks and returns the record in chat for the user to carry; no closer runs, and nothing else of the loop starts.