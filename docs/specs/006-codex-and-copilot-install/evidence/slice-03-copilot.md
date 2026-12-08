# Slice 006-03: install and capture on Copilot CLI

Runs on 2026-12-08, against commit `04ab49a`
(`feat(copilot): build coaster's Copilot CLI package from the same source`),
pushed as the branch `006-03-copilot-install`, at package version
`0.2.0-pre.2`. Copilot CLI updated itself during the slice: the installs, the
fresh-home runs and the first run in Julien's home were on `1.0.123-1`, and the
other five runs in that home, AC 6's run and Julien's run on `1.0.123-2`.

The review fixes then changed `README.md`, which every package copies, so the
packages moved to `0.2.0-pre.3`. Against the tested `0.2.0-pre.2`, they differ
only in `README.md` and the version. The build changes from the reviews are
under AC 1.

The raw logs are kept outside the repository, under `<runs>/006-03/`. Other
paths below are written `<home>` for the user's home and `<scratch>` for the
session's scratch folder.

## AC 1: the build makes the Copilot package

`python3 scripts/build_host_packages.py` writes `hosts/copilot/`:

- `.plugin/plugin.json`, derived from `.claude-plugin/plugin.json`: its
  `name`, `description`, `version` and `author`, and no other key, then
  `"skills": ".github/skills"` and `"agents": ".github/agents"`;
- `README.md` and `LICENSE`, copied by name;
- the six rendered skills under `.github/skills/<skill>/SKILL.md`. `diff -r
  hosts/claude/skills hosts/copilot/.github/skills` is clean;
- the hats as `.github/agents/skeptic.agent.md`, `rival.agent.md` and
  `customer.agent.md`. Each differs from its Claude agent only in the
  frontmatter: `tools: Read, Grep, Glob, WebSearch, WebFetch` and
  `model: inherit` become `tools: view, glob, grep, web_search, web_fetch`.

The build also writes the root `.github/plugin/marketplace.json`, in the shape
jig, servo and shaper commit: `name` and `owner`, and one plugin, `coaster`,
with the plain path source `./hosts/copilot` and the Claude manifest's
description.

The shared hat brief, `skills/challenge/hat-agent.md`, gained ADR-0005's line:
"Give your whole section in one final message: the skill that started you
receives only your last message." It changes the Claude hats too.

| Skill | Lines | Bytes | Description, characters |
|---|---|---|---|
| capture | 286 | 10,485 | 544 |
| scout | 314 | 15,766 | 858 |
| frame | 196 | 8,283 | 685 |
| challenge | 328 | 13,998 | 748 |
| name | 142 | 5,416 | 517 |
| handoff | 136 | 4,143 | 519 |

Each frontmatter holds `name`, equal to the folder name, and a folded
`description`. Description lengths are counted as the build's check counts
them: the folded lines joined with spaces.

- **Guards** (`ac1-guards.log`, in a scratch copy of the repository):
  - a `scout` description lengthened past 1024 characters fails the build:
    `ERROR: copilot scout: frontmatter is not a name and a description under
    1025 characters`;
  - so does an extra frontmatter key in `scout`;
  - so does a hat brief whose tools line is not Claude's
    (`ERROR: copilot skeptic: its tools and model lines are not Claude's`);
  - the version guard still fails on a Codex manifest at another version.
  - After the reviews, the frontmatter guard's message names the limits and
    the description's length, and the guards were run again on the changed
    build: an extra key and a 1038-character description in `name` fail it,
    and so does the hat brief's tools line without `WebFetch`. The log's first
    try at that last case edited a line the build does not have and changed
    nothing; the retry below it edits the hat brief.
- **The build's size.** `scripts/build_host_packages.py` is 296 lines at
  `04ab49a`, standard library only, and compiles on Python 3.9.6. To fit, a
  one-use helper was inlined and the version guard reads each source manifest
  once. The review fixes, which copy `README.md` and `LICENSE` by name and keep
  only the manifest's four keys, bring it to 297, under ADR-0005's bound of
  300 lines with 2 to spare.

