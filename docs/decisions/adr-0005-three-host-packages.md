---
status: Accepted
dependencies: [adr-0001, adr-0003]
last_verified: 2026-12-07
frame_review: true
---

# ADR-0005: Build three host packages, with each host's hats

## Status

Accepted (2026-12-07)
Amends ADR-0001 and ADR-0003, as the Recommended Decision says. Julien accepted this record on 2026-12-07, after slice 006-01's reviews passed.

## Context

coaster is to ship packages for Codex CLI and Copilot CLI next to its Claude Code package, and this record decides how the build makes them and what each host gets for `challenge`'s hats. The [host-parity release](../releases/host-parity.md) ships coaster on both CLIs before the pegboard listing, and [spec 006](../specs/006-codex-and-copilot-install/spec.md) makes install and `capture` work there first. Two accepted records bound the build:

- [ADR-0001](adr-0001-rendered-claude-package.md) renders each skill with its templates and shared rules appended, so no skill reads a packaged file at runtime. It bounds the script as "Claude-only and under 200 lines", and the script is 181 lines today.
- [ADR-0003](adr-0003-hats-as-plugin-agents.md) runs the three hats as plugin agents limited to `Read, Grep, Glob, WebSearch, WebFetch`, on the session's model. Its kill criteria include:
  - a hat's Bash or write call;
  - a hat's read of the plugin's folder;
  - the build outgrowing its bound.

Slice 006-01 probed both CLIs ([evidence](../specs/006-codex-and-copilot-install/evidence/slice-01-probe-hosts.md)). What bears on this decision:

- **Install.** Both CLIs install a plugin from a local marketplace, with no sign-in, and list its skill:
  - Codex `0.133.0` reads `.agents/plugins/marketplace.json` and copies the plugin into its cache.
  - Copilot `1.0.122-0` reads `.github/plugin/marketplace.json` and uses the plugin in place.
- **How a skill reaches the model.**
  - On Copilot, a `skill` tool delivers the whole file. For the rendered `capture`, 286 lines, the content delivered was the file without its frontmatter, to its last line.
  - Codex lists the skill's path, and its system prompt tells the model to open the file and "Read only enough to follow the workflow". On Codex `0.174.0` the model opened it with `sed -n '1,240p'` or `'1,260p'`, or with `cat` in two of the short probe skill's runs.
  - Three of coaster's rendered skills are longer than that: `capture` (286 lines), `scout` (314) and `challenge` (328). In two `capture` runs on Codex, the model read lines 1 to 260 and wrote the dossier. It never read the end of the evidence rules, and one of those runs had a line under the title asking it to read the whole file. Both dossiers also lacked seven or eight `###` headings of the dossier template, which the model had read.
  - With the same `capture` split into a 95-line `SKILL.md` that names two files next to it, `dossier-template.md` (114 lines) and `evidence-rules.md` (78 lines), the model read all three whole, each with the same 240- or 260-line read. The dossier had every template heading. The split worked because each file fits inside that read, not because the model followed the line asking for whole reads. Why the long-file dossiers lacked headings the model had read is not known, and one run of each is not enough to credit the split for the full dossier.
- **Web tools.** On both CLIs the session model searches the web and fetches pages itself, with built-in tools. Codex quoted arXiv's math-markup numbers correctly, with TeX `$…$` around them. Copilot's default fetch doubled them, as Claude Code's does, and only a fetch with `raw: true` gave them right.
- **Copilot agents.** Copilot starts a plugin's agent from a skill with `task`. The agent:
  - called only tools on its `tools:` list. Asked for a shell command and a write, it said it had no tool for either and made no such call. No refused call was seen;
  - read nothing in the plugin's folder;
  - ran on the session's model, with its file's body as its system prompt.

  The skill gets back only the agent's last message. An agent file naming a tool Copilot does not offer raises no error. A first agent file listed `fetch`, the name jig maps `WebSearch` to. Copilot offers no tool by that name, and the agent reported no web search tool, yet the log's `subagent.selected` event listed `fetch` among the agent's tools: it echoes the file. Only a call to a tool, in the log, shows that an agent has it.
- **Codex agents.** Codex does not load an agent bundled in a plugin. An agent placed in the user's `~/.codex/agents` does start, but its only restriction tried was `sandbox_mode`. Under `read-only` it ran `ls` and `cat`, read the plugin's `SKILL.md`, and had its write refused.
- **The siblings.** They build one tree per host from one source. shaper's local checkout at `c0d7a33` makes Claude and Codex packages in a 262-line script. Its `v0.5.0` adds Copilot, at a size not counted here.

These runs are single runs, on `gpt-5.6-luna` at low effort for Codex and on the model the account's policy set for Copilot.

## Decision Options Considered

