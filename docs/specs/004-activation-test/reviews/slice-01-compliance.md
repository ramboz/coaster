---
slice: 004-01 — the activation runs
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-05T02:46:56Z
prompt_source: review.py implementation, then three re-checks by the same reviewer
---

Compliance pass on a third re-check by the same reviewer, not a fresh review.

First review (needs-changes):
- The blocker: AC 7's step read "pass" although two things AC 7 requires were never obtained. One was whether each coaster description is listed whole or cut short; the other was the length of everything else listed.
- Nits:
  - cases 05 and 06 carry no hat graders, and nothing recorded why;
  - A3 was unproven, and the hat graders were never shown able to fail;
  - `no-coaster-skill` required the `coaster:` prefix;
  - `classify.py` ignored hats on prompts 9 and 10;
  - turns were counted in a unit `max_turns` does not use;
  - the `--check` and search results were missing from the evidence.

Fixes (9103788):
- `/skill-doctor` and `/context` ran headless with the same package, and the record now answers "missing or cut short": none.
- A probe-only `zz-hat-grader` run settled A3.
- `no-coaster-skill` was widened.
- `classify.py` was corrected, and no class changed.
- A package-and-searches section and a deviation log were added.

First re-check (needs-changes): the AC 8 summary bullet was stale after AC 7's rewrite. Nits: the budget had no figure in one unit, the ratio range was off, the headless session's model and isolation were unstated, and the turns example contradicted its explanation. Fixed in 8fbc413:
- budget runs put the listing at about 12,000 to 13,000 characters, at most 45% of the default 1%;
- the AC 8 bullet was rewritten;
- the debug-log warning was dropped as evidence.

Second re-check (needs-changes): the record said no built-in description was dropped in any budget run, but `security-review` and `init` were dropped at the smallest budgets. Fixed in 06a9e82 with a column of built-in drops, and the drop order added to deviation 7.

Third re-check (pass): every departure from the spec is in deviations 1 to 8.
