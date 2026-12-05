---
slice: 004-01 — the activation runs
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-05T01:36:17Z
prompt_source: review.py frame-critique (slice-01), four passes by one reviewer
---

VERDICT: pass

REASONING:
Third pass by the same reviewer. The frame holds up against the strongest attack. A8 now claims only what its check can show, the hat check can see a leak that comes after the first pick, and the earlier fixes stand.

ROUNDS:
- Round 1 (needs-changes). Primary: a cold, one-prompt run stands in for activation within the loop, but prompts 2 to 8 read as follow-ups to a conversation the runs never had. Secondary: "none" absorbed runs cut short by a low `max_turns`, and the eval flags were not grounded. The probe did not check that the fixture dossier reached the run. Resolved by:
  - every run being a new session, stated as a decision, with prompts that name the idea;
  - 004-02's check of counted coaster misses within the flow, using `history_file`;
  - the "cut off" class, run again with twice the turns;
  - the eval flags, grounded from `claude plugin eval --help` in 2.1.337;
  - a `file_exists` check on the fixture in the probe.
- Round 2 (needs-changes). Primary: A8 claimed the listing check reproduces a user's listing. `RCH-03` drops the least-invoked descriptions first, and a fresh profile with three packs can't show that; on the fallback, the counted runs would skew usage before the check. Secondary: a low `max_turns` could cut off a hat started after a competitor's pick, unseen. Resolved by:
  - A8 restated narrowly, with the check before any counted run and the headroom recorded;
  - prompts 5, 6, 9 and 10 kept at the default 10 turns, with any run cut short before an `Agent` call run again for the hat check.
- Round 3 (pass). Notes, folded in:
  - a run cut short after its first pick keeps that pick's class, with only its hat check marked incomplete;
  - the cost ceiling now leaves room for runs made again.
  Known residual, stated in A8: the listing branch of the six-or-three rule is unlikely to fire with only these packs, and the headroom figure is the measure Julien reads.
- Round 4 (pass), after Julien chose on 2026-12-04, before any run, to test coaster alone. The frame holds under that choice, which the spec states openly. Notes, folded in:
  - a coaster pick on prompts 9 or 10 is its own class, "over-reach", and does not count toward the six-or-three rule;
  - the hat check now covers direct starts only, and says so in the release plan, 004-02 AC 7 and refinement-todo;
  - two stale lines were fixed.