### Option A: One script writes a tree per host, from one render
`scripts/build_host_packages.py` writes `hosts/claude`, `hosts/codex` and `hosts/copilot` from the same render, and `--check` compares all three. Claude and Copilot get the rendered skill as one file. Codex gets the same text split at its `## Packaged:` headings: the skill's body ends by naming its packaged files, each section becomes a file next to `SKILL.md`, and no file is longer than 200 lines. Each host gets its own manifest and marketplace file where the siblings put them, and the hats are rendered per host.
- **Pros:**
  - It is the siblings' shape, so 006-02 and 006-03 test the install, not the layout.
  - With one render, the hosts cannot drift in wording, and `--check` catches a hand edit in any tree.
  - Each host gets the layout its model was seen to read whole.
- **Cons:**
  - The repository holds three copies of six large rendered skills.
  - The script will likely outgrow ADR-0001's 200-line bound.
  - On Codex, a skill reads files at runtime again, which ADR-0001 removed. These are files in the skill's own folder, read the same way the model already reads `SKILL.md`.
  - Text about Claude in the skills reaches the other hosts unchanged until the source is reworded.

### Option B: One file per skill on every host, kept short
Shorten each rendered skill to under 200 lines, the same per-file limit as Option A, below the 240 lines the Codex model was seen to read, and copy them byte for byte to every host.
- **Pros:** One layout everywhere, and ADR-0001's rule that no skill reads a packaged file holds on every host.
- **Cons:**
  - `capture`, `scout` and `challenge` run 86 to 128 lines over, mostly in shared rules and templates that other skills also carry.
  - Every later edit is held to a line budget that one host's prompt sets, and the 240 lines are a habit seen in single runs, not a documented limit.

### Option C: One tree, three manifests
`hosts/claude` also carries `.codex-plugin/plugin.json` and `.plugin/plugin.json`, and each host's marketplace file points at it.
- **Pros:** There are no copies, so nothing can drift, and the build barely grows.
- **Cons:**
  - Not probed: each CLI would have to accept the other hosts' manifests and agent files in its plugin root.
  - Copilot's agents need a different folder and frontmatter from Claude's, in the same tree.
  - Codex needs the split layout, which one tree cannot give it alongside the single-file one.
  - No sibling does it.

## Recommended Decision

Option A.

- **Packages.** The build renders each skill once, as today, and writes three trees from that render.
  - **`hosts/claude`** stays as it is today.
  - **`hosts/copilot`** holds:
    - `.plugin/plugin.json`, which declares the skills and agents folders;
    - the six rendered skills, byte copies of the Claude ones;
    - the hat agents.

    The repository root carries `.github/plugin/marketplace.json`, with a plain path source.
  - **`hosts/codex`** holds:
    - the plugin, with `.codex-plugin/plugin.json` (`name`, `version`, `description`, `interface.displayName`, `interface.category`);
    - a marketplace file with a local source, laid out as the siblings do.

    Where Codex looks for that file in a GitHub repository is spec 006's assumption A1, which 006-02 tests.
  - **Codex's skills** carry the same text as the rendered ones, split mechanically:
    - each `## Packaged: <name>` section, its heading included, becomes `<name>.md` in the skill's folder, the name in kebab case;
    - the body keeps everything above the first `## Packaged:` heading, and its packaged-sections line becomes one sentence: read each of the named files, whole, before you act;
    - no Codex skill file is longer than 200 lines, which leaves a margin under the 240 lines the model was seen to read. The build's `--check` fails on a longer file. Today the longest would be `scout`'s body, about 180 lines.
  - The build makes no other change per host. Later scopes make the wording about Claude host-neutral in the source.
- **Hats on Claude Code.** As ADR-0003 says.
- **Hats on Copilot CLI.** The build renders the three hats as `.github/agents/<hat>.agent.md` from the same source as Claude's.
  - Each has `tools: view, glob, grep, web_search, web_fetch` and no model line, so it runs on the session's model.
  - ADR-0003's decision and kill criteria apply. A hat's system prompt is checked in Copilot's session log instead of Claude's transcript.
  - Copilot accepts an unknown tool name without an error, and its log's `subagent.selected` only echoes the agent file. So a check run has each hat call `web_search` and `web_fetch`, and finds those calls in Copilot's log.
  - The shared hat brief gains one line: reply in one final message that holds the whole section, because the skill receives only that last message. The line is harmless on Claude Code.
  - `challenge`'s source names only Claude Code and a chat project as ways to run the hats. Scope 3 must reword it so Copilot's model starts the hats with `task`. The Copilot hats depend on that change.
- **Hats on Codex CLI.** No agent ships, because no way to run a hat inside Codex met ADR-0003's kill criteria.
  - The Codex package leaves `challenge` out, so it holds five skills. Shipped there, `challenge` could start a built-in Codex agent that has the shell, since its text has no route for Codex.
  - Under the release plan's variable-scope rule, Codex's `challenge` waits for a later release, unless scope 3 adds it back with the paste-in prompts as its route there. That is scope 3's call.
