# orchestrate declarations — the Windows TD (`C:\Users\v.argunov`) machine block (§2.1) with the §2 keys legend.
Read every session on Windows TD, at session open. the source: the declarations split, 2026-11-26 (DECISION-3, the hermitage-3d records round); adopted on Windows TD by the 2026-11-30 pull.

Keys read at session open: `briefs` (default brief folder; empty: the skill asks each session), `rounds` (unset: the brief folder; may name another directory), `bytecheck` (tool path), `byte-check` (standing answer always | never; unset: the skill asks), `obsidian` (vault).

### 2.1 Windows TD: `C:\Users\v.argunov`
- projects: TD, vasyapym.github.io, hermitage-3d.
- Machine facts (Mac and box): agent-jobs/MACHINES.md (the box's clone: `C:\Users\v.argunov\agent-runner\agent-jobs`). Read at session open, before the first build command or job filing.
- master clone: `C:\Users\v.argunov\Documents\GitHub\orchestrate`
- subagents: opencode-go/glm-5.3-flash only; every sub-agent runs on it; other models are chat models (relay targets), not sub-agent models (owner, 2026-11-13).
- powershell scripts: plain ASCII .ps1 files, no nested @() array literals (they flatten); count occurrences with IndexOf/LastIndexOf, never Split; PS 5.1 reads BOM-less .ps1 as ANSI, so no non-ASCII literals (owner, 2026-11-23). Native stdout through a pipeline re-encodes UTF-8 as cp1251/866 — byte-copy diffs via cmd `>` + UTF8.GetString, never `git diff | Out-String` (owner, 2026-11-23).
- python: PATH `python` is the Store stub (no version, exit 1); use `py` (3.13.13) — e.g. `py check.py ...`; the console echo may mangle non-ASCII in its output (cp866), the files on disk are fine (owner, 2026-11-30).
- obsidian: `C:\Users\v.argunov\Desktop\TD Vault git\`
- TD vault direction (owner, 2026-11-25): `Desktop\TD Vault git\` is the vault; `Documents\vasyapym-Vault` is a different local copy, not the target.
- briefs (any non-TD work): `C:\Users\v.argunov\Desktop\TD Vault git\03_briefs` (owner, 2026-11-20; path updated 2026-12-27, was `03-1_projects\briefs`). Brief numbering is one lineage across all brief folders.
- bytecheck: (unset)
- byte-check: never. The tool stays off; the salvage-integrate word-exactness diff (fidelity-diff) runs only when a reply's formatting must be rebuilt by hand (flattened paste); the owner can veto per round.
- byte-check economy (owner, 2026-11-25): advertised counts in generated deliverables are counted from the emitted bytes, never typed (the «41 строка» labels shipped beside 40-line blocks through two generations and a review pass; round-1 CORRECTIONS.md).
- «do as commits» (owner, 2026-11-25): the round's deliverable ships as per-commit «Было/Стало» files cut from the docs by script (pairs, per-file counts), one suggested commit message each, task number first.
- «do as commits» check (owner, 2026-11-25): after each owner application byte-verify the tree (Стало ×1, Было gone, no cross-commit mixing) and probe the file's EOL vs HEAD before the commit — a flipped EOL is a whole-file diff; fix = save in the file's original EOL.
- diff .md: always saved in the same folder as briefs.
- before-after: with every integration deliverable also save a «Было / Стало» .md beside the briefs: the same file region verbatim before and after, as copy-paste blocks without line numbers inside (owner, 2026-11-17).
- before-after format: find-and-replace list — small unique anchor (1–3 lines of current code) → replacement (anchor + change); a file rewritten ~80–95% ships as whole-file copy-paste (owner, 2026-11-24).
- git, per repo (owner, 2026-11-19, 2026-11-20): project trees (traktorodetal.ru's git, www3, every other project folder on this computer): never. mimo (`C:\Users\v.argunov\Documents\mimo`): normal git; the agent commits and pushes at session end. vasyapym.github.io: the agent commits and pushes at round close, without asking (§3.2). skill repos: the owner (jobs.md §1.6); vasyapym/orchestrate — the agent commits and pushes always (owner, 2026-11-23). security-lab (`C:\Users\v.argunov\Desktop\security-lab`; remote moved to `liquid-bb/security-lab` 2026-12-11): normal git; the agent commits and pushes automatically (owner, 2026-12-11).
- rounds: (unset)
