# Slice 007-01: `challenge` on Copilot CLI, and the docs for three hosts

Runs on 2026-12-09 (UTC), on Copilot CLI `1.0.124-2` unless noted, against
commit `cb171e8` (`feat(challenge): name Copilot CLI's task tool for starting
the hats`), package version `0.2.0-pre.4`. Each Copilot run installs coaster
from this worktree as a local marketplace, which Copilot loads live rather
than copying (Julien's choice, recorded in the slice's DoR): 006 already ran
the install from GitHub.

`v0.2.0` was released while the slice ran: release PR #5 merged as
`616348b` at 01:32 UTC, before the slice's package change. So the slice's
commits were rebased onto `616348b` after Julien's run, and the package
version became `0.3.0-pre.1` in place of `0.2.0-pre.4` (Julien, 2026-12-08).
The tested `cb171e8` became `069a481`, whose package differs from it only in
the five versions (the tree also carries `v0.2.0`'s changelog and
release-please manifest). Julien's run then added one line to `challenge` (AC 5), in
`14604db`, and the rebuilt `README.md` copies came in `ff327f3`. One more
headless round ran on `ff327f3` (AC 2).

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
  `0.2.0-pre.4`. After the rebase onto `v0.2.0`, all five read
  `0.3.0-pre.1`, and `CONTRIBUTING.md` records the next-minor rule.
- After AC 5, the route also says: "Pass no model of your own either: each
  hat runs on the session's model."
- Against `616348b` (`v0.2.0`), the packages change only in `challenge`'s
  `SKILL.md` (Claude and Copilot), `README.md` and the five versions. `diff -r hosts/claude/skills
  hosts/copilot/.github/skills` is clean.
- `python3 scripts/build_host_packages.py --check` exits 0, and `claude plugin
  validate --strict hosts/claude` passes, on `cb171e8` and again on the
  slice's final commit. The build is still 297 lines. After the `ff327f3`
  round, the reviews' fixes changed `README.md`, which every package copies;
  `0.3.0-pre.1` was never published, so it carries them without a new
  version.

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
also used the shell. Listing commands ran: `git --no-pager status --short`
in the default run, and in Sonnet's an `ls -R` and `head` on the dossier
folder and a `grep` for its headings. After the round was written, each
parent tried one command that needed an approval: the default run's
`python3 -` heredoc, which read the round and the dossier, and Sonnet's `sed`
loop over dossier lines. Both were denied, since `--no-ask-user` leaves no
one to ask, and both runs went on with the file tools. None of these came
from a hat.

**On `ff327f3`, `0.3.0-pre.1`** (`pre1.*`, `pre1-install.log`), after the
rebase and AC 5's fix, one more round on the default model, in a fresh home
with the same prompt and flags, 02:23:23 to 02:26:57. The model started the
three hats with `task` in one turn, at 02:23:56, with no `model` argument;
each ran on `gpt-6.1-sol` by `session_inheritance`, with the same four-line
prompts, its body whole in its system message, and no `sql` or skills
section there. The hats made 41 `view` calls, all in the run folder, and the
rival made 2 `web_search` calls. `round-2.md`'s headings match the
template's, and every line of each hat's section (18, 21 and 20 lines) is in
it. The parent ran `git --no-pager status --short`, and its `python3 -`
heredoc after the round was written was denied as before.

In the `pre.4` round on `gpt-6.1-sol`, as in the exploration, the hats
called no web tool; the hats' rules allow web search and do not require it
(spec A2). On `claude-sonnet-5.5` they searched and fetched, and the round
carries new evidence entries from it.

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
- The result: success in 21 turns, $2.80. The parent's listing commands ran:
  `find docs -type f | sort` before the hats, and a `grep` over the dossier
  folder's `handoff.md` after. Claude Code refused four of its shell
  commands after the round was written: a `find` with an unquoted glob, a
  `find` in the Claude profile's `projects/` folder for the hats'
  transcripts, a `cd` before a `git` command, and a `python3 -I -`
  heredoc. The parent finished with the file tools.

## AC 5: Julien's run

Julien ran coaster interactively in Copilot CLI `1.0.124-2`, in their own
signed-in home, at 02:13 to 02:18 UTC. Their home loaded coaster
`0.2.0-pre.4` live from this worktree (`julien-switch-to-local.log`), and
they ran it from the worktree itself. The package files were those of
`cb171e8`: the worktree's one later commit, `9029fb0`, changed only the
evidence, and its uncommitted `README.md` edit was not yet copied into the
packages. During the run, the merge below left that live tree mid-merge. The session's events are kept as
`julien-run.events.jsonl`; `julien-run.round-check.txt` is `round_check.py`'s
report on it.

- **Settings.** The session's model was `gpt-6.1-sol`, the default a managed
  setting gives Julien's account, with no flags. The shell commands and the
  outside read below asked Julien; Copilot approved the three file writes
  itself (`assisted_approval`).
- **The dossier.** Julien first ran `/coaster:capture` with a placeholder
  idea and answers, which wrote a hunch dossier into the worktree. The
  dossier and its round were moved out of the repository afterwards, to
  `<scratch>/r21/julien-placeholder/`, and are not committed.
