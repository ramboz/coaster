---
status: IN_PROGRESS
skill:
use_cases: [UC-9]
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on first use and link the term to docs/memory/glossary.md (or jig's lexicon). See docs/workflow.md "Self-defining vocabulary". -->

# Spec 007: `challenge` on Copilot CLI, and the docs for three hosts

> Reserved on 2026-12-08 as a local provisional number with `workflow.py new
> --no-push`, so that pushing it to the public `main` stays Julien's call.
> Serves scope 3 of the [host-parity release](../../releases/host-parity.md),
> and brings the docs in line with all three hosts before the release.

## Overview

Spec 006 made coaster install on Codex CLI and Copilot CLI and ran `capture`
on each. Julien's call on 2026-12-08: "let's assume they will work fine since
the 1st skill worked as well" for the other loop skills (the release plan's
scope 2), "explore the challenge on copilot, we should confirm it works", and
"make sure to update all docs and md files once you have this done to reflect
the 3 hosts", then release and update the pegboard listing.

This spec confirms that `challenge` runs its three hats on Copilot from an
installed package, names Copilot in `challenge`'s own text, and brings every
live doc and Markdown file in line with three hosts. The release and the
pegboard listing follow it.

### Current state (verified 2026-12-08)

Dates in this spec are Julien's local dates. The evidence gives clock times
in UTC, which put the evening runs on 2026-12-09.

- `main` is at `a4dbb2f`, with every package at `0.2.0-pre.3`. The Codex
  package has five skills and no `challenge`
  ([ADR-0005](../../decisions/adr-0005-three-host-packages.md)). The Copilot
  package ships `challenge` and the three hats as
  `.github/agents/<hat>.agent.md`.
- `skills/challenge/SKILL.md` names two ways to run the hats: subagents in
  Claude Code, and paste-in prompts in a chat project. ADR-0005 expected that
  Copilot's model would start the hats with `task` only after scope 3 reworded
  that text.
- An exploration on 2026-12-08, on Copilot `1.0.124-1` and `1.0.124-2`, in a
  fresh `COPILOT_HOME` with coaster installed from `main`
  (`<runs>/copilot-challenge/`). A managed setting on Julien's account makes
  `gpt-6.1-sol` the default model; `--model` overrides it.
  - `challenge` on a copy of coaster's own dossier: the model started the three
    hats with `task` in one turn, as `coaster:skeptic`, `coaster:rival` and
    `coaster:customer`, each prompt holding only the hat, the dossier path, the
    earlier round and the date. They ran at the same time, on the session's
    model, each with its agent file's body as its system prompt, and made only
    `view` calls inside the run folder. The round file has the template's
    headings, and each hat's section as the hat replied it.
  - The same on a dossier `capture` wrote, with no field evidence: each hat
    made one `view` call.
  - On `gpt-6.1-sol`, no hat called `web_search` or `web_fetch` in either
    round. In spec 002, on Claude Code, each hat searched once or twice. The
    hats' rules say web search is allowed, not required.
  - The same round on coaster's dossier with `--model claude-sonnet-5.5`: the
    model started the three hats with `task` in one turn, but each prompt
    added a fifth item, "This is round 2.", where the skill says "nothing
    else". The hats made 28 web calls between them (4 searches, 24 fetches),
    finding news the dossier lacked.
  - **How a hat is started decides its tools.**
    - Started by `task`, the way `challenge` starts the hats: a throwaway
      probe agent with the hats' exact `tools:` line, started from a skill,
      listed `view`, `glob`, `rg`, `web_search` and `web_fetch`, called both
      web tools with success, and had no `sql`, `skill`, shell or write tool.
      Its system prompt has no section for `sql` or for skills, and neither
      do the hats' in the rounds.
    - Started directly with `copilot --agent coaster:<hat>`, a hat's
      `session.tool_baseline` holds seven tools: its five plus Copilot's
      `skill` and `sql`, which writes to a session database in the Copilot
      home. coaster never starts a hat that way, and each hat's description
      says it is started only by `challenge`; asked to start them outside a
      round, the model refused.
- `README.md` says `challenge` cannot start its hats on Copilot yet.
  `PITCH.md`, `CLAUDE.md` and parts of `docs/product-vision.md` still describe
  a Claude Code plugin.

## Decisions

- **Scope 2 is assumed** (Julien, 2026-12-08). `scout`, `frame`, `name` and
  `handoff` ship on Codex and Copilot without runs there in this release. The
  docs say which skills have been run on each host.
