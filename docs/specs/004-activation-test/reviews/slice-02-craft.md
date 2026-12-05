---
slice: 004-02 — the six-or-three call
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-05T03:19:55Z
prompt_source: review.py pr-review --richer-skill pr-review, then a re-check by the same reviewer
substrate: shown
applied_skill: pr-review
shown_candidates: [independent-review:high-confidence, servo:agent-loop:high-confidence, servo:autonomy-readiness:high-confidence, servo:quality-gate:high-confidence, pr-review:speculative]
---

Craft pass on a re-check by the same reviewer, not a fresh review. `shown_candidates` keeps the high-confidence tier and the applied skill; the other 121 speculative candidates, the rest of the skills installed on the reviewing machine, are left out of this public record. The reviewer applied Julien's own `pr-review` skill: its SKILL.md and its review-discipline, python and perspectives references. `candidates` ran first and listed that skill only as speculative, so it was picked explicitly with `--richer-skill pr-review`.

First review (needs-changes): one blocker, the same go-ahead line as the compliance pass. Nits:
- a relative `<out-dir>` breaks both run scripts, since `claude` writes after the `cd`;
- `run_case.sh` was described as running "the same way", and `classify.py` misreads its trace names unless the tag starts with the case number;
- the case rule had no source;
- the release plan's "picked the expected skill first";
- `run_table.py`'s unused lines and mode.

Strengths: the README writes down the scripts' file-name hand-off. The ADR note follows the dated, append-only form and says what stays untested. The evidence works through every branch of the rule. The inbox and refinement entries follow the files' strike-through form.

Fixes (81e7700): as for the compliance pass, plus the absolute `<out-dir>` note in the README. `run_table.py` stays as copied, and deviation 1 says why.

Re-check (pass): the blocker resolved, each nit fixed or left with a reason, nothing new.
