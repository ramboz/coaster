---
slice: 004-01 — the activation runs
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-05T02:46:56Z
prompt_source: review.py pr-review --richer-skill pr-review, then two re-checks by the same reviewer
substrate: non-interactive
---

Craft pass on a second re-check by the same reviewer, not a fresh review.

> **Note, 2026-12-04:** this pass applied jig's bundled `pr-review` baseline, not Julien's own `pr-review` skill. The `candidates` step had not run, so jig dropped the `--richer-skill pr-review` pick, and `--non-interactive` turned off the check that stops the build there. The `prompt_source` above gives the command as run. See [slice 004-02's deviation 2](../slice-02-six-or-three.md#deviation-log-after-reconciliation).

First review (pass, nine nits): the record left the cost gap unexplained, though the traces explain it. Turns were counted across resumed queries. The hat graders were never shown able to fail (A3). `no-coaster-skill` required the `coaster:` prefix, and `classify.py` ignored hats on prompts 9 and 10. Four more: the dates' clock, the ceilings as run (38 + 52 USD) against AC 2's 105.5, the package and search results missing from the evidence, and `Task` against `Agent`.

Fixes (9103788):
- The cost is explained by the trace's last `result` event, and `classify.py` now reads it.
- A probe-only `zz-hat-grader` run showed the three hat graders and `no-coaster-skill` failing on a `challenge` run.
- `no-coaster-skill` was widened on prompts 9 and 10.
- `classify.py` classes a hat on prompts 9 and 10 as an over-reach. No class changed.
- Added: the clock note, the ceilings, the package section, the `Task` line and a deviation log.

First re-check (needs-changes): one blocker. The AC 8 summary was stale after AC 7's rewrite, and the budget was given in mixed units. Nits: the ratio range, the headless session's model and isolation, the turns example, and an unnamed commit. Fixed in 8fbc413:
- Budget runs with `skillListingBudgetFraction` and `SLASH_COMMAND_TOOL_CHAR_BUDGET` put the listing at about 12,000 to 13,000 characters, at most 45% of the default 1%.
- The AC 8 bullet was rewritten.
- The debug-log warning was dropped as evidence.

Second re-check (pass): one nit, the 10,000-character row's four skills, named in 06a9e82.
