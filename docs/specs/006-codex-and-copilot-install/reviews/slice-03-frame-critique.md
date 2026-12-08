---
slice: 006-03 — install and capture on Copilot CLI
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T18:01:09Z
prompt_source: review.py frame-critique (006-03), context appendix added, two rounds by one reviewer
---

VERDICT: pass

Frame-critique pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). Primary: the assumption that a run log showing the `skill` result to its last line means the model received the whole skill (ADR-0005's C6). Copilot has been seen keeping part of a large tool result out of the model's context (006-01's default `web_fetch`). The only whole delivery seen so far was `capture`. What the 15,000-character budget covers is unknown. So AC 7 could pass when it should fail, and the kill criterion could never fire. Folded in:
  - AC 7 now defines delivery by what Copilot records as sent: `skill.invoked` content equals the installed `SKILL.md` after its frontmatter, and `skill.context_delivered_ref`'s content id is that content's SHA-256 (checked against 006-01's `capture` run); no large-output or saved-file notice, and no later read of a saved output; and a tail quote with no further tool call.
  - The budget is marked unknown, and the six runs repeat in a fresh `COPILOT_HOME`.
  - AC 4 names its fallback (the layout reopens per A1; a deprecated subdirectory install only as a stopgap) and records the clone's path and commit.
  - Signed-in runs record the clone's commit and the loaded plugin version, and the undo clears coaster's clone from the cache.
  - Spec A1 and A2 gained dated frame notes.
- Round 2 (pass). The frame holds: the hash check alone catches a body cut short, and a failed C6 goes to Julien as ADR-0005's kill criterion. Notes, applied after the verdict:
  - The tail sentinel was a bare closing fence for `challenge`, `handoff` and `name`. It is now the last line that is not a code fence or a table rule.
  - The fresh home may still see `<home>/.agents/skills`. Each run now records its skill count and budget warning.
  - AC 6 applies AC 7's first two conditions, and AC 7's own `capture` run covers the tail.