## AC 2: the drift guard

From `ac2-drift.log`:

| Change | `--check` |
|---|---|
| none, the baseline | exit 0, `OK: the host packages and the root marketplace files are in sync with source.` |
| one byte appended to `hosts/copilot/.github/skills/capture/SKILL.md` | exit 1, names that file |
| after a rebuild, one byte appended to `hosts/copilot/.github/agents/rival.agent.md` and one to `.github/plugin/marketplace.json` | exit 1, names both |
| after a rebuild | exit 0 |

## AC 3: one version across hosts

All five manifests read `0.2.0-pre.2` at `04ab49a`, and `0.2.0-pre.3` after the
review fixes: `.claude-plugin/plugin.json`,
`hosts/claude/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`,
`hosts/codex/plugins/coaster/.codex-plugin/plugin.json` and
`hosts/copilot/.plugin/plugin.json`. The Copilot manifest is derived from the
Claude one, so its version follows. `.github/release-please-config.json` lists
it in `extra-files`, and `.github/workflows/release.yml` checks it with the
other four.

## AC 4: install from GitHub in a fresh home

In a fresh `COPILOT_HOME` (`ac4-install.log`):

```text
copilot plugin marketplace add ramboz/coaster#006-03-copilot-install   # exit 0
copilot plugin install coaster@coaster                                 # exit 0, "Installed 6 skills."
copilot plugin list                                                    # coaster@coaster (v0.2.0-pre.2)
```

- **What Copilot installed.** A copy in the home's
  `installed-plugins/coaster/coaster/`: `.plugin/plugin.json`,
  `.github/skills/` and `.github/agents/`, `README.md` and `LICENSE`. That is
  the Copilot package, not the Claude one. `diff -r` against `hosts/copilot`
  at `04ab49a` is clean (`ac4-check.log`).
- **The clone.** Copilot cloned the marketplace into
  `<home>/Library/Caches/copilot/marketplaces/_pinned/<repo>-<hash>/`,
  outside `COPILOT_HOME`, at commit `04ab49a`. The clone holds both root
  marketplace files, `.github/plugin/marketplace.json` and
  `.claude-plugin/marketplace.json`, and Copilot used the first. The home's
  `settings.json` records the source as GitHub `ramboz/coaster`, ref
  `006-03-copilot-install`.

## AC 5: the skills load

From an empty folder, with the fresh home, `copilot skill list --json`
(`ac5-skill-list.json`) lists nine skills. Six are coaster's, each with
`source: plugin` and a path under the home's
`installed-plugins/coaster/coaster/.github/skills/`. The other three are
Copilot's built-in skills. No personal skill from `<home>/.agents/skills`
appears.

## AC 6: `capture` writes a dossier, headless

coaster was installed into Julien's signed-in Copilot home from the branch,
with the same two commands (`ac6-install-home.log`). The installed copy is
byte-identical to `hosts/copilot`. Before the install, Julien's
`settings.json` and `config.json` were copied and hashed. The install changed
three things (`ac6-settings.diff`):

- `settings.json` gained `"coaster@coaster": true` under `enabledPlugins`;
- it gained a `coaster` marketplace with a GitHub source and the branch ref;
- `config.json` gained one `installedPlugins` entry for coaster at
  `0.2.0-pre.2`.

The run, from an empty scratch folder (`ac6-command.txt`, prompt in
`ac6-prompt.txt`, the same made-up cargo-bike idea as 006-02):

```text
copilot -p "<prompt>" --output-format json --no-ask-user \
  --allow-tool 'write(<scratch>/r16/run-capture/**)' --share <runs>/006-03/ac6-capture.md
```

It exited 0. The tool calls in its events log (`ac6-capture.events.jsonl`,
`ac6-summary.txt`):