- **The build's bound.** ADR-0001's bound becomes: one script, standard library only, under 300 lines, writing and checking all three packages.
  - On acceptance, the bound's wording in ADR-0001 and its restatement in ADR-0003 are struck and dated with a pointer here, as `docs/conventions.md` asks for Accepted records.
  - ADR-0001's rule that no skill reads a packaged file at runtime is struck and dated the same way, for Codex only.
  - ADR-0001 otherwise stands, as it did after ADR-0003. ADR-0003's last kill criterion now reads against the new bound.

## Consequences

**Becomes easier:**
- Installing coaster on Codex and Copilot the way the siblings install.
- Keeping the hats' restriction on Copilot as tight as on Claude Code.
- Seeing drift, since `--check` covers every host.

**Becomes harder:**
- The repository holds three copies of each rendered skill, one of them split into files, so a change to a template shows three times in a diff.
- Each package change bumps every host's manifest together, and release-please and the release workflow track them all.
- `challenge` differs by host: plugin agents on two hosts, and none on Codex for now.
- On Codex, `capture` and `frame` still mention a challenge round, which the Codex package does not hold. That stays until scope 3 adds `challenge` back on Codex or rewords those lines as host wording.
- A Codex run log shows the model reading the skill's own files. Checks there allow reads in the skill's own folder, and require that the reads reach the end of every packaged file the skill names.
- On Copilot, a fetch can stop for the user's approval, a headless run needs `--allow-url` for each site, and a headless run in a fresh home needs a write grant before `capture` can write its dossier.
- On Copilot, a quote of a page with math markup needs a raw fetch, or it carries the same doubled numbers as on Claude Code.
- In a home with many skills, Copilot trims skills past its 15,000-character skill prompt budget.

## Assumptions

- **C1.** Installs from GitHub behave as the local installs did (spec 006's A1): Codex copies the plugin into its cache, and Copilot finds the root marketplace file. 006-02 and 006-03 check it.
- **C2.** A Copilot hat in an installed package behaves as the probe's agent did. It is listed as `coaster:<hat>`, has the tools on its `tools:` list and runs on the session's model. The prefix is the plugin's name, as `coaster-probe:probe-hat` was in the probe. Scope 3 checks it.
- **C3.** The three-tree build fits under 300 lines. coaster's build is 181 lines for one host with agents, and shaper's makes two hosts in 262 lines, with different features. 006-02's build change is the first check.
- **C4.** A Codex agent cannot be given a tool list. 006-01 tried only the keys jig uses, and jig restricts its Codex agents by `sandbox_mode` alone. If a tool list exists, or Codex starts loading plugins' agents, Codex's hats reopen.
- **C5.** The Codex model reads a short skill and the files it names whole, as in 006-01's split run, on other models and efforts too, and from the plugin cache as from the scratch folder's `.agents/skills` the probe used. Each file under 200 lines stays inside the read the model makes. 006-02's `capture` run checks it, including whether the dossier has every template heading, and scope 2 checks the other skills.
- **C6.** Copilot delivers `scout`, 15,766 characters, and `challenge` whole, as it delivered `capture`, despite its 15,000-character skill prompt budget. 006-03 checks it for every skill.
- **C7.** An "always" answer to Copilot's URL prompt saves a grant for the site pattern it names, such as `https://*.example.com`, somewhere 006-01 did not find. 006-01's interactive run left no saved grant on disk, and its log does not show which answer was given. Scope 2 checks it, since `scout` fetches many sites.

## Kill criteria

- The build outgrows 300 lines.
- A Codex run's reads stop short of the end of a packaged file the skill names, or skip one.
- Copilot delivers a rendered skill cut short.
- A Copilot hat makes a shell or write call, reads the plugin's folder, or runs on another model. These are ADR-0003's criteria, applied to Copilot.
- A Copilot hat calls a tool outside its `tools:` list, or a check run's log shows no call by a hat to `web_search` or to `web_fetch`.
- Copilot does not load an installed package's agents from the folder `.plugin/plugin.json` declares, so the hats cannot start there.
- A host rejects a byte-copied skill, for instance for its description's length or its frontmatter.

## Open questions

- ~~Whether `challenge` can start the three Copilot hats in parallel, as it does on Claude Code. The probe started one, synchronously.~~ *Answered 2026-12-08 by [spec 007](../specs/007-challenge-on-copilot/spec.md#adr-0005s-checks): it can, and every run did. Spec 007 also records C2 and the kill criteria for Copilot's hats, including the model criterion that fired once.*
- ~~Whether Codex's `challenge` returns in this release with the paste-in prompts as its route there, or waits. This is scope 3's call, under the release plan's variable-scope rule.~~ *Answered 2026-12-08 by [spec 007](../specs/007-challenge-on-copilot/spec.md#adr-0005s-checks): it waits for a later release.*
