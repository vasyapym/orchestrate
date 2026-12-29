# orchestrate declarations — briefs: the compose part (§1.2). Situation: composing a brief; audience: the relay specialist; caps: roster.md.
Read before composing a brief; inlined by /o-brief. Before ANY brief: read this file whole, with it open at compose time.
The two verbatim brief texts live in declarations/brief-skeleton.md alone.

First act: copy declarations/brief-skeleton.md into the brief folder as `<n>-<slug>.md` by command; fill its `<…>` placeholders; run check.py brief.

### Content
- ownership grant: one short sentence, "we own the codebase, rewrite freely", nothing more; no style lectures to specialists (owner, 2026-11-20).
- cite, don't paraphrase: when the owner's phrasing is clear, quote it, as phrases, not wholesale copy-paste; awkward paraphrasing only makes it worse (owner, 2026-11-15).
- no topic anchors: no topic fact lists («topic anchors») in briefs unless the owner asks; a creative reads them as desirable even when they are not instructions (owner, 2026-11-15).
- facts: gathered by a smaller model (the orchestrator's own tier, below the relay Creative), never trusted at 100%; the author is told to verify; Facts sections stay very minimal, the orchestrator is prone to verbosity (owner, 2026-11-19). Context quotes carry the evidence: the Facts list carries only what the quoted Context does not show and any source disagreement — never a restatement of quoted probes/tables/notes or a technique wish-list (owner, 2026-12-29).
- exact text never relays: text already on disk (drafted replacements, harvested artifacts) is placed by command from disk; a relay round-trip only re-exposes it to chat transport mangling.
- place quoted text by line ranges from disk, never content-extract; verify boundaries before check.py (owner, 2026-11-30).
- self-contained always: a continuation embeds the adopted decisions verbatim — a fresh chat must work (owner, 2026-11-24).
- Review briefs embed the reviewed code as generous excerpts — the reviewer reads the code in the brief, not file paths (review.md's law; owner, 2026-11-24).
- At each stage's moment its skill file is re-read before the brief is composed (the review pass → review.md, a decision → decision.md) (owner, 2026-11-24).
- continuations carry the draw's raw material too — the current state it edits (shipped values with numbers, the parked wording, the touched construction) and the code forms its artifacts price through (the cost model, the row shape, the lever mechanism), quoted from disk; the thread is a fallback, never a source (owner, 2026-11-24).
- a design rule keyed on geometry carries the geometry's emitted bounds (owner, 2026-12-09).

### Window
- window: the likelier a task runs long, the SHORTER the window: light 10–15 minutes, heavy 6–10; judged per brief (owner, 2026-11-14, after a full diagnosis reply was lost to the creative hard stop).

### Carriage
- diff-first carriage: edits to code the brief carries travel as a diff against it, context quoted exactly; whole files only for new/small files or when a diff saves nothing (owner, 2026-12-12: a two-file relay died on the output ceiling).
- code fragments in a reply's prose travel inside code fences (owner, 2026-12-03).
- reply carriage: ALL capacities carry the artifact between the markers as ONE physical line, every break replaced by the marker character the brief dictates (⏎ has served), decoded mechanically after the cut; the line travels INSIDE a code fence — a bare line loses dunders, angle tokens and bracket expressions to the render-copy cycle; the fence is transport, not artifact. A normal-text reply is the exception only for trivial asks with nothing to place (owner, 2026-11-14/23; the transport eats line breaks 4/4, 2026-11-23).
- whole-reply fence: the whole relay answer inside one code fence (owner, 2026-12-10; three bare pastes).
- you.com citation chips (owner, 2026-12-04; amended 2026-12-04, the fenced one-line contract proved clean): Sol/Sonnet ate a bare `[1]` in bare-text pastes only; under the standing one-line-in-a-code-fence contract no substitute is dictated — a specialist's own `[[1]]`-style self-citations are its decorations, ignored at integration, never decoded.

### Hand-over
- run check.py brief on the filled brief; quote its two lines (VERDICT, HARVEST) into the hand-over message; note the hand-over time — acquisition scopes its search by it.
