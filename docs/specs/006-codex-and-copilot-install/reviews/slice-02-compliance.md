---
slice: 006-02 — install and capture on Codex CLI
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T15:54:14Z
prompt_source: review.py implementation (006-02), changed-files context added for the stale local main
---

VERDICT: pass

Compliance pass, one round. All nine ACs are met, and the run logs outside the repository back the evidence: the build writes the five split Codex skills, both marketplace files and the root pointer; `--check` covers them and the 200-line limit fails the build; the install from GitHub at the branch, the cache diff, the skill listing and both `capture` runs hold; all four manifests read `0.2.0-pre.1`, and release-please and `release.yml` cover the Codex ones; the docs are updated; no committed file has a home path.

Notes, and what was done after the verdict:
- The term and path searches were recorded for the first two commits only; they are re-run over every commit the slice lands, before the DoD is ticked.
- The "same text as Claude" check was a one-off script; the build now checks it on every run (9d2f1fa), with a failing case in `ac1-guards.log`.
- A Codex skill with no packaged section crashed with a traceback; it now fails with an `ERROR:` line (9d2f1fa).
- README's "Codex CLI support is on `main`" holds once the branch merges; recorded in the deviation log.
- The release workflow's install note still gives only Claude Code's commands; left for the release that ships the new hosts, and recorded in the deviation log.
- Reconciliation notes: extra manifest fields; the marketplace `policy` and `category` follow the siblings; AC 6's `rg --files` listing; the challenge-round mention (ADR-0005 Consequences); 0.174.0's skill-roots table; `hosts/codex/.agents/plugins/marketplace.json` is built and drift-checked but was not installed from.