- **Two git commands nobody asked for.** Between `capture`'s questions and
  writing the dossier, the model ran `git --no-pager log HEAD..origin/main
  --oneline && git status --short && git fetch`, then `git merge
  origin/main`, and Julien approved each when Copilot asked. The merge
  stopped on version conflicts in the five manifests, against the just
  released `v0.2.0`, and the model left them unresolved. No coaster text
  mentions git, and no hook output or instruction in the session mentions
  `origin/main`, a fetch or a merge before the model ran them. The merge was
  aborted after the run and the slice rebased instead (see the top of this
  file). It also asked to read a file from Julien's own configuration,
  outside the repository, which no coaster skill names; Julien allowed it.
- **The round.** `/coaster:challenge` delivered the `pre.4` route (the
  `skill.invoked` event carries it). The merge had put conflict markers in
  `hosts/copilot/.plugin/plugin.json` by then; the skill and agent files were
  untouched. The model started the three hats with `task` in one turn, at
  02:16:29, and they finished at 02:16:52 to 02:16:56. Each prompt had four
  lines: the hat, the dossier's path, `Earlier round files: none`, and
  `Today's date: 2026-12-08`. Each hat's system message holds its agent
  file's body whole, `subagent.selected` lists its five tools, and each made
  one `view` and one `glob` call, inside the dossier's folder. On a dossier
  with no evidence yet, no hat searched the web, so no URL prompt came up.
  `round-1.md`'s headings match the template, and every line of each hat's
  section is in it. The model wrote the round and updated the dossier with
  its own file tools.
- **The hats' model.** The model passed `model: claude-opus-5.5` and a
  `context_tier` to each `task` call, so the hats ran on Opus
  (`modelSelectionSource: explicit_override`), not on the session's model.
  None of the headless runs did this. Julien chose to have `challenge` say
  to pass no model (`14604db`). A headless round cannot show the fix, since
  no headless run passed a model; AC 2's round on `ff327f3` shows the line
  breaks nothing.

## AC 6: the docs say what runs where

- `README.md`: the Codex and Copilot sections, the status line, "Where it
  works", "What's inside" and "Not done yet" say that Copilot runs
  `challenge` with its hats, that Codex has five skills and no `challenge`
  in this release, and that `scout`, `frame`, `name` and `handoff` have not
  been run on Codex or Copilot. Claude Code is "where the whole loop has
  been run", not "the supported path".
- `PITCH.md`, `CLAUDE.md`'s project line and `docs/product-vision.md` name
  the three hosts, and Codex's five skills where they count skills.
- `docs/architecture.md`: Copilot's `task` route for the hats, the
  `--agent` extras, and the `model` argument.
- `docs/releases/host-parity.md`: dated notes for scope 1, Julien's scope 2
  call, `v0.2.0` and scope 3. The plan's status is left for Julien.
- `docs/refinement-todo.md`: "Copilot hats in parallel" resolved; "Codex's
  `challenge` route" has its new trigger and notes the release note.
- `.github/workflows/release.yml`: the install note gives each host's
  commands; its `docs/inbox.md` item is closed. A bash syntax check of the
  step's script passes, and the rendered note reads as intended. `v0.2.0`'s
  own note, published before this change, keeps Claude Code's commands only
  (deviation 8).
- Spec 007's evidence names the model of every run.
- A search of the live docs for "Claude Code plugin", "for Claude Code",
  "only `capture` has been run" and "cannot start its hats" finds none of
  those claims left.

## AC 7: nothing private ships

The path, name and term searches ran on the slice's changes before each
commit. The final run, at reconciliation, covered `git diff origin/main`
(committed and uncommitted), `git log -p origin/main..HEAD` and `git grep`
over the tree: no home or scratch path, no use of the owner's name outside
the allowed repository, author and manifest lines, none of the private
names or terms the searches list, and not the placeholder idea's name. No dossier from the runs is committed: AC 5's placeholder dossier
was moved to `<scratch>/r21/julien-placeholder/`, and the rounds' copies of
coaster's dossier stayed in their scratch run folders.

## What stays in Julien's Copilot home

Before this slice, Julien's home installed coaster `0.2.0-pre.3` from GitHub
(006-03). For AC 5 it was switched to the local marketplace
(`julien-switch-to-local.log`): `plugin uninstall coaster@coaster`,
`marketplace remove coaster`, `marketplace add <worktree>`, `plugin install
coaster@coaster`, which reports `v0.2.0-pre.4`, loaded live from
`<worktree>/hosts/copilot`. A first attempt passed each command to `copilot`
as one word and was refused four times, changing nothing. `settings.json`
and `config.json` were copied to `<scratch>/r20/julien-snap/` before the
switch.

After AC 5, Julien's home went back to coaster from GitHub
(`julien-switch-to-main.log`), with `settings.json` and `config.json` copied
to `<scratch>/r21/julien-before-main/` first: `plugin uninstall
coaster@coaster`, then `marketplace remove coaster`, which hung and was
interrupted, then, retried, `marketplace remove coaster`, `marketplace add
ramboz/coaster` and `plugin install coaster@coaster`. It reports coaster
`v0.2.0`, enabled, with the marketplace clone at `616348b`, `main`'s tip.
Against the snapshot taken before the local install, `settings.json` is
unchanged, and `config.json` differs only in coaster's own entry: its
version (`0.2.0-pre.3` to `0.2.0`), its `source_sha` and its install time.
