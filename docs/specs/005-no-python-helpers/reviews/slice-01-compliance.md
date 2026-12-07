---
slice: 005-01 — coaster without Python
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-07T22:28:51Z
prompt_source: review.py implementation, then a re-check by the same reviewer
---

Compliance pass on a re-check by the same reviewer, not a fresh review.

First review (needs-changes). It found four problems:
- `scout`'s Output list still said "the link-check result". AC 3's search pattern has an underscore, so it missed the hyphen.
- `scout` has no web-search route when fetching fails, although AC 2 takes AC 1's refusal rule. This was not logged.
- AC 6 ran in Julien's own profile with `--setting-sources local`, not a fresh one. This was not logged.
- The record did not show Julien accepting Opus's wrong `tickmark` cell.

It also found smaller gaps:
- the text said nothing of a site the user declines out of many;
- local `OWN` sources had no route;
- sibling entries on a shared source had no tag rule;
- a leftover `scripts/__pycache__/` would trip the build's new guard;
- the inbox named `pre.14`.

Its notes also asked for the runs' full tool list, and for the read-only Bash calls to be put to Julien.

Fixes, in `0.1.0-pre.16` (33a51d5, e26f988):
- `scout` now says "source-check result".
- It reads a local source with the file tools.
- A site the user declines gives "refused", and "not run" is kept for a check that can fetch nothing.
- Tags go back per entry, in the "lane or round file".
- The text says why `scout` does not search instead.
- `README.md` matches.
- `CONTRIBUTING.md` covers the leftover folder. A probe in a scratch copy showed the guard firing.
- The evidence gains the 34-tool list and the AC 6 profile check.
- The deviation log gains the AC 6 profile and the web-search route.

Julien accepted three shortfalls at the review gate on 2026-12-07, answering "Accept all three" (1d4e436): the `tickmark` cell, the read-only Bash calls, and the missing web-search route.

Re-check (pass): all nine items were verified in the files. Notes left for reconciliation:
- `pre.16`'s `scout` changes have not been run yet.
- ADR-0004's mechanics are older than what ships, which `docs/architecture.md` carries.
- The inbox follow-ups wait for the next package change.
