---
adr: 0005
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T01:43:28Z
prompt_source: review.py frame-critique docs/decisions/adr-0005-three-host-packages.md, then a re-check by the same reviewer
---

VERDICT: pass

Frame-critique pass on ADR-0005, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). Primary: Option A assumed a byte-copied rendered skill reaches the model whole on Codex and Copilot, grounded only on a 25-line probe skill. Codex's system prompt tells the model to "Read only enough to follow the workflow", and the probe's first read was `sed -n '1,240p'`, while `capture`, `scout` and `challenge` are longer than 240 lines, with their packaged rules at the end. No assumption or kill criterion would catch a partial read. Secondary: `challenge`'s text shipped on Codex has no route for running its hats there, so the model could start a built-in agent that has the shell. Minor: the Copilot hats depend on rewording `challenge` for `task`.
  - Folded in: four more runs. Codex read lines 1 to 260 of a rendered `capture`, with or without a line asking for a whole read, and read a split `capture` whole; Copilot's `skill` tool delivered `capture` whole. The decision changed: Codex's skills are split into a short `SKILL.md` and the packaged files it names, the Codex package leaves `challenge` out, and scope 3 must reword `challenge` for Copilot. Assumptions C5 and C6 and kill criteria on reads and delivery were added.
- Round 2 (pass). The frame survives. Notes applied after the verdict:
  - the split works because each file fits inside the model's 240- or 260-line read, not because the model follows the "read whole" sentence. The Decision and C5 now set a 200-line limit per Codex file, enforced by the build's `--check`, and Option B uses the same limit;
  - `subagent.selected` echoes the agent file, so it cannot prove a hat has a tool. The check run and the kill criterion now require calls to `web_search` and `web_fetch` in the log, and the Context says what was observed;
  - the dossier headings the full-file runs lacked are unexplained, and one split run cannot credit the split for them. The Context says so, and C5 has 006-02 check every heading.
