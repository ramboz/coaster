---
slice: 007-01 — `challenge` on Copilot CLI, and the docs for three hosts
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-09T01:52:12Z
prompt_source: review.py frame-critique, two rounds
---

Two rounds by a `jig:reviewer` subagent on the drafted spec and slice, with the exploration logs under `<runs>/copilot-challenge/`.

**Round 1: needs-changes.**
- Primary: the draft treated a hat started with `copilot --agent coaster:<hat>` as having the tools it has in a round. The `--agent` runs' `session.tool_baseline` lists seven tools, its five plus Copilot's `skill` and `sql` (which writes to a session database), while the round's hat system prompts carry no `sql` or skills section. AC 3 checked a path users never run, on the hat's own word.
- Secondary: one model, the account's managed default, stood for all Copilot users.
- Secondary: "Preserved behavior" said the Claude package would not change, though `challenge`'s text is shared.

**Fixes.**
- A throwaway probe plugin whose agent carries the hats' exact `tools:` line, started with `task` from a skill (`taskprobe.*`): five tools, both web tools called with success, no `sql`, `skill`, shell or write, and no such section in its system prompt. The spec records each launch path's tool set; AC 3 now checks the `task` path by calls and system prompt; A5 and AC 6 record the `--agent` extras as a known limit.
- `--model claude-sonnet-5.5` overrides the managed default (`modelprobe.*`); a round on it (`sonnet.*`) started the hats with `task`, and the hats made 28 web calls. A4 covers the models; the evidence names each run's model.
- AC 4 adds a headless Claude Code round from the changed package.

**Round 2: pass.** All three findings resolved, no new frame problem. Two non-blocking notes, both fixed:
- The spec said the Sonnet round started the hats "the same way"; each prompt added "This is round 2.". Reworded, and AC 2 adds a Sonnet re-run that records any extra prompt item.
- `analyze.py` listed `grep` but not `rg`, grep's name on `gpt-6.1-sol`; added.
