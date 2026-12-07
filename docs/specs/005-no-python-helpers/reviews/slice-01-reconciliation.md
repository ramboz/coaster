---
slice: 005-01 — coaster without Python
pass: reconciliation
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-07T22:37:45Z
prompt_source: review.py reconciliation, with its changed-file list rebuilt from origin/main..HEAD, then a re-check by the same reviewer
---

Reconciliation pass on a re-check by the same reviewer, not a fresh review. The prompt's list of changed files was rebuilt from `git diff --name-only origin/main..HEAD` plus the staged edits, because the generated one compared against a stale local `main` and listed earlier specs' files.

First review (needs-changes): no claim in the deviation log was false, and the Bash counts match the evidence tables. It found four gaps:
- the sweep left out `.claude-plugin/plugin.json`;
- the new read-only Bash learning said compound commands were refused, which the evidence contradicts;
- `name`'s third npm outcome, "unpublished", was not logged;
- an inbox item still gave the helpers' exposure as its example.

Its optional note asked for the doc edits beyond AC 7's list (`PITCH.md`, and the activation-test tools as a reason for the 3.9 floor) to be logged.

Fixes: all five were taken. The sweep row, the learning's wording, the fifth-page entry, a dated note on the inbox item, and a deviation entry for the two doc edits.

Re-check (pass): every changed path is accounted for, and the over-build, principles, contract-surface and engineering-practice checks are clean. One optional refinement was then made to the learning: most read-only commands ran, and one read-only `cd … &&` call was refused, for no reason the log gives.
