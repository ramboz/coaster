---
slice: 006-01 — probe agents and web tools on both CLIs
pass: craft
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T01:43:28Z
prompt_source: review.py pr-review --richer-skill pr-review, then a re-check by the same reviewer
substrate: shown
applied_skill: pr-review
shown_candidates: [pr-review:high-confidence]
shown_speculative_count: 108
---

VERDICT: pass

Craft pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review. The reviewer applied Julien's own `pr-review` skill, picked with `--richer-skill pr-review` after `candidates` ran. Security, SRE, QA and LLM perspectives were skipped: the slice is a doc-only spike, with no code and no tests.

ROUNDS:
- Round 1 (pass, with nits):
  - the ADR shipped `challenge`'s text on Codex with no route for running its hats there;
  - "Codex offers no tool list for an agent" had no source;
  - the headless commands later slices reuse were not in the evidence;
  - quoted TeX was not in backticks;
  - the ADR had no "Amends" line and did not say its acceptance strikes and dates ADR-0001 and ADR-0003;
  - shaper's 262-line count had no commit;
  - `<runs>` was not defined, "the first four" was unclear, and TUI and MCP were not expanded.

  All fixed. The "spec 006-02 unblocked" nit was withdrawn in round 2, since that is jig's Outcome wording.
- Round 2 (pass, with nits), applied after the verdict:
  - ADR-0005's Consequences now say that on Codex `capture` and `frame` still mention a challenge round;
  - the evidence no longer says Copilot drops an unknown tool name: `subagent.selected` echoes the agent file, so ADR-0005's check run requires calls to `web_search` and `web_fetch`;
  - the evidence says the model used Copilot's built-in `rg` tool, not a shell command;
  - ADR-0005 says the missing dossier headings are unexplained, and C5 names the skill's location as a variable;
  - the split rule keeps each `## Packaged: <name>` heading in its file;
  - the slice's Findings no longer state the 240- or 260-line read as a rule.

Carried forward to 006-03: Copilot delivered `capture` whole in a fresh home. Whether it arrives whole in Julien's home, past the 15,000-character skill prompt budget, is untested; 006-03's AC 6 checks it.
