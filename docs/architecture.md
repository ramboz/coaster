> Status: Draft (elicited)
>
> Technical mechanics. Vision and design principles live in
> [product-vision.md](product-vision.md). Update via reconciliation after each
> spec slice completes.

# Architecture: coaster

> For *what this project is*, *who it's for*, and *why*, see
> [product-vision.md](product-vision.md). This document covers the technical
> mechanics: repository structure, tech stack, decisions, modules, data.

## Repository structure

<!-- elicited: 2026-11-09 / status: filled / hash: sha256:64d7bbf4d4ac -->

```
coaster/
├── .claude-plugin/    # the Claude source manifest and marketplace; the root is not a supported plugin target
├── .codex-plugin/     # the Codex source manifest
├── .agents/plugins/   # Codex's remote-install pointer to hosts/codex, written by the build
├── .github/plugin/    # Copilot's marketplace file, pointing at hosts/copilot, written by the build
├── skills/            # the six skills and _shared/ (evidence rules, lenses, hats); no code
├── templates/         # dossier, research brief, challenge round, naming, handoff
├── scripts/           # build_host_packages.py renders hosts/claude, hosts/codex and hosts/copilot from source
├── hosts/claude/      # the generated, committed Claude Code package, with challenge's hat agents; never edit by hand
├── hosts/codex/       # the generated, committed Codex package and its marketplace; five split skills, no challenge; never edit by hand
├── hosts/copilot/     # the generated, committed Copilot CLI package: the six skills and the hats as Copilot agents; never edit by hand
├── evals/activation/  # R-04's activation test: cases for claude plugin eval and the scripts that run them, outside the package
├── docs/prospects/    # one dossier folder per idea
├── docs/dogfood/      # what each run on its own idea taught
└── docs/              # jig's vision, architecture, specs, decisions
```

## Tech stack

<!-- elicited: 2026-11-09 / status: filled / hash: sha256:1f659fce3877 -->

- **Runtime / language:** Markdown skills and templates only. The package
  runs no code; the checks that need the network use the host's web tools
  ([ADR-0004](decisions/adr-0004-checks-use-web-tools.md)). Locked.
- **Platform commitments:** Claude Code first, then Codex and Copilot CLI
  ([host parity](releases/host-parity.md)), then the claude.ai chat path.
  Locked. Julien changed the order on 2026-12-07; it was Claude chat and
  Claude Code first, then Codex and Copilot.
- **Package manager:** none. The Claude Code, Codex and Copilot CLI packages
  are the generated `hosts/claude`, `hosts/codex` and `hosts/copilot`, rendered
  by one standard-library script ([ADR-0001](decisions/adr-0001-rendered-claude-package.md),
  [ADR-0005](decisions/adr-0005-three-host-packages.md)).
- **Database / state:** none.
- **Key external services:** GitHub for marketplace install; claude.ai Projects
  and Research; npm, PyPI, crates.io and GitHub for name checks, fetched with
  the host's web tools.

## Core architecture decisions

> _One H3 subsection per decision. Each decision should reference its ADR
> (when one exists) and split into Principle (from
> [product-vision.md](product-vision.md) where applicable) + Mechanics
> (technical detail). This section is the running summary; decisions
> themselves live in `docs/decisions/`._

### Rendered Claude package ([ADR-0001](decisions/adr-0001-rendered-claude-package.md))

**Principle:** one place to edit, and an installed skill that needs no extra
permission to read its own text.

**Mechanics:** `scripts/build_host_packages.py` renders `hosts/claude/` from
`skills/` and `templates/`, appending each skill's packaged files under
`## Packaged:` headings from an explicit map, and renders challenge's three hat
agents (ADR-0003). After any change to `skills/`, `templates/`, `README.md` or
either source manifest, run the script and commit the result. `--check` fails
when a committed package is stale, and the build fails when the two source
manifests' versions differ.

### Three host packages ([ADR-0005](decisions/adr-0005-three-host-packages.md))

**Principle:** one source and one build for every host, with a change per host
only where the host needs it.

**Mechanics:** the build renders each skill once. It writes `hosts/claude` as
before, `hosts/codex` and `hosts/copilot`:

- `hosts/codex/plugins/coaster/` holds a byte copy of `.codex-plugin/plugin.json`,
  `README.md`, `LICENSE`, and five skills: `challenge` is left out, since no
  way to run a hat inside Codex met ADR-0003's kill criteria.
