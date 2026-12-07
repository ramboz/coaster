---
slice: 005-01 — coaster without Python
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-07T22:29:01Z
prompt_source: review.py pr-review --richer-skill pr-review, then a re-check by the same reviewer
substrate: shown
applied_skill: pr-review
shown_candidates: [independent-review:high-confidence, servo:agent-loop:high-confidence, servo:autonomy-readiness:high-confidence, servo:quality-gate:high-confidence, pr-review:speculative]
---

Craft pass on a re-check by the same reviewer, not a fresh review. `shown_candidates` keeps the high-confidence tier and the applied skill. The other 121 speculative candidates are left out of this public record, because they are the other skills installed on the reviewing machine. The reviewer applied Julien's own `pr-review` skill: its SKILL.md and its references. `candidates` ran first, in full, and listed that skill only as speculative, so it was picked explicitly with `--richer-skill pr-review`.

First review (pass, with nits):
- `scout`'s Output list said "link-check result".
- The results had no case for a cut page with some parts quoted.
- "lane file" left out round files.
- `scout`'s no-workaround rule was worded differently from `name`'s.
- "all in one request" did not match A3.
- The check had no cost note.
- `name` gave no retry for GitHub's rate limit.
- Nothing showed the build's `scripts/` guard firing.
- The build docstring was badly wrapped, and `SKIP` kept leftovers.
- The inbox named `pre.14`.

Fixes, in `0.1.0-pre.16` (33a51d5, e26f988):
- the Output line;
- the "not checked" wording;
- "lane or round file", with per-entry tags;
- the no-workaround wording;
- a probe of the guard, in the evidence;
- the docstring;
- the inbox version.

Deferred to inbox items: "all in one request", the check's cost, and the GitHub retry. `SKIP` is left as it is, because AC 4's `git ls-files hosts/claude` check catches any committed file that is not Markdown or JSON.

Re-check (pass): each fix was checked in the files. Two optional nits remain for the next `scout` change:
- a sentence in step 3 whose reason after the colon now reads as if it covers the shared-source case;
- the guard's message, which could say to delete the folder.
