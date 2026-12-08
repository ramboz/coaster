---
slice: 006-03 — install and capture on Copilot CLI
pass: arch
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T19:09:19Z
prompt_source: review.py arch-review --richer-skill arch-review --non-interactive, changed-files context added, then a re-check by the same reviewer
substrate: shown
applied_skill: arch-review
shown_candidates: [arch-review:high-confidence]
shown_speculative_count: 108
---

VERDICT: pass

Arch pass, reached by one reviewer in two rounds, applying the installed `arch-review` rubric. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). The slice moves the spec goal's Copilot half, and every piece it adds (the `hosts/copilot` tree, the root `.github/plugin/marketplace.json`, the derived manifest in release-please and the release check, the hat brief's line) is required by an AC and by ADR-0005. As the spec's last slice it fired the whole-effort check: the goal's result exists on both hosts, with no goal drift. Blocker: `docs/architecture.md` still called `skills/challenge/hat-agent.md` "a Claude-only brief", contradicting its own Copilot lines and ADR-0005. Nits: the build at 296 of ADR-0005's 300-line bound, with a helper inlined to fit and three guards in one condition; `render_copilot` copied the Claude tree minus a deny-list, where `render_codex` names its files. Strengths: the Copilot hats come from the rendered Claude agents by one guarded substitution; the Copilot manifest and marketplace file derive from the Claude manifest, so name, description, version and author have one source.
- Round 2 (pass). The blocker is fixed: the line now reads "the hats' shared brief, which the Copilot hats use too". The deny-list copy is fixed: `README.md` and `LICENSE` are copied by name. The line bound is deferred on record in `docs/refinement-todo.md`, with a trigger and the need for a superseding record. The derived manifest now keeps exactly the four keys plus two folders that the contract surface promises, and all five manifests read `0.2.0-pre.3`. One nit, fixed after the verdict: the layout line in `docs/architecture.md` now names the four keys the build keeps.

Reconciliation notes: that release-please rewrites the derived manifest byte for byte as the build writes it is assumed and confirmed by the first release PR's `--check`; `0.2.0-pre.3` differs from the tested `0.2.0-pre.2` only in `README.md` and the version, touching no skill, hat or manifest shape, so no re-run; ADR-0005's C2 stays with scope 3, and the skill-budget finding goes to scope 2.
