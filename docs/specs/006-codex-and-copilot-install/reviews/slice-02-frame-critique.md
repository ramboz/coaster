---
slice: 006-02 — install and capture on Codex CLI
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T05:30:33Z
prompt_source: review.py frame-critique (006-02), two rounds by one reviewer
---

VERDICT: pass

Frame-critique pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). Primary: the slice put the Codex marketplace file only under `hosts/codex` and assumed `codex plugin marketplace add ramboz/coaster` would find it. jig and servo, the siblings with a documented GitHub install, commit a root `.agents/plugins/marketplace.json` pointing at `./hosts/codex/plugins/<name>`; shaper has no such pointer and documents no GitHub install for Codex. Codex's docs also name `.claude-plugin/marketplace.json` as a legacy path (ENB-16), and coaster's root has that file for Claude Code with a marketplace and plugin both named `coaster`, sourced `git-subdir` at `hosts/claude`. Codex could then reject it or install the six unsplit Claude skills, `challenge` included, and "`codex plugin list` shows coaster" could not tell the difference. 006-01 had probed only a local marketplace.
  - Folded in: AC 1 names `hosts/codex/plugins/coaster/`, `hosts/codex/.agents/plugins/marketplace.json` and the root pointer with local source `./hosts/codex/plugins/coaster`; AC 4 requires the cached copy to be the Codex package (`.codex-plugin/plugin.json` at the pre-release version, five split skills, no `challenge`, every file byte-identical to the build), and the verification table's step 2 matches; spec Current state describes both sibling layouts and A1 records the root pointer, the legacy path and why AC 4 checks the cache. `--sparse` was not adopted.
- Round 2 (pass). The frame holds: a local source in the root pointer also makes a `--ref` install take the package from the pushed branch, and AC 4 catches a fallback to the legacy file. Notes:
  - Which file Codex prefers when both root files exist is unprobed; run AC 4's cache check before the docs work so a surprise costs little.
  - Applied after the verdict: AC 1 now says the build writes the root pointer, AC 2 says `--check` covers both Codex marketplace files, and AC 8 lists both in `docs/architecture.md`'s module boundaries.
  - Known residual (ADR-0005 C5): nothing has shown the model reads the named packaged files from the plugin cache rather than a scratch folder; AC 6 and ADR-0005's kill criterion test it.
