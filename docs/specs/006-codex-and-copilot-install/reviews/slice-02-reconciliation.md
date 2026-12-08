---
slice: 006-02 — install and capture on Codex CLI
pass: reconciliation
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T16:07:10Z
prompt_source: review.py reconciliation (006-02), changed-files list replaced with origin/main..HEAD, then two re-checks by the same reviewer
---

VERDICT: pass

Reconciliation pass, reached by one reviewer in three rounds. Rounds 2 and 3 were re-checks by the same reviewer, not fresh reviews. The generated changed-files list compared against a stale local `main`, so the prompt named the slice's own change set, `git diff --name-only origin/main..HEAD`, and added context the deviation log relies on.

ROUNDS:
- Round 1 (needs-changes). Most deviation-log claims matched the code and docs, with no over-build and no broken principle. Findings, all fixed:
  - The category bullet's throwaway probe and "the siblings use `Engineering`" had no evidence. Now `<runs>/006-02/ac1-category-probe.log` and `ac1-sibling-categories.log` (jig, servo and shaper on GitHub, read 2026-12-08) back them, with AC 4's install.
  - "Every `plugin.json` went from `0.1.0`" was wrong for the two new Codex manifests. Corrected.
  - The release workflow's install note was deferred inside an Updated row with no tracking. It is now its own Deferred row, tracked in `docs/inbox.md`.
  - The sweep had no rows for spec.md and ADR-0005, and spec 006's assumptions had no 006-02 outcome. Rows added; A1, A2, A3 and A5 have dated notes with ADR-0005's C1, C3 and C5 results.
  - Review residuals were not logged: the traceback on an invalid source manifest, and no Codex package validation beyond `--check`. Logged; the `policy` block is noted as the siblings' own.
  - "32 left" became 31 under the 300-line bound.
- Round 2 (needs-changes). All round-1 findings were fixed. New: A3's "no prompt" result was not marked as depending on Julien's settings, which A5 requires. Fixed in spec A3 and A5, verification step 4 and the evidence: sandbox, rule and skill approvals were off.
- Round 3 (pass). Two wording nits were applied: A3 now says the result "may not be" what a new user sees, and the "Spec 006 notes" bullet's reason matches the ADR-0005 sweep row.
