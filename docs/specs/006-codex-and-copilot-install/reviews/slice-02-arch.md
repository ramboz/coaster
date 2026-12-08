---
slice: 006-02 — install and capture on Codex CLI
pass: arch
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T15:54:14Z
prompt_source: review.py arch-review --richer-skill arch-review --non-interactive
substrate: shown
applied_skill: arch-review
shown_candidates: [arch-review:high-confidence]
shown_speculative_count: 108
---

Arch pass: pass, round 1, no blockers, applying the installed arch-review skill's rubric. The slice moves spec 006's goal line on Codex, and everything it adds is laid out as Accepted ADR-0005 says. The whole-effort trigger for new top-level folders (`.codex-plugin/`, `.agents/`, `hosts/codex/`) fired and passes. No drift and no duplicate against 006-01 or 006-03.

Nits, and what was done after the verdict:
- Nothing compared the two source manifests' versions, so a missed Codex bump would pass CI while Codex keeps its old cache. The build now fails on a mismatch (9d2f1fa).
- `docs/architecture.md`'s coupling paragraph and the build mechanics named one package and one manifest; both now cover the Codex package and both source manifests.

Reconciliation notes: 268 of ADR-0005's 300 lines are used after the fixes, so 006-03 should plan its line budget up front; Codex choosing the root `.agents` marketplace over the legacy `.claude-plugin` one is verified only on 0.174.0; the README's install commands were tested only with `--ref`.