- **Codex's `challenge` waits.** The release plan's variable-scope rule gives
  a host that cannot start the hats as agents its `challenge` in a later
  release, and ADR-0005 found that Codex cannot. The Codex package stays at
  five skills.
- **`challenge` names Copilot.** The current text works on Copilot with both
  models tried. Naming Copilot's `task` tool puts the skill's text in line
  with the docs, as Julien asked of every Markdown file. The text is shared
  by the Claude and Copilot packages, so both change, and the slice runs the
  round again on each host. It is a package change, so a new pre-release.

## Non-goals

- `challenge` on Codex.
- Runs of `scout`, `frame`, `name` or `handoff` on Codex or Copilot.
- Requiring the hats to search the web. That would change the hats' rules on
  every host.
- Merging the release PR, and the pegboard listing. They follow this spec.

## Assumptions

- **A1.** The exploration's result holds in Julien's signed-in home and in an
  interactive session, where URL and tool prompts can appear and jig's hooks
  run. The slice ends with Julien's own `challenge` run.
- **A2.** That the hats did not search on `gpt-6.1-sol` is the model's choice
  under "Web search is allowed", not a missing tool. A `task`-started agent
  with the hats' `tools:` line called both web tools, as 006-01's probe agent
  did ([evidence](../006-codex-and-copilot-install/evidence/slice-01-probe-hosts.md)),
  and the hats searched on `claude-sonnet-5.5`.
- **A3.** A reworded hats route keeps what the exploration saw. The slice runs
  the round again after the change.
- **A4.** A Copilot user picks the model. The runs cover `gpt-6.1-sol` and
  `claude-sonnet-5.5` only, and the evidence names the model of each run.
- **A5.** The extra `skill` and `sql` tools a hat gets when started with
  `--agent` are outside coaster's route. The slice records them in the
  architecture doc as a known limit, and does not try to remove them.

## Decomposition

**SPIDR axis: Interface.** One vertical slice: a Copilot CLI user asks for a
challenge round and gets one from the three hats, and every doc says what runs
on each host. The docs belong in the same slice because they describe the
result the run confirms.

## Slices

- [007-01 — `challenge` on Copilot CLI, and the docs for three hosts](slice-01-copilot-challenge.md)

## Deferred decisions this spec reaches

| Entry in `docs/refinement-todo.md` | What happens |
|---|---|
| Copilot hats in parallel | Resolved by the exploration: the model started all three in one turn, and they ran at the same time. |
| Codex's `challenge` route | Stays deferred, under the release plan's variable-scope rule. Its trigger becomes Codex gaining a tool list for agents or loading plugins' agents, or Julien picking the paste-in prompts. |
| What Copilot's "always" URL answer saves | Stays open: scope 2 is assumed, so no interactive `scout` run on Copilot is planned. |
| The build's line bound | Not reached: this spec does not change the build. |

## ADR-0005's checks

[ADR-0005](../../decisions/adr-0005-three-host-packages.md) is accepted and
append-only, so its Copilot checks from this spec are recorded here, as spec
006 recorded its own.

- **C2** (a Copilot hat is listed as `coaster:<hat>`, has the tools on its
  `tools:` list and runs on the session's model): the listing and the tools
  hold for the hats `challenge` starts with `task`. The model held in every
  headless run, and failed in Julien's interactive run (slice AC 5), where
  the parent passed `model: claude-opus-5.5` to each `task` call. Started
  with `copilot --agent`, which coaster never does, a hat gets two more
  tools (A5).
- **Kill criterion: a Copilot hat makes a shell or write call, reads the
  plugin's folder, or runs on another model.** No hat made a shell or write
  call or read the plugin's folder in any run. "Runs on another model" fired
  in AC 5. Disposition (Julien, 2026-12-08): `challenge` now says to pass no
  model (`14604db`), and the hats stay Copilot plugin agents, since the cause
  was the parent's argument, not the agent files or the package. The fix is
  shown only on a headless round, where no model was passed before it
  either, so `docs/inbox.md` asks the next interactive Copilot run to check
  `modelSelectionSource`.
- **Kill criterion: a hat calls a tool outside its list, or a check run shows
  no call to `web_search` or `web_fetch`.** No hat called a tool outside its
  list (`rg` is `grep`'s name on `gpt-6.1-sol`). The check run, AC 3's probe
  agent, called both web tools. The rounds' hats searched when they chose to
  (A2).
- **Kill criterion: Copilot does not load the agents.** It loaded them in
  every run.
- **Open questions.** The three hats start in parallel on Copilot. Codex's
  `challenge` waits for a later release.

