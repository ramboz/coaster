---
slice: 007-01 — `challenge` on Copilot CLI, and the docs for three hosts
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-09T02:37:03Z
prompt_source: review.py pr-review --richer-skill pr-review
substrate: shown
applied_skill: pr-review
shown_candidates: [pr-review:high-confidence]
shown_speculative_count: 108
---

One pass by a `jig:reviewer` subagent, with the installed `pr-review` rubric (architecture, QA, product, engineering practice; security and SRE skipped: no auth, I/O or runtime code), over the slice's changes against `origin/main` (`616348b`, `v0.2.0`), spot-checking the evidence against the raw logs.

**Verdict: pass.** One shared hats route serves both hosts with no build change (297 lines); all five manifests moved together; the release note covers all three hosts and keeps its re-run guard; the evidence's claims held against the logs (pre1's two `web_search` calls and `session_inheritance`, no hat path in a home or `hosts/copilot`, 0 missing lines in Julien's round).

**Nits, all applied in `6e4c76b`:**
- `PITCH.md`'s Claude-only skills line, and `CLAUDE.md` saying six skills for Codex: fixed.
- The refinement-todo Codex entry pointed at a trigger it no longer showed, and spec.md gave a different trigger: both now read the same.
- Mixed UTC and local dates: the spec, slice and release plan use Julien's local dates; the evidence keeps UTC clock times.
- "Pass no model of your own" untested where it matters: a `docs/inbox.md` item asks the next interactive Copilot run to read `modelSelectionSource`.
- The run tools outside the repository: `analyze.py`'s home and plugin flag could not fire in this setup, and `round_check.py` checks line presence, not contiguity. Recorded as deviation 9; the evidence's claims rest on separate per-path checks.
- The release note's hard-coded "five skills and no `challenge` yet": the refinement-todo Codex entry now says it changes when `challenge` returns.
- The evidence's "differs only in the five versions" for the rebased commit: now says its package differs only there.

**Strengths noted:** one route text for both hosts, each added leave-out based on an observed run; candid evidence, with placeholders for every private path; the `--agent` extras and the `task` model override written up as version-pinned host facts.
