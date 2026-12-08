---
slice: 006-01 — probe agents and web tools on both CLIs
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T01:43:27Z
prompt_source: review.py implementation (006-01), then a re-check by the same reviewer
---

VERDICT: pass

Compliance pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). The spike was mostly done and most findings held against the raw logs, but:
  - AC 5 was wrong for Copilot: its default `web_fetch` doubled the math-markup numbers, as Claude Code's does, and the model got them right only by fetching again with `raw: true`. The error had spread to the Findings, ADR-0005 and `docs/refinement-todo.md`.
  - The first headless Copilot hat run, with an agent file listing `fetch`, was not disclosed.
  - Three logs a finding rests on were not in `<runs>/006-01/`: the Codex interactive session, the control agent's session and the Copilot interactive `events.jsonl`.
  - "Codex offers no tool list for an agent" was stated as fact with no probe or citation.
  - The Codex write refusal was credited to `sandbox_mode`, though headless `exec` may have caused it.
  - The skipped interactive Codex agent try and the unobserved "always" answer were not stated as deviations, and the time-box was not said to have run out.
  - Untagged findings, an incomplete AC 2 listing, the headless commands missing from the evidence, and files Copilot wrote that AC 1 left out.
  - Folded in: the AC 5 answer corrected everywhere; the first hat run disclosed; the logs copied into `<runs>/006-01/`; the tool-list claim made ADR-0005 assumption C4; the write refusal marked confounded; the "always" answer made assumption C7, with the time-box stated as run out; tags, the AC 2 listing, the commands and the AC 1 files added.
- Round 2 (pass). All ten round-1 issues fixed, checked against the raw logs, including the new long-skill runs: Codex read lines 1 to 260 of the 286- and 289-line `capture`, and the split files whole; Copilot's `skill` tool delivered `capture` to its last line. Minor notes, applied after the verdict:
  - 39 hook-trust records, not 40;
  - the Copilot MCP server and hooks counts are now in the cited log, counted after AC 7's removal;
  - the evidence table now says the missing dossier headings sat inside what the model read;
  - the slice's Findings say the 240- or 260-line read was seen on the long files, with `cat` on the short probe skill;
  - 006-02's AC 6 says a failed read elsewhere is recorded and does not fail it;
  - the claim about an unknown Copilot tool name rests on the tool baseline, which has no `fetch`;
  - findings that report what a host can do carry no tag, as the deviation log says.
