---
slice: 005-01 — coaster without Python
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-07T16:20:37Z
prompt_source: review.py frame-critique (005-01), two rounds by one reviewer
---

VERDICT: pass

Frame-critique pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). Primary: the slice treated a fetch through the host's agent as a first-hand reading that could confirm a claim, qualifiers included. The probe logs show the session never sees the page: the `web-fetch` agent runs on Haiku, reads the first 40,000 characters of a long page word for word and a summary of the rest, and evidence.md calls a summary second-hand. AC 5's planted faults could not catch a lossy relay. Secondary: the GitHub column at 50 results falls past the part read word for word; the probes' `--disallowedTools Bash` made "no Bash call" meaningless; the routing to the agent was instructed, not observed.
  - Folded in: the fetch returns word-for-word quotes and whether the page was cut, and the session model judges them; ADR-0004's six results; spec A5 (quote fidelity) with ADR-0004's third kill criterion; AC 5 plants a qualifier and a fixed-figure fault and checks results by hand against the page; GitHub at five results; Bash offered but not granted, with the tool list recorded; spec A6 on finding the route unprompted.
- Round 2 (pass). The frame holds: remove Python and check through the host's web tools. Findings applied after the verdict:
  - Nothing acted on "not confirmed": `frame` counts `grounded` tags and does not read the check's list. The draft now sends such an entry back to `unverified`, with the quote kept, as a recommendation for Julien's call at review (spec Decisions, ADR-0004 Open questions).
  - "Changed since" could hide a wrong figure. It is now only for running counts; a fixed fact that differs is "not confirmed", and AC 5 requires "broken" for the dead link and "not confirmed" for the other two faults.
  - AC 6 skipped now says the path a fresh user takes is untested.
  - Wording: the DoR no longer says the probes settled how Claude Code fetches, and the anti-horizontal-phasing line no longer promises "the same checks".
