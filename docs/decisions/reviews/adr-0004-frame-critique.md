---
adr: 0004
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-07T16:20:37Z
prompt_source: review.py frame-critique docs/decisions/adr-0004-checks-use-web-tools.md, then a re-check by the same reviewer
---

Frame-critique pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

- Round 1 (needs-changes). Primary: Option C rested `scout`'s "stronger" check on a fetch through the host's agent being a reliable, first-hand verdict on whether a page says its claim. Untested: the agent runs on Haiku, a long page arrives cut with a summary that was wrong once, evidence.md calls a summary second-hand, and dated figures drift, so the check could approve bad citations or wear down good entries. No assumption or kill criterion covered it. Secondary: the GitHub column's count among fifty results rests on a summary. Non-blocking: "told to" wording; per-site prompts also apply to Option C.
  - Folded in: Context records Haiku, the cut and the summary's error; quotes judged by the session model; six results including "changed since" and "not checked"; A4 on quote fidelity with a third kill criterion; GitHub at five results by stars; "told to" fixed; per-site prompts listed for Option C.
- Re-check (pass). Follow-ups applied after the verdict: "changed since" is limited to running counts and a fixed fact that differs is "not confirmed", with both figures recorded; a cut page is read on where the fetch offers to, up to two more reads, and more than a quarter of sources ending "not checked" joins the second kill criterion; a refinement-todo entry on step 1's relayed grounding is part of spec 005's slice. From the parallel slice critique: a "not confirmed" result now sends the entry back to `unverified`, recorded as an open question for Julien before acceptance.
- Residual, accepted: AC 6 measures interactive prompts only for `name`, so how many sites `scout`'s check prompts for in default mode is unmeasured.