- Each Codex skill is the rendered skill split at its `## Packaged:` headings.
  Each section, heading kept, becomes a file beside `SKILL.md`, and `SKILL.md`
  names those files and says to read each whole before acting. Codex's model
  reads a skill with shell commands and was seen to stop at line 240 or 260,
  so the build fails on a Codex skill file longer than 200 lines. It also fails
  when a skill's files do not rejoin to the Claude text.
- The build writes two Codex marketplace files from one definition:
  `hosts/codex/.agents/plugins/marketplace.json`, with the local source
  `./plugins/coaster`, and the root `.agents/plugins/marketplace.json`, with
  `./hosts/codex/plugins/coaster`, which `codex plugin marketplace add
  ramboz/coaster` reads.
- `hosts/copilot/` holds `.plugin/plugin.json`, which the build derives from
  the Claude manifest's `name`, `description`, `version` and `author`, adding
  the `skills` and `agents` folders, `README.md`,
  `LICENSE`, the six rendered skills under `.github/skills/` as byte copies of
  the Claude ones, and the hats as `.github/agents/<hat>.agent.md`. A Copilot
  hat differs from Claude's only in its tools line: Copilot's names, and no
  model line, so it runs on the session's model. The build fails if a skill's
  frontmatter holds more than a name and a folded description, or if the
  description runs past Copilot's 1024 characters.
- The root `.github/plugin/marketplace.json`, which `copilot plugin marketplace
  add ramboz/coaster` reads, points at `./hosts/copilot` with a plain path, as
  Copilot rejects Claude's `git-subdir` source.
- `--check` compares the three packages and both root marketplace files.

### The hats are plugin agents ([ADR-0003](decisions/adr-0003-hats-as-plugin-agents.md))

**Principle:** each hat works from the full rules and stays independent of the
conversation, and "write nothing" is enforced rather than asked for.

**Mechanics:** the build renders `hosts/claude/agents/skeptic.md`, `rival.md`
and `customer.md` from `skills/challenge/hat-agent.md`, the hats' shared brief,
followed by the hats' rules, that hat's own section, the evidence rules and the
round template, cut from the same rendered sections `challenge` carries. Each
agent has `tools: Read, Grep, Glob, WebSearch, WebFetch` and `model: inherit`.
`challenge` starts `coaster:skeptic`, `coaster:rival` and `coaster:customer`
in one message, with only the hat's name, the dossier path, earlier rounds and
the date in each prompt, and writes the round from their replies. The release
check reads each hat's system prompt from its subagent transcript and checks
each `Agent` prompt against that list. A note that only says where the
dossier's own files are counts as part of the dossier path (Julien's ruling,
2026-11-12, in [lightweight decisions](decisions/lightweight-decisions.md)). The chat path still pastes the full
text into one prompt per hat. A later chat or Codex build must skip
`hat-agent.md`.