| # | Tool | What |
|---|---|---|
| 1 | `skill` | loads `capture`: delivered whole, AC 7's first two conditions met |
| 2 | `view` | a personal file in Julien's home, which the home's own `copilot-instructions.md` names; denied, as the headless run had no rule for it |
| 3 | `view` | the run folder |
| 4 | `glob` | `**/{AGENTS.md,CLAUDE.md,dossier.md}` in the run folder |
| 5, 6 | `apply_patch` | adds, then updates, `docs/prospects/cargo-bike-booking/dossier.md` |
| 7 | `view` | the dossier |

- No read of a plugin file. The skill's text came only through the `skill`
  tool.
- Call 2 comes from Julien's personal instructions, not from coaster. AC 6
  rules out only a read of a plugin file, so it does not fail the AC; it is
  recorded as spec A5 asks for what a signed-in home adds.
- The dossier has all 24 of the template's headings, with the title filled in
  (a copy is `ac6-dossier.md`).
- The run folder also got an `mcp-server.log` from an MCP server in the home's
  config, and `.claude/` and `.jig/` files from jig's hooks, which are
  installed in that home. None comes from coaster.

## AC 7: every skill arrives whole

Each run (`<runs>/006-03/tools/delivery.sh`, checked by `tools/check_delivery.py`)
asked the model to load one coaster skill with the `skill` tool, follow
nothing, call no other tool, and quote the skill's last line that is not a
code fence or a table rule. Twelve runs: six in a fresh `COPILOT_HOME` with
only coaster installed (`ac7-fresh-*`), six in Julien's home (`ac7-home-*`).
Summaries are in `ac7-fresh-summary.json` and `ac7-home-summary.json`. Each
run's skill list and budget warning come from its stdout log, `ac7-*.jsonl`,
and the skills listed by name only from the system prompt in its events log.
The compliance review found that the checker's first version looked for the
warning in the `.err` file, where Copilot does not write it, so its summaries,
kept as `ac7-*-summary.v1.json`, showed no warning; the checker was fixed and
re-run on the same logs.

| Skill | Content delivered, characters | Equals the installed body | Content id is its SHA-256 | Other tools | Tail quoted |
|---|---|---|---|---|---|
| capture | 9,882 | yes, both homes | yes, both homes | none | yes, both homes |
| scout | 14,843 | yes, both homes | yes, both homes | none | yes, both homes |
| challenge | 13,177 | yes, both homes | yes, both homes | none | yes, both homes |
| frame | 7,529 | yes, both homes | yes, both homes | none | yes, both homes |
| name | 4,847 | yes, both homes | yes, both homes | none | yes, both homes |
| handoff | 3,569 | yes, both homes | yes, both homes | none | yes, both homes |

- "The installed body" is the installed `SKILL.md` after its frontmatter. Each
  run's `skill.invoked` event carries the delivered content and the plugin
  version, `0.2.0-pre.2`. Each run's `skill.context_delivered_ref` event
  carries the content id.
- No tool result, skill event or assistant message mentions a large output,
  a saved file, truncation or redaction.
- For `challenge`, the quoted line is the round template's last table header,
  `| Concern | Proposed | Becomes | Confirmed by user |`. `capture` and
  `scout` both end on the same evidence-rules line. The per-skill runs keep
  them apart.
- **The skill budget.** Each fresh-home run loaded nine skills and had no
  budget warning. Each run in Julien's home loaded 63 and emitted a
  `session.warning` of type `skill_budget`, which names no skill: "41 of 63 skills exceeded the 15,000-character skill prompt
  budget and were partially or completely redacted. Set SKILL_CHAR_BUDGET to
  adjust". Julien's home has 63 skills, 53 of them from plugins, and their
  descriptions total 37,382 characters.
  - In that home's system prompt, 22 skills keep a description. coaster's
    `capture` and `challenge` are among them. `scout`, `frame`, `name` and
    `handoff` appear only in a list of skills to "invoke by name", in all six
    runs.
  - The delivered bodies were whole in both homes. So the budget is shared
    across the home's skills and cuts the listing, not a loaded skill. A
    skill listed by name only may be less likely to fire on its own, which
    scope 2 inherits on Copilot.
- So ADR-0005's C6 holds for all six skills, on the account's model,
  `gpt-6.1-sol`, which a managed setting imposes.

