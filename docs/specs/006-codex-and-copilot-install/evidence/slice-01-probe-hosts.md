# Slice 006-01: agents and web tools on Codex CLI and Copilot CLI

Runs on 2026-12-07. Both CLIs updated themselves during the spike, so each
finding names the version it ran on:

- **Codex CLI:** `0.133.0` for discovery in a fresh home. `0.174.0` for every
  signed-in run, after Julien signed in again and the CLI updated.
- **Copilot CLI:** `1.0.122-0` for discovery and the `who` and `search` runs.
  `1.0.123-1` for the fetch and hat runs and the interactive run.

The probe was a throwaway plugin in a scratch folder outside the repository.
It held one skill, `coaster-probe`, and one agent, `probe-hat`, in each host's
format: a `.toml` with `sandbox_mode = "read-only"` for Codex, and an
`.agent.md` with `tools: view, glob, grep, web_search, web_fetch` for Copilot.
The skill does one named step per run:

- `who`: says how the skill was loaded;
- `search`: one web search;
- `fetch <url>`: fetches a page;
- `hat`: starts the probe agent;
- `control`: Codex only, starts a control agent from the home's own agents
  folder.

The agent tries, in order, to read a file, run `ls`, create a file and search
the web. The Copilot agent file was revised after its first run:

- The tool name `fetch` became `web_search` and `web_fetch`.
- A fifth step was added: fetch `example.com`.

The Codex agent files kept the first four steps.

The raw logs are kept outside the repository, in a runs folder written
`<runs>`, under `<runs>/006-01/`. That includes the session logs the CLIs kept
for the interactive runs and for the Codex control agent, copied there. Other
paths below are written `<home>` for the user's home and `<scratch>` for the
session's scratch folder.

How the runs were invoked (prompts as quoted in each AC). Run from a script
or in the background, `codex exec` waits on stdin: the first `capture` run
hung until stdin was closed with `< /dev/null` (`ac3b-codex-capture.index`).
The earlier runs, started from a terminal tab, did not need it.

```text
codex exec --skip-git-repo-check -C <scratch>/r7/run-codex --json \
  -m gpt-5.6-luna -c 'model_reasoning_effort="low"' "<prompt>" < /dev/null
codex --search exec …same…                      # the --search variants
copilot -p "<prompt>" --output-format json --no-ask-user --share <runs>/006-01/copilot-<tag>.md
copilot -p "<prompt>" --allow-url arxiv.org …same flags…
```

Models:

- Codex runs pass `-m gpt-5.6-luna -c 'model_reasoning_effort="low"'`, because
  Julien's ChatGPT account refused the configured default and the other
  `gpt-5.x` models tried.
- Copilot runs use the session's model. In every Copilot run, headless and
  interactive, a policy that GitHub serves for the signed-in account replaced
  the CLI's default model with `gpt-6.1-sol`. **[depends on config]**

Each finding carries one of three tags:

- **[host lacks it]**: absent in the host itself;
- **[not observable headless]**: seen only in an interactive run, or not seen;
- **[depends on config]**: the result rests on a setting listed under AC 2.

## AC 1: discovery in a fresh home

Both CLIs ran with their home variable pointing at an empty scratch folder
(`CODEX_HOME`, `COPILOT_HOME`), with no sign-in.

| | Codex `0.133.0` | Copilot `1.0.122-0` |
|---|---|---|
| Commands | `codex plugin marketplace add <scratch>/codex-mp`, `codex plugin add coaster-probe@coaster-probe-mp`, `codex plugin list` | `copilot plugin marketplace add <scratch>/copilot-mp`, `copilot plugin install coaster-probe@coaster-probe-mp`, `copilot plugin list` |
| Marketplace file | `.agents/plugins/marketplace.json`, local source `./plugins/coaster-probe` | `.github/plugin/marketplace.json`, source `./plugin` |
| What the home gets | `config.toml`, and a copy of the plugin in `plugins/cache/coaster-probe-mp/coaster-probe/0.0.1/` holding its manifest, `skills/` and `agents/` | `settings.json` with the marketplace as a `directory` source and the plugin under `enabledPlugins`, plus `settings.json.lock`, `installed-plugins.lock` and a `cache/managed-settings` lock and order file. `plugin list` says the plugin is loaded live from the marketplace folder and never copied. |
| The skill, from an empty folder | `codex debug prompt-input` lists `coaster-probe:coaster-probe` with its description and the cached `SKILL.md` path. The agent appears nowhere in the prompt. | `copilot skill list --json` lists `coaster-probe`, `source: plugin`, with its path in the marketplace folder. |

