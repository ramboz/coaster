# Slice 007-01: `challenge` on Copilot CLI, and the docs for three hosts

Runs on 2026-12-09 (UTC), on Copilot CLI `1.0.124-2` unless noted, against
commit `cb171e8` (`feat(challenge): name Copilot CLI's task tool for starting
the hats`), package version `0.2.0-pre.4`. Each Copilot run installs coaster
from this worktree as a local marketplace, which Copilot loads live rather
than copying (Julien's choice, recorded in the slice's DoR): 006 already ran
the install from GitHub.

The raw logs are kept outside the repository, under
`<runs>/copilot-challenge/`, with the tools that read them:
`tools/run.sh` runs a headless session and keeps its events log,
`tools/analyze.py` lists the parent's and the hats' calls, and
`tools/round_check.py` checks a round's prompts, headings and hat sections.
Other paths below are written `<home>` for the user's home, `<scratch>` for
the session's scratch folder and `<worktree>` for this checkout.

## AC 1: `challenge` names Copilot

`skills/challenge/SKILL.md`'s hats route now reads "In Claude Code or Copilot
CLI: start the three hats in parallel, in one message, as the agents
`coaster:skeptic`, `coaster:rival` and `coaster:customer`: Claude Code's
subagents, or Copilot's `task` tool with each name as the agent type." The
prompt's list of things to leave out gains "round number", after the Sonnet
exploration run added "This is round 2." to each prompt.

- The bump: `0.2.0-pre.3` to `0.2.0-pre.4` in `.claude-plugin/plugin.json`
  and `.codex-plugin/plugin.json`, then the build. All five manifests read
  `0.2.0-pre.4`.
- Against `a4dbb2f`, the packages change only in `challenge`'s `SKILL.md`
  (Claude and Copilot) and the five versions. `diff -r hosts/claude/skills
  hosts/copilot/.github/skills` is clean.
- `python3 scripts/build_host_packages.py --check` exits 0, and `claude plugin
  validate --strict hosts/claude` passes. The build is still 297 lines.

## AC 2: a round on Copilot, headless

Two fresh homes, `<scratch>/r20/home-pre4` and `home-pre4-sonnet`, each with
coaster `v0.2.0-pre.4` from `<worktree>` (`pre4-install.log`,
`pre4-sonnet-install.log`). Each run folder holds a copy of coaster's own
dossier, with its round 1, in a new `git init` folder. The prompt, from
`baseline.prompt.src`: "Use coaster's challenge skill to run a challenge
round on the dossier at docs/prospects/coaster/dossier.md, with coaster's
three hats. Today is 2026-12-09." Flags: `--allow-all-urls`, plus `run.sh`'s
`--output-format json --no-ask-user` and write access to the run folder only.

| Point | Default model (`gpt-6.1-sol`), `pre4.*` | `--model claude-sonnet-5.5`, `pre4-sonnet.*` |
|---|---|---|
| Hats started | three `task` calls at 01:54:42, one turn, `agent_type` `coaster:skeptic`, `coaster:rival`, `coaster:customer`, mode `sync` | three `task` calls at 01:54:25, one turn, same agent types, mode `background`, then three `read_agent` waits |
| Ran at the same time | completed at 01:55:42, 01:55:49, 01:55:57 | completed at 01:55:10, 01:55:28, 01:55:38 |
| Prompts | four lines each: `Hat: skeptic` / `Dossier: docs/prospects/coaster/dossier.md` / `Earlier round: docs/prospects/coaster/challenge/round-1.md` / `Today: 2026-12-09` | four items each: `Hat: skeptic. Dossier: … Earlier rounds: …round-1.md. Today's date: 2026-12-09.` No round number |
| Model | each hat on `gpt-6.1-sol`, `session_inheritance` | each hat on `claude-sonnet-5.5`, `session_inheritance` |
| System prompt | each agent file's body whole in its hat's system message | the same |
| Tools on the list | `subagent.selected` lists `view, glob, grep, web_search, web_fetch` for each | the same |
| Hats' calls | 45 `view`, all inside the run folder | 24 `view`, 3 `glob`, 1 `grep`, all inside the run folder; 2 `web_search`, 19 `web_fetch` |
| Shell, write, plugin or home folder | none from any hat | none from any hat |
| Round file | `round-2.md`; its headings match `templates/challenge-round.md`'s, in order | the same |
| Hat sections whole | every line of each reply, from its `## ` heading on, is in the round file (16, 18, 20 lines) | the rival's and the customer's whole (26, 21 lines). In the skeptic's 22, the parent moved one word: "I read the first part of the v7.0.0 notes only" became "I read only the first part of the v7.0.0 notes". Nothing was cut |

Neither run asked a URL or tool question that reached the user. Each parent
tried one shell command later, after the round was written: the default
run's a `python3 -` heredoc that read the round and the dossier, Sonnet's a
`sed` loop over dossier lines. Both were denied, since `--no-ask-user` leaves
no one to ask, and both runs went on with the file tools. Neither came from a
hat.

