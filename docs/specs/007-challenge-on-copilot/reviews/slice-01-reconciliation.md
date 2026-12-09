---
slice: 007-01 — `challenge` on Copilot CLI, and the docs for three hosts
pass: reconciliation
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-09T02:46:36Z
prompt_source: review.py reconciliation
---

One pass by a `jig:reviewer` subagent, from `review.py reconciliation`, over the deviation log, the reconciliation sweep and the files they name, spot-checking the raw run logs.

**Verdict: pass.** All 12 deviation entries match the files and logs: the hats route in `skills/challenge/SKILL.md` and both host copies, the five manifests at `0.3.0-pre.1`, CONTRIBUTING's Versions paragraph, the inbox and refinement-todo entries, the three learnings, ADR-0005's struck open questions (allowed by the strike-and-date rule), architecture.md, host-parity.md and release.yml. `modelSelectionSource` is `session_inheritance` in pre1, pre4 and pre4-sonnet and `explicit_override` in Julien's run; the Claude Code round has four permission denials; the build is 297 lines; the branch is unpushed, so `0.3.0-pre.1` is unpublished. No over-building, all declared contract surfaces moved together, no principle broken.

**Bookkeeping notes, all applied before RECONCILED:**
- The ADR-index row was marked `updated` though only ADR-0005 changed: split into ADR-0005 `updated` and the index `no-op`.
- The status-board row read as if the close-out regeneration were done: reworded as pending.
- DoD items the slice already met were unticked: ticked.
- Deviation 11 named only the post-`ff327f3` README fixes: it now names every package-byte change since `069a481` set the version.
- Deviation 9's deferral had no sweep row: a `deferred` row for the run tools outside the repository was added.
- The sweep now states its diff base (`origin/main` at `616348b`).
- Deviation 7 now lists `head`; the AC 4 evidence says the Claude Code parent's `grep` read the dossier folder's `handoff.md`.
