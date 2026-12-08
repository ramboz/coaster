---
slice: 006-03 — install and capture on Copilot CLI
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T19:07:34Z
prompt_source: review.py implementation (006-03), changed-files context added
---

VERDICT: pass

Compliance pass, one round. All ten ACs are met by the code and the recorded runs. The reviewer checked the run logs outside the repository: the build writes the specified layout and its guards fail when broken; `--check` covers the new files and fails on a one-byte change; all five manifests read `0.2.0-pre.2`, and release-please and `release.yml` cover the Copilot one; the installed copy's `diff -r` is clean and the clone holds `04ab49a`; all twelve delivery summaries show the content equal, the SHA-256 content id, the tail quoted and only the `skill` tool called; AC 6's run read no plugin file.

Issues, none of which overturns an AC, fixed after the verdict:
- The delivery checker looked for the skill-budget warning in the `.err` file, but Copilot writes it to the stdout `.jsonl`, so the AC 7 summaries showed no warning where the evidence said each home run had one. Fixed: the checker reads the stdout log for the skill list and warning, and the system prompt for the skills listed by name only, and was re-run on the same logs. The summaries now record each run's skill count (9 fresh, 63 home), the warning, and the four coaster skills listed by name only; the first summaries are kept as `.v1`.
- The evidence cited "AC 6's failed-read rule", which is 006-02's. Fixed: 006-03's AC 6 rules out only a plugin-file read, and the personal-file read is recorded under spec A5.
- "A user in the default mode would be asked" was not observed. Fixed: marked as expected, from the headless runs' need for an `--allow-tool` rule, and not tried.
- No log backed the Claude validate claim. Fixed: `preserved-claude-validate.log`, at `0.2.0-pre.3`.
- `docs/architecture.md`'s "a Claude-only brief", `README.md`'s hats sentence and `CONTRIBUTING.md`'s release step were stale. Fixed, with the craft and arch passes' same findings.
- The derived Copilot manifest copied every Claude key. Fixed: it keeps the four AC 1 names.

Reconciliation notes: Julien's Copilot home keeps coaster from the branch, and the undo waits on Julien; the README's install from `main` without a ref waits on the merge; A1 and ADR-0005's C1 hold on Copilot; the budget finding goes to scope 2; C6 holds on `gpt-6.1-sol` only, and C2 stays with scope 3; the build's line headroom is flagged ahead of the next build change.
