---
slice: 006-03 — install and capture on Copilot CLI
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T19:07:35Z
prompt_source: review.py pr-review --richer-skill pr-review --non-interactive, changed-files context added
substrate: shown
applied_skill: pr-review
shown_candidates: [pr-review:high-confidence]
shown_speculative_count: 108
---

VERDICT: pass

Craft pass, one round, applying the installed `pr-review` rubric (architecture, QA, product and engineering-practice perspectives; security and SRE skipped, as the change adds no runtime code). No blockers. Building Copilot from the rendered Claude tree makes the skills byte copies by construction; the hats' tools swap is guarded to an exact single match; the derived manifest adds no new place to bump the version, and release-please and the release check still cover it; the root Copilot marketplace file is drift-guarded like the packages; the evidence mutates bytes to show `--check` failing and passing.

Nits, all fixed after the verdict:
- `render_copilot` copied the Claude tree minus a deny-list, so a later Claude-only root file would reach Copilot. Fixed: `README.md` and `LICENSE` are copied by name, as `render_codex` does.
- The frontmatter guard gave one message for three conditions. Fixed in part: the message names the limits and prints the description's length; the conditions stay in one line, for the build's line bound.
- The build's 3-line headroom under ADR-0005's bound. Recorded as a `docs/refinement-todo.md` decision; the fixes bring the build to 297 lines.
- `CONTRIBUTING.md`'s release step omitted the Copilot manifest, and one line was unwrapped. Fixed.
- `docs/architecture.md` called the hat brief "Claude-only". Fixed.
- `README.md`'s layout sentence said only Claude Code ships the hats, and its Copilot section did not name `/coaster:capture`, which AC 8 showed works. Fixed. `README.md` is copied into every package, so the version moved to `0.2.0-pre.3`.