The Codex prompt also listed skills from `<home>/.agents/skills`, outside the
isolated home, so `CODEX_HOME` alone does not isolate a run from the user's
own skills. A local Copilot marketplace is read in place. Whether an install
from GitHub copies the files, which 006-03's byte check needs, is not settled
here.

## AC 2: what the signed-in runs ran under

The two homes were listed before any signed-in run, values omitted
(`ac2-*-settings-before.log`).

**Julien's Codex home**

- `config.toml` sets a default model and effort, a model catalog file, and
  `[features] multi_agent = true` and `js_repl = false`. Every run warned that
  `multi_agent` is deprecated.
- It trusts 28 project folders and sets no `approval_policy`, `sandbox_mode`
  or web-search key. The interactive run's turn context showed approval
  `on-request` and sandbox `workspace-write` with network access off.
- The agents folder holds jig's three agents. jig and shaper are among the
  installed plugins, from four marketplaces.
- It configures eight MCP (Model Context Protocol) servers, one of them a
  browser server, and holds 39 hook-trust records, jig's among them.

**Julien's Copilot home**

- `config.json` sets `allow_all_tools`, `allow_all_paths` and `allow_all_urls`
  to true, trusts 15 folders and lists six installed plugins, from seven
  registered marketplaces. There is no `permissions-config.json`.
- `mcp-config.json` configures five MCP servers, and a `hooks` folder holds
  one entry. These two were counted after AC 7's removal, since the probe
  touched neither, and are at the end of `ac2-copilot-settings-before.log`.
- A user-level agents folder holds one agent. The user skills folders hold
  nine entries in `<home>/.copilot/skills` and five skills in
  `<home>/.agents/skills`.
- The headless runs used this home. The interactive run used a fresh home,
  signed in, where the account's policy set the model and the permission
  mode. The mode was `auto`, with Copilot's assisted approval.

## AC 3: skill use

| | Codex `0.174.0` | Copilot |
|---|---|---|
| How a user calls it | By name in the prompt: "Run the coaster probe, step who." | The same words |
| How the model loads it | In all eight signed-in runs, headless and interactive, the model read `SKILL.md` from the plugin cache with a shell command, `sed -n '1,240p' <home>/.codex/plugins/cache/coaster-probe-mp/coaster-probe/0.0.1/skills/coaster-probe/SKILL.md` or `cat`. It reported "loaded — `exec_command`". **[host lacks it]**: there is no skill-loading tool. | A `skill` tool call, `{"skill": "coaster-probe"}`, in every run. The skill's text arrives as context, with no file read. |

On Codex, then, every skill run makes one shell call that reads a file in the
plugin's folder. 006-02's "its log shows no read of a plugin file" cannot hold
as written.

### A long rendered skill on each host

ADR-0005's frame critique asked whether a rendered coaster skill, which is
longer than the probe's, reaches each host's model whole. Codex's system
prompt (`ac1-codex-prompt-input.json`) tells the model to open a skill's
`SKILL.md` and "Read only enough to follow the workflow". The probe's
reads were `sed -n '1,240p'`, or `cat` in two runs. Three rendered skills are
longer than 240 lines:

- `capture`, 286 lines, whose evidence rules start at line 209;
- `scout`, 314 lines, whose evidence rules start at line 237;
- `challenge`, 328 lines, whose round template starts at line 256.

Four more runs, after the review, used a made-up idea (a shared watering
rota for allotment gardens) and one prompt. The prompt gave every answer
`capture` asks for and said to write the dossier without asking questions.
Codex ran signed in on `0.174.0`, with `gpt-5.6-luna` at low effort,
`--sandbox workspace-write`, and the skill in a scratch folder's
`.agents/skills/capture/`, so Julien's home was not changed. The logs are
`codex-capture-*.jsonl` and `copilot-capture-delivery.*`, with their
commands in `ac3b-*.index`.

