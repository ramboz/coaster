---
status: DONE
skill:
use_cases: [UC-5]
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on first use and link the term to docs/memory/glossary.md (or jig's lexicon). See docs/workflow.md "Self-defining vocabulary". -->

# Spec 006: Install and capture on Codex and Copilot CLI

> Reserved on 2026-12-07 as a local provisional number with `workflow.py new
> --no-push`, so that pushing it to the public `main` stays Julien's call.
> Serves scope 1 of the [host-parity release](../../releases/host-parity.md).

## Overview

coaster `v0.1.0` installs only in Claude Code. Its siblings, jig, servo and
shaper, also ship packages for OpenAI's Codex CLI and GitHub's Copilot CLI, and
Julien wants coaster on all three before it is listed in the ai-pegboard
catalog. This spec makes the thinnest path real on the two new hosts: add
coaster's marketplace from GitHub, install it, run `capture` in an empty folder,
and get a correct dossier.

The release plan puts one probe first: whether each CLI lets a skill search
the web and fetch a page without coaster shipping code, and what restriction
each can give challenge's hats. `capture` needs neither, but the answer decides how the build
treats challenge's hats and what scopes 2 and 3 have to work around, so it
comes before the build changes.

### Current state (verified 2026-12-07)

**coaster's package**

- One package, `hosts/claude`, built by `scripts/build_host_packages.py`
  (181 lines, standard library). The build appends each skill's templates and
  shared rules to its rendered `SKILL.md`, so no skill reads a packaged file at
  runtime ([ADR-0001](../../decisions/adr-0001-rendered-claude-package.md)).
  It also renders the three hat agents, `coaster:skeptic`, `coaster:rival` and
  `coaster:customer` ([ADR-0003](../../decisions/adr-0003-hats-as-plugin-agents.md)).
- The build is hard-wired to one host: its output path, manifest copy, agent
  rendering and `--check` messages all name `hosts/claude`. ADR-0001 bounds it
  as "Claude-only and under 200 lines", and ADR-0003 makes exceeding that bound
  a kill criterion.
- The six `SKILL.md` files carry only `name` and `description`. The longest
  description, `scout`'s, is 884 characters, and no name has a colon.
- No shipped skill names a host tool. Only the hat agent's source,
  `skills/challenge/hat-agent.md`, does: `tools: Read, Grep, Glob, WebSearch,
  WebFetch`, with `model: inherit`.
- Some skill text is about Claude. `scout`'s description and deeper option name
  Claude's Research mode and `/deep-research`. `challenge` starts the hats "in
  Claude Code" by their `coaster:` names. `capture` mentions Claude Projects
  and artifacts. `README.md` describes Claude Code's permission prompts and is
  copied into the package.
- CI runs `--check` and `claude plugin validate --strict`. release-please bumps
  the two Claude `plugin.json` files, and the release workflow zips
  `hosts/claude`.

**The siblings' packages** (shaper `main` at `bdaef21`, `v0.5.0`; jig 2.18.0)

- Codex: `hosts/codex/plugins/<name>/` holds the same skill tree as
  `hosts/claude`, plus `.codex-plugin/plugin.json`, which needs `name`,
  `version`, `description`, `interface.displayName` and `interface.category`.
  A marketplace file, `hosts/codex/.agents/plugins/marketplace.json`, points at
  it with a local source. shaper's Codex skills are byte copies of its Claude
  skills. *006-02's frame critique, 2026-12-07:* jig and servo also commit a
  root `.agents/plugins/marketplace.json` whose local source is
  `./hosts/codex/plugins/<name>`, which jig's README calls the Codex
  remote-install pointer. Both document `codex plugin marketplace add
  ramboz/<name>`. shaper has no root pointer and documents no install of its
  Codex package from GitHub.
- Copilot: `hosts/copilot/` holds `.plugin/plugin.json` with
  `"skills": ".github/skills"`, and the skills under `.github/skills/`. The
  repository root carries `.github/plugin/marketplace.json` with a plain path
  source, because Copilot rejects Claude's `git-subdir` source. shaper's
  Copilot skill frontmatter keeps only `name`, `description` and
  `user-invocable`.
- shaper builds all three packages from one source with one script and one
  `--check`. jig and servo rewrite text in their Codex builds; shaper does not.
- Agents: shaper ships none.
  - Codex: jig's reading of the Codex docs found no plugin-level agent field,
    since plugins bundle skills, apps and MCP servers, so a separate helper
    installs jig's agents (jig spec 059, slice 06). That slice's probe of
    Codex CLI 0.133.0 checked `codex debug prompt-input`, which jig notes
    also hides agents Codex does find, so the docs are the grounding, not the
    probe. jig restricts its Codex agents by `sandbox_mode`, `read-only` or
    `workspace-write`; whether Codex also takes a tool list is for 006-01 to
    check. jig found that starting a named custom agent can be observed only
    interactively (jig `docs/codex-role-capability.md`, local checkout at
    `35826fb0`). *006-01, 2026-12-07:* on Codex `0.174.0` a headless
    signed-in run started an agent from the home's own agents folder.
  - Copilot: jig's agents ship as `.github/agents/<name>.agent.md`, declared in
    the manifest, with a `tools:` list of mapped names: `WebSearch` becomes
    `fetch`, which reads a known URL and does not search. *006-01,
    2026-12-07:* Copilot `1.0.123-1` offers no tool named `fetch`; its web
    tools are `web_search` and `web_fetch`. jig could not prove
    without a live interactive session that the list blocks other tools (jig
    spec 113, slice 03), and headless `copilot -p` was unreliable for its
    hooks because of folder trust (slice 06). Its discovery test installs into
    an isolated `COPILOT_HOME` and needs no sign-in (slice 07).
  - coaster's hats have kill criteria that a host's restriction must meet,
    among them "A hat makes a Bash, `Write`, `Edit` or `NotebookEdit` call"
    ([ADR-0003](../../decisions/adr-0003-hats-as-plugin-agents.md)).
- Live evidence: shaper ran Copilot CLI 1.0.96 headless and loaded its skills
  (shaper spec 009). No sibling recorded a live Codex skill run, or what Codex
  offers for web search and page fetch.

**The two CLIs on Julien's machine**

- Codex CLI 0.133.0: `codex plugin marketplace add <local path | owner/repo[@ref]
  | Git URL>`, then `codex plugin add <plugin>@<marketplace>`. It has no
  `plugin validate` command.
- Copilot CLI 1.0.122: `copilot plugin marketplace add`, `copilot plugin
  install` from a marketplace, a GitHub repository or a repository
  subdirectory, and `copilot skill list`. URL access is gated by `--allow-url`,
  `--deny-url` and `--allow-all-urls`. It has no `plugin validate` command.
- Both CLIs keep their sign-in in the user's home. jig and shaper found that an
  isolated home is enough to install a plugin and list it, but `plugin list`
  alone does not show that a skill loaded.

**The catalog**

- ai-pegboard lists coaster with `hosts.claude` only and no pin. Its
  `bump_catalog.py` never adds a host, so the new hosts are added by hand in
  scope 4, not here.

## Decisions

- **The probe comes first.** 006-01 is a time-boxed spike that answers the
  agent and web-tool questions on both CLIs, with a throwaway plugin outside
  the repository. Its outcome is a new decision record on how the build makes
  three packages, drafted for Julien before 006-02 starts.
- **Versions before the next tag (Julien, 2026-12-07).** As before `v0.1.0`,
  every change to a package's bytes bumps a pre-release number, now
  `0.2.0-pre.N`, in every host's manifest at once. An installed plugin updates
  only when its version changes (jig ADR-0036), and the pegboard tracks
  coaster's `main` while its entry is unpinned.
- **Dossiers for other ideas stay out of the repository**, as in spec 001.
  Each slice's `capture` run uses a made-up idea in a scratch folder.

## Non-goals

- The rest of the loop on the new hosts: `scout`, `frame`, `name` and `handoff`
  (scope 2), and `challenge` and its hats (scope 3). This spec ships their
  rendered text and checks that each skill loads, as spec 001 did on Claude
  Code.
- The pegboard listing (scope 4) and per-host release zips.
- The claude.ai chat path, which follows this release.
- A test harness for the Markdown skills or a CLI install test in CI. The
  slices are verified by `--check`, manifest checks and recorded runs.

## Assumptions

- **A1.** Each CLI finds coaster's marketplace from a GitHub source the way it
  finds the siblings': Codex from a `.agents/plugins/marketplace.json`, Copilot
  from `.github/plugin/marketplace.json`. Neither has been run against coaster.
  006-02 and 006-03 install from GitHub, and a failure reopens the layout.
  *006-02's frame critique, 2026-12-07:* for Codex that means a root
  `.agents/plugins/marketplace.json`, as jig and servo commit. Codex's docs
  also name `.claude-plugin/marketplace.json` as a legacy path
  ([ENB-16](../../prospects/field-research/scout/enablers.md)). coaster's
  root has that file, for Claude Code, with a marketplace and plugin of the
  same name, `coaster`. So an install that finds coaster does not show which
  file Codex read; 006-02's AC 4 checks what it cached. *006-02, 2026-12-08:*
  it holds on Codex `0.174.0`. `codex plugin marketplace add ramboz/coaster
  --ref 006-02-codex-install` read the root `.agents/plugins/marketplace.json`,
  not the `.claude-plugin` one, and cached the Codex package byte for byte
  (ADR-0005's C1). An install from `main` without a ref waits on the merge.
  *006-03's frame, 2026-12-08:* Copilot `1.0.123-1` takes a branch as
  `copilot plugin marketplace add owner/repo#<ref>`, and clones a GitHub
  marketplace into a cache in the user's home, outside `COPILOT_HOME`.
  coaster's root will then hold both `.github/plugin/marketplace.json` and
  `.claude-plugin/marketplace.json`, naming the same plugin, so 006-03's AC 4
  checks which package Copilot installed. *006-03, 2026-12-08:* it holds on
  Copilot `1.0.123-1`. `copilot plugin marketplace add
  ramboz/coaster#006-03-copilot-install` read the root
  `.github/plugin/marketplace.json`, not the `.claude-plugin` one, and
  installed the Copilot package byte for byte (ADR-0005's C1 for Copilot). An
  install from `main` without a ref waits on the merge.
- **A2.** The rendered skills, with their `## Packaged:` sections, load and run
  on both hosts as they do in Claude Code, so `capture` reads no plugin file at
  runtime. Never run on either host. Each slice's `capture` run checks it.
  *006-01, 2026-12-07:* it holds on Copilot, whose `skill` tool delivered the
  whole rendered `capture`. On Codex the model read only the first 260 of its
  286 lines, so [ADR-0005](../../decisions/adr-0005-three-host-packages.md)
  splits Codex's skills into a short `SKILL.md` and the packaged
  files it names, which the model read whole. *006-02, 2026-12-08:* on Codex
  `0.174.0`, `gpt-5.6-luna` at low effort read `capture`'s three files whole
  from the plugin cache, headless and in Julien's interactive run, and both
  dossiers had every template heading (ADR-0005's C5, for `capture` on that
  model only). The build that makes the split is 268 lines, under C3's 300.
  *006-03's frame, 2026-12-08:* on Copilot, the `skill` tool's own result is a
  one-line notice. The skill arrives as context, and the events log gives its
  content in `skill.invoked` and the content's SHA-256 in
  `skill.context_delivered_ref`, which 006-03 compares with the packaged
  file. What Copilot's 15,000-character skill prompt budget covers is not
  known. *006-03, 2026-12-08:* all six skills arrived whole, in Julien's home
  and in a fresh one, on `gpt-6.1-sol` (ADR-0005's C6). The budget is shared
  across a home's skills and cuts their descriptions in the system prompt,
  not a skill it delivers: in Julien's home of 63 skills, four of coaster's
  were listed by name only.
- **A3.** A headless run in Julien's signed-in home shows what an interactive
  user gets, apart from permission prompts and agent starts, which jig found
  observable only interactively on these CLIs. 006-01 has Julien run one short
  interactive session per CLI for those, and each later slice ends with
  Julien's own interactive `capture` run on that host. *006-01, 2026-12-07:*
  agent starts were seen headless on both CLIs, with Codex's control agent
  and Copilot's hat. Permission prompts still needed the interactive runs.
  *006-02, 2026-12-08:* Julien's interactive `capture` run on Codex showed no
  trust, command or write prompt, and made the same reads as the headless run.
  That held with the home's sandbox, rule and skill approvals off (A5), so it
  may not be what a new user sees. Each turn showed jig's hook-approval messages,
  not coaster's. *006-03, 2026-12-08:* Julien's interactive `capture` run on
  Copilot asked once, for a personal file Julien's own instructions name, and
  passed the dossier write without asking under Copilot's "Assisted
  Permissions" mode. A user in the default mode is expected to be asked
  before that write; that mode was not tried.
- **A4.** Installing coaster into Julien's real Codex and Copilot homes for the
  model runs can be undone with each CLI's `remove` or `uninstall`. 006-01
  records the commands and checks the config afterwards. *006-01,
  2026-12-07:* it holds on Codex. On Copilot `1.0.123-1`, `copilot plugin
  uninstall` only disabled the local plugin, and `settings.json` was restored
  from a snapshot. A later install into Julien's Copilot home needs a
  snapshot first if it is to be undone. *006-03, 2026-12-08:* the install into
  Julien's Copilot home followed a snapshot of `settings.json` and
  `config.json`. Copilot's clone of the marketplace sits in a cache outside
  `COPILOT_HOME`, which an undo also clears.
- **A5.** Julien's homes are not a new user's. They may hold jig's agents,
  earlier URL grants, trusted folders and other settings. Discovery runs in an
  isolated home, and every signed-in finding records the settings it ran
  under, so a "yes" that depends on them is marked as such. *006-02,
  2026-12-08:* the Codex runs record theirs: `gpt-5.6-luna` at low effort,
  sandbox `workspace-write`, and, interactively, an approval policy with
  sandbox, rule and skill approvals off and permission requests and MCP
  elicitations on. A3's no-prompt result depends on those. jig's hooks and an
  MCP server from Julien's config were active; neither changed what `capture`
  read or wrote. *006-03, 2026-12-08:* the Copilot runs record theirs:
  `gpt-6.1-sol`, which a managed setting imposes, and, interactively,
  "Assisted Permissions". jig's hooks, an MCP server and Julien's own
  `copilot-instructions.md` were active; only the last changed what the model
  read, a personal file it names.

## Decomposition

**SPIDR axis: Interface, after one Spike.** SPIDR is jig's split of work by
Spike, Path, Interface, Data or Rules. The split is by host: Codex, then
Copilot. Codex goes first because its skills are byte copies of the Claude
ones in the siblings' builds. Both slices end with a person running `capture`
on that host and reading a dossier.

The spike comes before them, against SPIDR's "spike last" default, because the
release plan puts it risk-first. Its answer shapes the build decision both
slices depend on, and it settles what scopes 2 and 3 can expect.

## Slices

- [006-01 — probe agents and web tools on both CLIs](slice-01-probe-hosts.md) (`kind: spike`)
- [006-02 — install and capture on Codex CLI](slice-02-codex.md)
- [006-03 — install and capture on Copilot CLI](slice-03-copilot.md)

## Deferred decisions this spec reaches

| Entry in `docs/refinement-todo.md` | What happens |
|---|---|
| Module boundaries | Each host's package and marketplace file is a new boundary. 006-02 and 006-03 add them to `docs/architecture.md`. |
| Grounding through a relayed fetch | 006-01 records how each CLI fetches a page. Scope 2 decides whether the entry's math-markup limit holds there. |
| Testing framework | No harness. Install checks stay by hand, as the release plan's no-gos keep them. |