## AC 8: Julien's interactive run

Julien ran `copilot` in an empty folder, `<runs>/006-03/ac8`, on 2026-12-08,
in the signed-in home with coaster installed from the branch, on
`1.0.123-2`. The session log is copied as `ac8-session.events.jsonl`.
Settings from the log and the screen:

- the model `gpt-6.1-sol` at medium effort, which an administrator-managed
  setting put in place of the CLI's `claude-sonnet-5.5`;
- the permission mode "Assisted Permissions" (`allowAllPermissionMode:
  auto`), in which Copilot judges some requests itself;
- the clone at the branch's commit, `04ab49a`, and plugin version
  `0.2.0-pre.2`, as AC 6's install left them.

What Julien typed and saw:

1. `/coaster:capture`. Copilot lists coaster's skills as slash commands, and
   the log records the skill as `user-invoked`. The skill was delivered
   whole: 9,882 characters, as in AC 7.
2. The model asked `capture`'s questions one at a time with Copilot's
   `ask_user` tool: the idea, who has the problem, what Julien wants out of
   it, known constraints, and anything similar. Julien answered each, for a
   made-up idea.
3. The model viewed the run folder, then wrote
   `docs/prospects/<slug>/dossier.md`, summarised it, and suggested `scout`,
   then a challenge round on request.

- **Prompts.**
  - One prompt, for a read of the personal file that the home's
    `copilot-instructions.md` names, as in AC 6. Julien approved it. It comes
    from Julien's instructions, not coaster.
  - The dossier write did not ask: Copilot's assisted approval passed it. A
    user in Copilot's default mode is expected to be asked before that write,
    as the headless runs needed an `--allow-tool` rule for it; that mode was
    not tried.
  - No folder-trust prompt.
- **The dossier** has all 24 of the template's headings, with the title filled
  in.
- **The session's start** showed four notices from the home, none from
  coaster:
  - the managed model override;
  - "Failed to load 1 skill", which is a personal skill in that home whose
    description is over 1024 characters, as `copilot skill list` reports;
  - a connectors sign-in notice;
  - a failed MCP server.
- jig's hooks ran on each tool call, and wrote the same `.claude/` and `.jig/`
  files into the run folder as in AC 6. An MCP server wrote an
  `mcp-server.log`. Neither comes from coaster.

## AC 9 and AC 10

- `README.md` has a "Install in Copilot CLI" section with `copilot plugin
  marketplace add ramboz/coaster` and `copilot plugin install coaster@coaster`.
  It says only `capture` has been run on Copilot and that `challenge` cannot
  start its hats there yet. It also has a Copilot bullet under "Where it
  works", the status line, the layout, and "Not done yet".
- `docs/architecture.md` adds the Copilot package and the root
  `.github/plugin/marketplace.json` to the layout, the ADR-0005 section, the
  module boundaries and the contract surfaces.
- `CONTRIBUTING.md` names the three packages and both root marketplace files.
- The path, term and idea searches are clean on everything this slice
  commits. No dossier is committed: the two run dossiers stay in
  `<runs>/006-03/`.

## Preserved behavior

- `claude plugin validate --strict hosts/claude` and
  `.claude-plugin/marketplace.json` pass, at `0.2.0-pre.3` after the review
  fixes (`preserved-claude-validate.log`), as CI runs them.
- In a fresh `CODEX_HOME`, `codex plugin marketplace add ramboz/coaster --ref
  006-03-copilot-install` and `codex plugin add coaster@coaster` exit 0. The
  cache, `0.2.0-pre.2`, is byte-identical to `hosts/codex/plugins/coaster`
  (`preserved-codex-install.log`).
- The Claude and Codex packages changed only in their version and, for the
  Claude hats, the hat brief's new line, plus `README.md` in both.

## What stays in Julien's Copilot home

coaster stays installed from the branch `006-03-copilot-install`. The
snapshot of `settings.json` and `config.json` from before the install is kept
outside the repository. Moving the install to `main`, and deleting the
branch, wait on Julien.