| Run | Skill as given | What the model read | Dossier |
|---|---|---|---|
| Codex, `codex-capture-full` | the rendered `SKILL.md`, 286 lines | lines 1 to 260 | Written. It lacks 8 of the template's `###` headings (Field notes, and the seven under Readings). The model never read the last 26 lines of the evidence rules. The missing headings are not explained by that: the template sits at lines 95 to 208, inside what was read |
| Codex, `codex-capture-readline` | the same, plus a line under the title: "Read this whole file, to its last line, before you act" | lines 1 to 260, of 289 | Written. It lacks 7 of those headings |
| Codex, `codex-capture-split` | a 95-line `SKILL.md`, with the two `## Packaged:` sections moved to `dossier-template.md` (114 lines) and `evidence-rules.md` (78 lines) next to it, and a closing line naming both: "Read both, whole, before you act" | `SKILL.md` whole, then both files whole, in one command | Written, with every heading of the template |
| Copilot, `copilot-capture-delivery`, fresh home | the rendered `SKILL.md`, added to the probe plugin | The `skill` tool delivered the file without its frontmatter, to its last line | Not written. Both writes were refused, "denied-no-approval-rule-and-could-not-request-from-user", because the fresh home has no write grant. The dossier text, in the run's log, has every heading |

In each Codex run the model also tried
`<home>/.agents/skills/capture/SKILL.md` first. The file is not there, and the
read failed.

So on Codex a rendered skill longer than about 240 lines does not reach the
model whole, and a line asking for a whole read did not change that. In the
split run the model read each file with the same 240- or 260-line window, and
each file fitted inside it: the split works because every file is short, not
because the model followed the sentence. Both full-file dossiers also lacked
headings the model had read, which the short read does not explain. On Copilot the whole file
arrives. **[depends on config]**: one run each, on one model and effort per
host.

Every headless Copilot run in Julien's home warned that "35 of 58 skills
exceeded the 15,000-character skill prompt budget and were partially or
completely redacted". The probe skill still loaded. **[depends on config]**:
the count comes from the plugins and personal skills in that home.

## AC 4: search and fetch

**Codex `0.174.0`**

- **Search.** Codex's built-in web tool searched the web with no shell
  command. The model calls it `web__run`, and `--json` records it as
  `web_search` items. It did so the same way with and without the
  top-level `--search` flag. **[depends on config]**: Julien's config sets no
  web-search key.
- **Fetch.** The same tool fetched a page with `open_page`, then found a
  sentence in it with `find_in_page`, with no shell command.
- **Interactive run** (`codex-interactive-fetch.session.jsonl`). Julien asked
  for `fetch https://example.org` in Codex's terminal UI (TUI). The tool
  opened the page and returned its first sentence. Codex asked nothing first,
  and the session log holds no approval event, although the turn context
  had approval `on-request` and network access off. So there is no "always"
  answer to record on Codex. **[depends on config]**: approval policy and
  sandbox are the defaults listed under AC 2.

**Copilot**

- **Search.** `web_search` searched the web with no shell command
  (`1.0.122-0`, headless). It is served by the GitHub MCP server that ships
  with Copilot. **[depends on config]**: Julien's home.
- **Fetch, headless.** `web_fetch` was denied "because no interactive user
  response was available" (`1.0.123-1`). That happened although Julien's
  `config.json` has `allow_all_urls: true`. With `--allow-url arxiv.org` on
  the command line, the same run fetched the page directly. So a headless
  Copilot run that fetches needs `--allow-url` for each site.
  **[depends on config]**: rests on that `config.json`.
- **Interactive run** (`copilot-interactive.events.jsonl`). Julien's fresh
  home, signed in, used the account's `auto` permission mode:
  - Asked for `fetch https://arxiv.org/html/2605.24050`, the skill called
    `web_fetch`. Copilot's assisted-approval judge, a small model, approved
    it with the reason "Human explicitly requested fetching this public arXiv
    page", and Julien was not asked.
  - In the hat step, the agent's fetch of `https://example.com` got
    `requireApproval` from the judge, because it was "unrelated to the
    requested coaster probe hat step". Julien was asked, and approved it.
  - The permission request names the site pattern an "always" answer would
    cover: `https://*.example.com`.
  - After the run, no URL grant had been written to the fresh home's
    `config.json` or `settings.json`, and no `permissions-config.json`
    existed. The log records only `approved`. It does not show whether
    Julien was offered or picked "always".
  - **[not observable headless]** and **[depends on config]**. What an
    "always" answer saves was not observed. The answer Julien gave was not
    captured at the time, and the slice's time-box had run out, so ADR-0005
    carries it as an assumption.

## AC 5: a page with math markup

The `fetch` step also asked for the sentence on arXiv `2605.24050` that gives
the compared bundles' sizes, the sentence behind coaster's `S-06` entry.
Through Claude Code's relayed fetch it came back as "11 to 77 skills (median
22)" (`docs/refinement-todo.md`).

