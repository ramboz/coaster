---
slice: 006-01 — probe agents and web tools on both CLIs
pass: frame-critique
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-08T00:10:09Z
prompt_source: review.py frame-critique (006-01), two rounds by one reviewer
---

VERDICT: pass

Frame-critique pass, reached by one reviewer in two rounds. The second round was a re-check by the same reviewer, not a fresh review.

ROUNDS:
- Round 1 (needs-changes). Primary: the spike assumed a few headless runs in Julien's signed-in home would show what a user gets. Headless runs cannot show a first-fetch prompt or what an "always" answer saves; jig found Codex custom-agent starts observable only interactively on 0.133.0, and could not prove a Copilot `tools:` allowlist without a live interactive session. Julien's homes may hold jig's agents, URL grants and trusted folders. A "no" could then mean "not observable headless", and the release plan cuts a host's `challenge` on a "no". Secondary: AC 3 asked the Claude-shaped question "only the tools its file lists"; Codex restricts jig's agents by `sandbox_mode`, and jig 059-06 already found plugin-bundled agents undiscovered on the same version.
  - Folded in: discovery in an isolated home (AC 1); the settings each signed-in run used are recorded and every finding is tagged "host lacks it", "not observable headless" or "depends on config" (AC 2, spec A5); one short interactive run per CLI, driven by Julien, for the first-fetch prompt and the agent start (DoR, AC 4, AC 6); AC 6 ranks five ways to run a hat per host against ADR-0003's kill criteria and the no-code no-go, recording tool list versus sandbox; AC 8 keeps a "not observable headless" finding open rather than counting it as "host lacks it"; spec A3 and Current state updated.
- Round 2 (pass). The frame holds: probe first, and decide the build and the hats per host from what each CLI shows. Notes applied after the verdict:
  - jig 059-06's probe used `codex debug prompt-input`, which hides agents Codex does find, so the spec now grounds "plugins bundle no agents" on Codex's docs. The Codex throwaway plugin carries an agent, and Julien's interactive run tries it next to a control agent in the home's own agents folder; a result seen only without sign-in is tagged "not observable headless".
  - On Copilot, the skill starts the bundled agent, as `challenge` would, and the evidence records whether the skill gets the reply back and what the run shows of the agent's system prompt and model.
  - "Codex restricts by `sandbox_mode`, not by a tool list" is now stated as what jig uses, with the tool-list question left to the spike.