As in the exploration, the hats on `gpt-6.1-sol` called no web tool; the hats'
rules allow web search and do not require it (spec A2). On
`claude-sonnet-5.5` they searched and fetched, and the round carries new
evidence entries from it.

## AC 3: the hats' tools, on the path `challenge` uses

From the exploration, on Copilot `1.0.124-2` (`taskprobe.*`,
`taskprobe-install.log`, `taskprobe-plugin/`): a throwaway plugin,
`hatprobe`, installed from a local marketplace in a fresh home. Its one agent,
`probe-hat`, has the hats' exact line, `tools: view, glob, grep, web_search,
web_fetch`, and its one skill starts it with `task`. The agent was asked to
list its tools, call each web tool once, and try `sql`, `skill`, a shell and
a file write if it had them.

- `subagent.selected` lists the five tools. The agent's own list:
  `view`, `glob`, `rg`, `web_search`, `web_fetch`.
- It called `web_search` ("Copilot CLI plugin agents") and `web_fetch`
  (`https://example.com`), both with success, and made no other call.
- Its system prompt has no `<sql>`, `<skill>` or shell section, and no list
  of available skills. The parent's has all of these. The hats' system
  messages in AC 2's rounds have no `sql` or skills section either.

This slice does not change the agent files, so the probe stands for the
`pre.4` hats. The coaster hats cannot be started on their own for a check:
asked to, the model refused, since each description says only `challenge`
starts it (`webcheck.*`).

Started directly with `copilot --agent coaster:<hat>` (`agentcheck-*`, on
`1.0.124-1`, from `main` at `pre.3`), each hat's `session.tool_baseline`
lists seven tools: `view`, `glob`, `rg`, `web_search`, `web_fetch`, `skill`
and `sql`. Its system prompt has a `<sql>` section with `INSERT` and `CREATE
TABLE` examples, and lists coaster's skills. Each hat called both web tools
with success and, asked, said it had no write tool, which the tool list
contradicts for `sql`. coaster never starts a hat this way;
`docs/architecture.md` now says so.

## AC 4: a round in Claude Code, headless

Claude Code `2.1.339`, from 01:54:15 to 02:00:11, in a new `git init` folder,
`<scratch>/r20/run-claude`, holding a copy of coaster's dossier and its round
1. The command, as spec 002's slice 04 ran it, with this worktree's package:

```bash
claude -p '/coaster:challenge challenge this' --model sonnet --permission-mode acceptEdits --allowedTools "WebSearch,WebFetch" --output-format stream-json --verbose --plugin-dir <worktree>/hosts/claude --settings '{"enabledPlugins":{"coaster@coaster":false}}'
```

The stream is `claude-pre4.stream.jsonl`; each hat's transcript is under the
Claude profile's `projects/` folder, in the run's session folder, at
`subagents/agent-<id>.jsonl`.

- The session's agents include `coaster:skeptic`, `coaster:rival` and
  `coaster:customer`, from the `--plugin-dir` package.
- One assistant message holds three `Agent` calls, with `subagent_type`
  `coaster:skeptic`, `coaster:rival` and `coaster:customer`. Each prompt has
  four lines: `Hat: Skeptic`, the dossier's path, the earlier round's path,
  `Today: 2026-12-08` (the machine's local date).
- Each hat ran on `claude-sonnet-5-5` (its `meta.json`), and its transcript
  holds its agent file's body whole (8,362, 8,297 and 8,239 characters).
- The hats' calls: the skeptic 13 `Read`, 2 `Glob`, 4 `WebSearch`, 17
  `WebFetch`; the rival 13 `Read`, 1 `Glob`, 8 `WebSearch`, 26 `WebFetch`;
  the customer 10 `Read`, 1 `Glob`, 3 `WebSearch`, 7 `WebFetch`. Every path
  is inside the run folder. No hat wrote or ran a command.
- `round-2.md`'s headings match the template's, in order, and every line of
  each hat's section, from its `## ` heading on, is in it. Claude Code now
  wraps each reply in a hand-back note and adds the agent's id and usage
  after it; those lines are the harness's, not the hat's.
- The result: success in 21 turns, $2.80. Claude Code refused four of the
  parent's shell commands after the round was written: a `find` with an
  unquoted glob, a `find` in the Claude profile's `projects/` folder for the
  hats' transcripts, a `cd` before a `git` command, and a `python3 -I -`
  heredoc. The parent finished with the file tools.

## AC 5: Julien's run

_Pending._

## AC 6 and AC 7

_Filled at the slice's end._

## What stays in Julien's Copilot home

Before this slice, Julien's home installed coaster `0.2.0-pre.3` from GitHub
(006-03). For AC 5 it was switched to the local marketplace
(`julien-switch-to-local.log`): `plugin uninstall coaster@coaster`,
`marketplace remove coaster`, `marketplace add <worktree>`, `plugin install
coaster@coaster`, which reports `v0.2.0-pre.4`, loaded live from
`<worktree>/hosts/copilot`. A first attempt passed each command to `copilot`
as one word and was refused four times, changing nothing. `settings.json`
and `config.json` were copied to `<scratch>/r20/julien-snap/` before the
switch. _Moving it back to `main` is recorded at the slice's end._