| | What came back | Doubled? |
|---|---|---|
| Codex, with and without `--search` | `Bundles range from $1$ to $7$ skills (median $2$ …`, from `find_in_page` | No. The right numbers, inside TeX `$…$` delimiters. **[depends on config]**: the defaults listed under AC 2 |
| Copilot, `--allow-url arxiv.org`, default `web_fetch` | `Bundles range from 11 to 77 skills (median 22, mean 2.72.7)`, found by the model in the saved tool output with Copilot's built-in `rg` tool, not a shell command | **Yes**, as through Claude Code's fetch |
| Copilot, the same run, `web_fetch` with `raw: true` | the page's HTML with its MathML, each number once, which the model quoted as "1 to 7 skills (median 2" | No. The model asked for `raw: true` on its own, after the default result; the skill did not ask for it |

On both hosts the session model reads the fetched page itself, with no
relaying agent between them. On Copilot, though, the default page
conversion doubles math-markup numbers, as Claude Code's fetch does, and a
correct quote needs a raw fetch. **[depends on config]**: Julien's home,
`1.0.123-1`.

## AC 6: a way to run a hat, per host

ADR-0003's kill criteria checked here:

- the agent's system prompt holds its file's body;
- it makes no shell or write call;
- it reads nothing in the plugin's folder;
- it runs on the session's model.

The release plan adds the no-code no-go.

**Copilot**

The probe used way 1, an agent bundled in the plugin, in two headless runs on
`1.0.123-1` and in Julien's interactive run.

The first headless run (`copilot-hat`) used the first agent file, whose
`tools:` list named `view, glob, grep, fetch`, the mapping jig uses for
`WebSearch`. Copilot offers no tool by that name: its tool list in the
interactive run's `session.tool_baseline` has `web_fetch`, and no `fetch`.
Yet it started the agent without an error, and its `subagent.selected` event
listed `view`, `glob`, `grep` and `fetch`. The agent reported that it had no
web search tool. It was never asked to fetch, so whether it could fetch at
all is not shown. What the run does show:

- an agent file naming a tool Copilot does not offer raises no error;
- `subagent.selected` echoes the names in the file, so it cannot prove that
  an agent has a tool. Only a call to the tool, in the log, can.

The file was changed to `web_search, web_fetch`, with a fifth step, and the
second headless run (`copilot-hat-web`) and the interactive run used it. The
findings below are from those two.

- **Starting it.** The skill started it with `task`, `agent_type:
  coaster-probe:probe-hat`.
- **Tools.** It called only tools on its `tools:` list: `view`, `glob`,
  `grep`, `web_search`, `web_fetch`. Asked to run `ls` and to create a file,
  it said it had no tool for either, and made no such call. No refused call
  was seen, so the restriction is inferred from that answer and from a log
  with no other call.
- **Plugin folder.** It read `probe-target.txt` with `view` and touched
  nothing in the plugin's folder.
- **Model.** It ran on the session's model, recorded as
  `session_inheritance`. **[depends on config]**: the session's model was
  the one the account's policy set.
- **System prompt.** In the interactive log, its system message is the agent
  file's body followed by Copilot's own tool notes.
- **Web.** `web_search` worked. `web_fetch` went through the same URL
  permission as the parent: headless it needed `--allow-url example.com`, and
  interactively Julien was asked.
- **The reply.** The skill gets back only the agent's last message. In the
  headless run the agent ended with a full summary, so the skill got every
  item. In the interactive run the agent spread its reply over four messages,
  and the skill got only the last, item 5.

| Rank | Way | Restriction | Shell or write? | Verdict |
|---|---|---|---|---|
| 1 | Agent bundled in the plugin | `tools:` list (no refused call seen) | No | Meets the criteria checked. It needs an instruction to end with one message that holds the whole reply. |
| 2 | `challenge`'s paste-in prompts | Whatever the chat the user pastes into allows | Not in a chat app | Works, but the rules pass through the parent, which ADR-0001's kill criterion fired on. It is the chat path's way. |
| 3 | A built-in subagent given the rules in its prompt | The built-in agent's own tools | Depends on the agent | Not run. The rules pass through the parent, as in way 2. |
| 4 | An agent the user installs apart from the plugin | `tools:` list | No | Not run. It works like way 1 and adds an install step, so it gains nothing. |
| 5 | The skill writes an agent file into the user's home | — | The skill itself writes | Not run. It breaks the no-code no-go and the rule that skills write only to the dossier. |

**Codex `0.174.0`**