On Copilot CLI the same hats ship as `.github/agents/<hat>.agent.md`, with
`tools: view, glob, grep, web_search, web_fetch` and no model line, and
`challenge` starts them with Copilot's `task` tool, each name as the agent type
(spec 007). Started that way, a hat has those five tools and no other; some
models see `grep` as `rg`. Copilot's `task` also takes a `model`, which one
interactive run filled in on its own, so `challenge` says to pass none and
the hats run on the session's model. Started directly with `copilot --agent
coaster:<hat>`, which coaster never does, a hat also gets Copilot's `skill`
and `sql` tools, and `sql` writes to a session database in the Copilot home.
Each hat's description says that only `challenge` starts it.

### Checks use web tools ([ADR-0004](decisions/adr-0004-checks-use-web-tools.md))

Supersedes ADR-0002, under which two Python helpers did these checks and
asked for Bash.

**Principle:** coaster runs no code on the user's machine and grants itself
no permissions. A fetch goes through the host's own tool, which asks the user
as the host sees fit.

**Mechanics:** `scout`'s source check and `name`'s collision check fetch pages
with the session's own fetch tool, or the agent the host offers for fetching.
In Claude Code 2.1.337 that is the built-in `web-fetch` agent, on Haiku, which
reads a page's first 40,000 characters word for word.

- `name` fetches, for each name, npm's record and its `/latest`, PyPI,
  crates.io and GitHub's repository search. A 404 means free.
- `scout` splits each indexed entry's claim into parts and asks for one short
  quote per part. A part with nothing found gets a second ask. The session
  model judges the quotes: confirmed, changed since the access date (running
  counts only), not confirmed (sent back to `unverified`), not checked,
  broken or refused.
- A refused or failed fetch is never worked around with `curl`, `gh` or a
  script. The build fails if a skill has a `scripts/` folder, and its
  `FORBIDDEN` list keeps `scripts/` references out of the package.

## Module boundaries

<!-- elicited: 2026-11-09 / status: filled / hash: sha256:db97279b6ea5 -->

- **skills:** one step of the loop each, reading and updating the dossier
- **_shared:** the rules every skill follows
- **templates:** the file shapes the skills write
- **package:** the generated `hosts/claude`, `hosts/codex` and `hosts/copilot`,
  built only from the source above
- **Codex marketplace:** `hosts/codex/.agents/plugins/marketplace.json` and the
  root `.agents/plugins/marketplace.json`, both written by the build
- **Copilot marketplace:** the root `.github/plugin/marketplace.json`, written
  by the build

Coupling: in source, skills couple only through the dossier and by relative
paths to `_shared/` and `templates/`. In the Claude and Copilot packages those
paths are replaced by text built into each skill, and into each of challenge's
hat agents. In the Codex package the same text sits in files beside each skill's
`SKILL.md`, which names them.

## Data model

<!-- elicited: 2026-11-09 / status: filled / hash: sha256:857835d0fd84 -->

Near-stateless: the pack owns no runtime state. Each idea is one Markdown
dossier plus sibling files, in `docs/prospects/<slug>/` or as artifacts in a
Claude Project.

## Contract surfaces

<!-- elicited: 2026-11-09 / status: filled / hash: sha256:a78d53a5b212 -->

- **Internal data shapes** (artifact: dossier template at
  `templates/dossier.md`) — the dossier and its sibling files, read by later
  skills
- **Internal data shapes** (artifact: handoff template at
  `templates/handoff.md`) — `handoff.md`, read by jig's vision step and shaper
- **Plugin manifest** (artifact: `.claude-plugin/plugin.json`) — the plugin name,
  the version installers update on, and the `/coaster:<skill>` commands. From
  `v0.1.0`, release-please sets the version in it and in the package's copy
  ([spec 003](specs/003-commits-and-releases/spec.md))
- **Codex plugin manifest** (artifact: `.codex-plugin/plugin.json`) — the
  plugin name, the version Codex caches the install under, and
  `interface.displayName` and `interface.category`. release-please sets the
  version in it and in the package's copy, with the Claude manifests
  ([ADR-0005](decisions/adr-0005-three-host-packages.md))
- **Plugin agents** (artifact: `hosts/claude/agents/*.md` and
  `hosts/copilot/.github/agents/*.agent.md`, rendered from
  `skills/challenge/hat-agent.md`) — `coaster:skeptic`, `coaster:rival` and
  `coaster:customer`, listed in every session that has coaster installed and
  started only by `challenge` ([ADR-0003](decisions/adr-0003-hats-as-plugin-agents.md))
- **Copilot plugin manifest** (artifact: `hosts/copilot/.plugin/plugin.json`,
  derived by the build from `.claude-plugin/plugin.json`) — the Claude
  manifest's name, description, version and author, plus the `skills` and
  `agents` folders. release-please sets its version with the others
  ([ADR-0005](decisions/adr-0005-three-host-packages.md))
- **Marketplace manifest** (artifact: `.claude-plugin/marketplace.json`) — the
  marketplace name and the `coaster@coaster` install id, with its `git-subdir`
  source
- **Codex marketplace manifest** (artifact: `.agents/plugins/marketplace.json`,
  written by the build) — the same `coaster@coaster` install id on Codex, with
  a local source in the repository
- **Copilot marketplace manifest** (artifact: `.github/plugin/marketplace.json`,
  written by the build) — the same `coaster@coaster` install id on Copilot,
  with a plain path source
- **Release asset** (artifact: `.github/workflows/release.yml`) —
  `coaster-claude-vX.Y.Z.zip` on each GitHub release from `v0.1.0`, the
  package as a plugin folder for `claude --plugin-dir`
  ([spec 003](specs/003-commits-and-releases/spec.md))

## Open questions

> Deferred items live in [refinement-todo.md](refinement-todo.md).
