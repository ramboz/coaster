---
slice: 006-03 — install and capture on Copilot CLI
pass: reconciliation
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T19:16:07Z
prompt_source: review.py reconciliation (006-03), changed-files list replaced with git diff origin/main
---

VERDICT: pass

Reconciliation pass, one round. The deviation log matches the code, the evidence and the run logs: the build at 297 lines; the derived Copilot manifest with exactly four keys plus `skills` and `agents`; the hat brief's line; all five manifests at `0.2.0-pre.3`, with release-please and `release.yml` covering the Copilot one; the Copilot version per run, `gpt-6.1-sol` in both homes, the 63-skill budget warning with four coaster skills listed by name only, and the checker fix with the first summaries kept. The sweep's dispositions are credible: the deferred install note has a trigger and an inbox entry, and the no-change rows for the ADR, the release plan and the primer are accurate. Nothing is over-built; the frontmatter guard goes beyond AC 1's words but is logged and rests on ADR-0005's kill criterion. No principle violations, no new TODO, and the line bound is deferred with a trigger and a supersede note.

Issues, fixed after the verdict:
- The sweep had no row for the slice's own sources (the build, the hat brief, the two source manifests). Fixed: one row, pointing to the deviation log.
- The claim that Copilot reads `owner/repo@<ref>` as part of the repository's name had no record. Fixed: dropped from the deviation log and `learnings.md`; the `#` syntax now cites the frame's probe, saved as `<runs>/006-03/frame-ref-probe.log`, where Copilot passed a missing ref to `git clone --branch`.
- The "Docs beyond AC 9" bullet left out the ADR-0003 section's hat-brief wording. Fixed.