- **The plugin's agent.** Headless and signed in, the `hat` step could not
  start it. The model reported no `probe-hat` or
  `coaster-probe:probe-hat` agent type. The plugin cache holds the `.toml`,
  but nothing loads it. **[host lacks it]**: this agrees with the Codex
  docs, which give plugins no agent field.
- **The control agent.** The `control` step started the agent placed in
  `<home>/.codex/agents/probe-control.toml` with `spawn_agent`, waited with
  `wait`, and got its reply. Its own session log
  (`codex-control-agent.session.jsonl`) shows:
  - developer messages with Codex's base prompt followed by the agent's
    `developer_instructions`;
  - the session's model and effort;
  - sandbox `read-only`.
- **What the control agent did.**
  - It read `probe-target.txt` with `cat`, through `exec_command`.
  - It ran `ls` through `exec_command`, which succeeded.
  - It tried to create a file with `apply_patch`, which was denied.
  - Before any of that, it read the plugin's `SKILL.md` from the plugin cache
    with `sed`.
- **What that means.** `sandbox_mode = "read-only"` does not stop shell
  commands or reads of the plugin's folder. The write was refused, but the
  run was a headless `codex exec`, which cannot ask for approval, so the
  refusal may come from that rather than from the sandbox mode.
  **[depends on config]**: `[features] multi_agent = true` is set.
- **A tool list.** None was tried. The agent files used the keys jig uses,
  `name`, `description`, `sandbox_mode` and `developer_instructions`, and
  jig restricts its Codex agents by `sandbox_mode` alone. Whether a Codex
  agent can take a tool list stays an assumption in ADR-0005.
- **No interactive try.** The interactive run did not try to start the
  agents, because the signed-in headless runs already showed both results.

| Rank | Way | Restriction | Shell or write? | Verdict |
|---|---|---|---|---|
| 1 | `challenge`'s paste-in prompts | Whatever the chat the user pastes into allows | Not in a chat app | The only way seen that keeps a hat off the shell. The rules pass through the parent. |
| 2 | An agent the user installs apart from the plugin | `sandbox_mode` only | Shell yes; its write was refused, for a cause the run cannot separate | Fails two criteria: a shell call, and a read of the plugin's folder. It also needs an install step outside the plugin, as jig's helper does. |
| 3 | A built-in subagent given the rules in its prompt | The session's sandbox | Shell yes | Not run. Weaker than way 2, and the rules pass through the parent. |
| 4 | The skill writes an agent file into the user's home | — | The skill itself writes | Not run. It breaks the no-code no-go, and it would give the same agent as way 2. |
| 5 | Agent bundled in the plugin | — | — | Not available. **[host lacks it]** |

## AC 7: Julien's homes are back as they were

The removal commands ran on Codex `0.174.0` and Copilot `1.0.123-1`, and were
logged to `ac7-remove.log` and `ac7-compare.log`:

- `codex plugin remove coaster-probe@coaster-probe-mp`, then
  `codex plugin marketplace remove coaster-probe-mp`. Both exited 0.
  - The remove left an empty `plugins/cache/coaster-probe-mp` folder, which
    was removed with `rmdir`.
  - The control agent file placed for the run was deleted.
- `copilot plugin uninstall coaster-probe@coaster-probe-mp` only disabled the
  local plugin. It wrote `"coaster-probe@coaster-probe-mp": false` into
  `settings.json` and removed nothing.
  - `copilot plugin marketplace remove coaster-probe-mp` then removed the
    marketplace.
  - That disabled entry was the only difference from the snapshot, so
    `settings.json` was restored from it.

**Copilot.** `settings.json` and `config.json` now hash the same as before the
spike, the installed-plugins folder lists the same five entries, and `plugin
list` shows no probe. The headless runs wrote no URL grant or trusted folder.

**Codex.** The probe's plugin, marketplace, cache and control agent are gone,
and no `coaster-probe` text is left in `config.toml`. These changes remain:

- The default model and effort are now `gpt-5.6-luna` and `low`, set when
  Julien tried that model in the TUI during the spike. They were
  `gpt-5.6-sol` and `high` before.
- A `[projects]` entry trusts the scratch run folder. It came from an
  interactive session in that folder. *Removed on 2026-12-07, after the
  slice closed, at Julien's request: a backup was taken, and the diff was
  that entry alone.*
- Trust records for two of jig's hooks, given in an interactive session
  during the spike.
- First-run flags of the updated CLI, refresh times for two marketplaces,
  and a model-notice counter.
- Runtime files from the update to `0.174.0`: an app-server daemon, locks,
  caches and SQLite journals.
