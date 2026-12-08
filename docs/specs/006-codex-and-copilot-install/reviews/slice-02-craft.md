---
slice: 006-02 — install and capture on Codex CLI
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T15:55:31Z
prompt_source: review.py pr-review --richer-skill pr-review --non-interactive, changed-files context added, then a re-check by the same reviewer
substrate: shown
applied_skill: pr-review
shown_candidates: [pr-review:high-confidence]
shown_speculative_count: 108
---

VERDICT: pass

Craft pass, reached by one reviewer in two rounds, both pass. The second round re-checked the build guards added after round 1; it was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (pass). The Codex skills are a split of the one Claude render, not a second render, so the hosts' text cannot diverge; one definition writes both marketplace files; the drift guard compares the union of file sets across both trees and the root pointer; the release plumbing covers all four manifests. Nits:
  - Nothing compared the two source manifests' versions before a release, so a missed Codex bump would pass CI. Fixed in 9d2f1fa: the build fails on a mismatch.
  - The "same text as Claude" property was checked once, outside the repository. Fixed in 9d2f1fa: the build checks the rejoin on every run.
  - A skill with no packaged files crashed with an `IndexError`, and the `listed` one-liner was hard to read. Fixed in 9d2f1fa.
  - The "read each file whole" sentence is the last line of each Codex `SKILL.md`, per ADR-0005; only `capture` (93 lines) has been run, so watch `scout` (177 lines) in scope 2. Not changed.
  - The drift log lacked its baseline run. Fixed: the log now opens with it.
- Round 2 (pass). The three guards are correct: the rejoin check rebuilds the Claude text exactly for `render_skill`'s layout, and the version guard runs in `render()`, so CI's `--check` hits it. Nits: the no-section claim had no run (added to `ac1-guards.log` with a dummy skill); an invalid source manifest fails with a traceback rather than an `ERROR:` line (left, low priority); a stray line in the guards log (gone in the re-run).

Reconciliation notes: the build is 268 of ADR-0005's 300 lines, which leaves 32 for 006-03's Copilot package; the Codex manifest-keys check was not added, to keep that headroom; nothing validates the Codex package on PRs beyond `--check`'s byte comparison, since Codex has no `plugin validate`.
