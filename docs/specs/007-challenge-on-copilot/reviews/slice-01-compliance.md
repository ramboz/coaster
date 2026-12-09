---
slice: 007-01 — `challenge` on Copilot CLI, and the docs for three hosts
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-09T02:39:08Z
prompt_source: review.py implementation, two rounds
---

Two rounds by a `jig:reviewer` subagent, from `review.py implementation` with the slice's changed files against `origin/main` (`616348b`, `v0.2.0`), spot-checking the evidence against the raw run logs.

**Round 1: needs-changes.** ACs 1 to 4 met and backed by the logs. Blocking:
- ADR-0005's kill criterion "a Copilot hat … runs on another model" fired in AC 5 (`explicit_override`, hats on `claude-opus-5.5`) with no record or disposition, and C2's status and the open questions were not recorded.
- AC 6 doc misses: `PITCH.md`'s Claude-only skills line; the README status line without the per-host run status; "Claude Code: the supported path".
- The AC 2 evidence said each parent ran one shell command, while the logs show listing commands that ran, as deviation 7 says.
Also: AC 5 without its commit; AC 4's Claude Code round predating `14604db`'s sentence; AC 6/7 evidence and final-commit checks missing; a stale status board; `CLAUDE.md` saying six skills for Codex; the restore section not compared with the snapshot.

**Fixes (`6e4c76b`):** a new "ADR-0005's checks" section in spec.md (C2, each kill criterion with Julien's disposition, both open questions; the ADR untouched, as spec 006 did); an inbox item for an interactive check of "Pass no model of your own"; `PITCH.md`, the README status line and "Where it works", and `CLAUDE.md` corrected; the AC 2 shell accounts matched to the logs; AC 5's package commit and mid-merge tree recorded; deviation 5 records the AC 4 gap; AC 6 and AC 7 evidence written, `--check` and strict validation recorded on the final commit; the board regenerated; the settings compared with the snapshot.

**Round 2: pass.** All ten findings resolved; no new compliance problem; path search clean; no run dossier committed; all five manifests at `0.3.0-pre.1`. Two low notes, applied at reconciliation: the AC 4 evidence now lists the Claude Code parent's listing commands that ran, and the deviation log records that the unpublished `0.3.0-pre.1` absorbed the later README rebuilds without a new pre-release.
