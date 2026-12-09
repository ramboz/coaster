# Learnings

> Status: Draft (wizard-generated)
>
> Dead ends, failed approaches, and "we tried X and here's why it didn't work."
> The institutional memory that ADRs don't capture — these are not decisions,
> they're anti-patterns and gotchas discovered in practice.
>
> Update via `/jig:memory-sync` during reconciliation.

<!-- Learnings below. Format: ## Title, followed by what happened and what to do instead. -->

## A refused read can degrade a skill without any error

A headless `capture` run was refused the plugin's own template, carried on, and wrote 9 of the template's 22 headings without reporting a problem. An earlier 3 of 3 result had hidden this because those runs were granted `Read`. Test a skill with no `--allowedTools` grant and check `permission_denials` in the result, not the model's summary.

## Write searches for private strings so they cannot match themselves

A check for a home path written literally in a spec matches the spec once it is pushed. Use a bracketed form in the pattern, such as `[r]amboz`. Run the search over every review sidecar too, since jig's `reviews/.candidates/` files hold absolute paths and are git-ignored for that reason.

## Check the remote right before any publishing step

Another session published this repository, public and with its full history, while a review for publishing it was still running. Right before creating or pushing a repository, run `git remote -v` and `gh repo view`, because their state can change between steps.

## Python bytecode carries absolute paths

A `.pyc` file committed by accident held the absolute path of its source file. Ignore `__pycache__/` and `*.pyc` from the start, and include binary files in any search for private strings.

## A signed-in disposable profile picks up synced plugins and skills

A new `CLAUDE_CONFIG_DIR` was clean at sign-in, and coaster was its only plugin. By the second run, account-synced plugins (jig, data, cowork-plugin-management) had joined it. The synced `deep-research` skill was there from the first session's start, which `scout` would hand research to. Check every run's stream-json `init` event (`plugins` and `skills`), and disable such plugins with `claude plugin disable`. Block skills with `Skill(...)` deny rules in that profile's settings, not in your own. In 002-03, `claude plugin list` right after the sign-in session showed only coaster, yet the synced plugins loaded at the start of the next session, an interactive one, and jig's hooks wrote four files in the run folder. So list the plugins again after the first real session, or, before it, disable them by name: `claude plugin disable` writes `"<name>@synced": false` into the profile's `enabledPlugins`. Setting that before the plugins are listed has not been tried.

## "Don't ask again" on `python3 "<path>"` saves `Bash(python3 *)`

In Claude Code 2.1.322, answering "Yes, and don't ask again" to a helper run as `python3 "<script>" ...` saved `Bash(python3 *)` in the project's `.claude/settings.local.json`. That rule allows any Python command. An allow rule must also quote a path the way the command does: an unquoted rule did not match a quoted command. A wildcard for a version folder also matches a `../..` path out of it. Probe the saved rule before relying on a prompt being narrow. Since ADR-0004 (2026-12-07), coaster ships no helpers, so this applies to any other skill that runs a script.

## A release-please manifest at `0.0.0` means "never released"

Seeding `.release-please-manifest.json` at `0.0.0` does not make the first release `0.1.0`. release-please uses the manifest's version as a stand-in previous release only when that version is not `0.0.0`; otherwise it takes the package's `initial-version`, which defaults to `1.0.0`. A frame review caught this before spec 003 merged. Set `initial-version` beside a `0.0.0` seed, and read the version in the release PR's title before merging it.

## A docs-only merge opens a release PR

jig's and servo's CONTRIBUTING tables say `docs` does not release. Their configs show `docs` in the changelog, and servo's `v0.2.1` holds only a Documentation section. With that config, a docs-only merge such as a new spec opens a patch release PR. Describe release behaviour from the config and the tags, not from a sibling's prose.

## Validate the plugin folder, not the repository root

`claude plugin validate --strict .` fails at coaster's root, because `--strict` turns the warning about the root `CLAUDE.md` into an error. Validate `hosts/claude` and `.claude-plugin/marketplace.json` instead. Neither needs a sign-in: both pass with an empty `CLAUDE_CONFIG_DIR`, on macOS and on GitHub's Ubuntu runner.

## release-please's PR gets no checks, and a blank squash body still gets trailers

coaster's first release PR, opened by `github-actions` with the default token, ran no workflow, because events made with `GITHUB_TOKEN` start none. Run `--check` and `claude plugin validate --strict hosts/claude` on its branch by hand before merging it. Separately, with `squash_merge_commit_message: BLANK`, GitHub still appends `Co-authored-by:` trailers from the squashed commits; release-please ignores them, but "empty body" is not literally true.

## Headless subagents run in the background, and cannot ask

In Claude Code 2.1.322, a headless `claude -p` parent started its subagents in the background. The `Agent` call's `tool_result` is only a launch notice. The subagent's reply arrives later as a `system` event of subtype `task_notification` with the same `tool_use_id`: its `summary` is the reply, identical to the subagent transcript's last message, and its `usage` holds tokens, tool uses and time. Such a run ends with several `result` events, so collect `permission_denials` from all of them. A background subagent cannot ask for permission, so a Bash command that `acceptEdits` does not allow by itself, such as `ls -R …; cat …; for f in …`, is denied. Slice 002-02 found this in nine of fifteen built-in hats.

## A subagent's system prompt is in its transcript, not in the stream

The stream-json log carries each `Agent` call's `prompt`, not the subagent's system prompt. The subagent's own transcript does, at `$CLAUDE_CONFIG_DIR/projects/<run folder>/<session>/subagents/agent-<task id>.jsonl`, in an attachment of type `prompt_snapshot`. Match an `Agent` call to its task with the `task_started` event. For a plugin agent, the first block equals the agent file's body, apart from surrounding whitespace (2.1.322). Its `tools` line held: a hat limited to `Read, Grep, Glob, WebSearch, WebFetch` made no other call, and `model: inherit` ran on the session's Sonnet and Opus. An interactive session's transcript has no `init` or `task_started` event. There, each subagent's `agent-<id>.meta.json`, beside its transcript, names its `agentType` and the `toolUseId` of the `Agent` call that started it (002-03).

## A copied profile is not signed in

Copying a signed-in `CLAUDE_CONFIG_DIR` to a new path gives a profile that answers "Not logged in", because the sign-in is not stored in the folder. To run a local `--plugin-dir` build in place of an installed plugin without touching the profile, disable the installed one for that run only: `--settings '{"enabledPlugins":{"coaster@coaster":false}}'`. The `init` event then lists the `--plugin-dir` copy as `coaster@inline`.

## A fresh profile starts in auto mode

In Claude Code 2.1.322, a new `CLAUDE_CONFIG_DIR` with no `permissions.defaultMode` ran its first interactive session in auto mode, with no flag given. Its `.claude.json` then held `hasSeenAutoDefaultNotice` and `hasResetAutoModeOptInForDefaultOffer`. In auto mode most prompts never show, and slice 002-03 saved no "don't ask again" rule to record. For a run that must show prompts, set `permissions.defaultMode: "default"` in the profile's settings, pass `--permission-mode default`, and check the transcript's permission-mode entries afterwards.

## A session's scratch folder does not keep a run's record

Slice 002-03 kept its profile, run folder, session transcript and scripts in the Claude Code session's scratch folder. It was cleared 18 days after the run, before the slice closed. The record had to be rebuilt from the session's own log, and the resume it was waiting on was never read. Keep a run's raw record in a lasting folder outside the repository until its slice is DONE.

## An eval run does not record the skill listing

A `claude plugin eval` run's trace names the skills it lists but holds neither their descriptions nor the listing's size, and `/skill-doctor` is not available inside it. Measure the listing headless instead: `claude -p "/context"` in an empty folder, with `--setting-sources project` and `--plugin-dir` on the package. To find the headroom, shrink the budget with `skillListingBudgetFraction` or `SLASH_COMMAND_TOOL_CHAR_BUDGET` until a description lists at under 20 tokens. Do not wait for the debug log's over-budget warning: in spec 004 none appeared even at 0.1%, where every coaster description was dropped.

## Background subagents split an eval run's trace

`challenge`'s hats run in the background. When each reports back, the session resumes with a new query, so the run's `trace.jsonl` holds several `result` events. The first one's `total_cost_usd` is lower than the eval's `costUsd`, which matches the last. Read the cost from the last event. Turns counted by message id do not line up with `max_turns` either, so do not set a limit from that count without a margin.

## A negative grader passes until something shows it can fail

In spec 004's 160 counted runs, every `min: 0, max: 0` hat grader passed. None had met a run that started a hat, since the cases where hats belong carry no such grader. A probe-only copy of a hat case, with the negative graders added, showed them failing. Run each negative grader once where it must fail before relying on its passes.

## A craft pass picks its skill from `candidates`, run in full

`review.py pr-review` takes a `--richer-skill` pick from the file `candidates` writes. 004-01's craft build named `pr-review`, but `candidates` had not run, so jig dropped the pick, and `--non-interactive` turned off the check that stops the build there. The pass used jig's bundled baseline instead of Julien's own `pr-review`, and its record's `prompt_source` still names `pr-review`. In this repository, run `review.py candidates pr_review --pass craft` first, read all of it, and pass the skill with `--richer-skill`. In 004-02, jig 2.18.0 listed `pr-review` only as speculative, under its own `independent-review` as high-confidence, so pick it by name. Leave out `--non-interactive` in a session someone is watching, and check that the prompt names the skill's `SKILL.md` before starting the reviewer.

## A craft record lists every installed skill

A craft record written after `candidates` holds `shown_candidates`, with every skill installed on the reviewing machine. In 004-02 that was 126 names, some from work outside coaster, in a public repository. Keep the high-confidence tier and the applied skill, say in the body how many were left out, and run `check-reviews` again. Earlier records on `main` hold up to 61 names.

## The fetch tool reads math-markup numbers twice

On arXiv's HTML pages, each number in a formula is a MathML element that carries the digit twice: as `<mn>1</mn>` and as its TeX annotation. Claude Code 2.1.337's fetch tool joins the two, so "1 to 7 skills (median 2)" comes back as "11 to 77 skills (median 22)". A `web-fetch` agent quotes that text faithfully, so a check that reads quotes cannot see the error. coaster's own `S-06` was grounded through the same tool and had been wrong since 2026-10-21. A figure from such a page needs the page's HTML or PDF read by hand (spec 005, round 2).

## A fetch prompt's "don't ask again" saves one site's rule

In Claude Code 2.1.337's default permission mode, a fetch made inside the `web-fetch` agent asks once for each site, headed "Fetch · from the web-fetch agent". "Yes, and don't ask again for <site>" saves `WebFetch(domain:<site>)` in the project's `.claude/settings.local.json`, and the permission mode stays `default` (slice 005-01, AC 6).

## Read-only Bash runs without a prompt in default mode

In Claude Code 2.1.337 under `--permission-mode default`, with Bash offered but not granted, most read-only commands, such as `ls`, `find`, `cat` and `sed -n`, ran without asking, some of them joined with `&&`; one read-only `cd … &&` call was refused, for no reason the log gives. Every call that wrote a file, read outside the run's folder, used a loop or command substitution, or ran `python3` was refused. So a log with Bash calls does not mean a grant was given, and a log with none does not prove the model did not want one: count the denials too (slice 005-01).

## npm's current description is in `/latest`

The full record at `registry.npmjs.org/<name>` lists every version. For a package with many, the top-level description falls past the 40,000 characters a fetch reads in full, and the model reports an old version's text. Take the description from `registry.npmjs.org/<name>/latest`. Keep the full record for the existence check: `/latest` gives the same 404 for a free name as for an unpublished one (slice 005-01, round 1).

## Codex reads only the start of a long skill

Codex CLI lists a skill's path, and its system prompt tells the model to open the file and "Read only enough to follow the workflow". On `0.174.0`, with `gpt-5.6-luna` at low effort, the model opened coaster's rendered `capture` with `sed -n '1,260p'` and wrote the dossier, so the end of the 286-line file, part of the evidence rules, never reached it. A line under the title asking for a whole read changed nothing. The same text split into a short `SKILL.md` that names two packaged files was read whole, each file with the same 240- or 260-line read, inside which each one fitted (slice 006-01). So on Codex, keep each skill file under 200 lines, a margin under that read, and name the rest as files.

## Copilot's default fetch doubles math-markup numbers too

On Copilot CLI `1.0.123-1`, `web_fetch` converts a page the same way Claude Code's fetch does, and arXiv's "1 to 7 skills (median 2)" came back as "11 to 77 skills (median 22)". The model got the right numbers only by fetching again with `raw: true` and reading the MathML. Codex CLI's web tool returned them once, inside TeX `$…$` delimiters (slice 006-01).

## A Copilot agent's tool names are not checked

On Copilot CLI `1.0.123-1`, an agent whose `tools:` list names a tool Copilot does not offer starts without an error. A probe agent listing `fetch`, the name jig maps `WebSearch` to, had no web search tool, and Copilot offers no tool called `fetch`. Yet the session log's `subagent.selected` event listed `fetch` among the agent's tools: it echoes the file. So the proof that an agent has a tool is a call to it in the log (slice 006-01).

## `codex exec` waits on stdin when it is not a terminal

Run in the background or from a script, `codex exec "<prompt>"` printed "Reading additional input from stdin..." and waited for minutes. Close stdin with `< /dev/null` (slice 006-01).

## Copilot's plugin uninstall only disables a local plugin

On Copilot CLI `1.0.123-1`, `copilot plugin uninstall` on a plugin from a local marketplace left it in `settings.json`, disabled. Snapshot `settings.json` before a test install, and restore it after checking that the plugin's entry is the only difference (slice 006-01).

## Codex installs a repository's `.agents` marketplace first

On Codex CLI `0.174.0`, `codex plugin marketplace add owner/repo --ref <ref>` read the repository's root `.agents/plugins/marketplace.json`, though the root also holds a `.claude-plugin/marketplace.json`, a legacy path for Codex, with the same marketplace and plugin names. `codex plugin list` would show `coaster@coaster` either way, so check what Codex cached: its manifest, version and files (slice 006-02).

## Codex lists skill paths through a roots table

On Codex CLI `0.174.0`, `codex debug prompt-input` writes each skill's path as `r<N>/<skill>/SKILL.md`, and a "Skill roots" table sets each `r<N>` to a folder. `0.133.0` wrote full paths. A check that looks for a cache path in the prompt must read the table first (slice 006-02).

## Copilot pins a marketplace branch with `#`

On Copilot CLI `1.0.123-1`, `copilot plugin marketplace add owner/repo#<ref>` installs from a branch: Copilot passes the ref to `git clone --branch`. Copilot clones a GitHub marketplace into `<home>/Library/Caches/copilot/marketplaces/_pinned/`, outside `COPILOT_HOME`, so a fresh `COPILOT_HOME` shares that cache, and undoing a test install means clearing the clone too (slice 006-03).

## Check a Copilot skill's delivery in the session's events

On Copilot CLI `1.0.123`, the `skill` tool's result is a one-line notice, so the run's output does not show what the model received. The session's `events.jsonl`, under `$COPILOT_HOME/session-state/<sessionId>/`, with the id on the last line of `--output-format json` output, does: `skill.invoked` carries the content sent, the `SKILL.md` after its frontmatter, and `skill.context_delivered_ref` carries its SHA-256 as `contentId`. The 15,000-character skill budget is shared across a home's skills and cuts descriptions in the system prompt's listing, leaving some skills to "invoke by name", not the bodies it delivers (slice 006-03).

## Copilot skips a skill whose description is over 1024 characters

On Copilot CLI `1.0.123-2`, a session in a home with such a skill starts with "Failed to load 1 skill", and `copilot skill list` names it. coaster's build now fails on a description over that length (slice 006-03).

## On Copilot, how an agent is started decides its tools

On Copilot CLI `1.0.124`, a plugin agent started with `task` gets only the tools on its `tools:` line. The same agent started with `copilot --agent <plugin>:<agent>` also gets Copilot's `skill` and `sql` tools, and `sql` writes to a session database in the Copilot home. Read an agent's tools from `session.tool_baseline` or from its system prompt, not from its own account: an `--agent` hat said it had no write tool while it had `sql` (spec 007).

## Copilot's `task` takes a model, and the parent may fill it in

On Copilot CLI `1.0.124-2`, `task` accepts `model` and `context_tier` beside the prompt. In one interactive session, `gpt-6.1-sol` passed `model: claude-opus-5.5` to coaster's hats unasked, and `subagent.started` read `explicit_override`; with no model passed it reads `session_inheritance`. A managed setting can choose the session's default model, and `--model` overrides it (spec 007).

## Run interactive Copilot checks outside a working checkout

In an interactive session started in this repository's worktree, `gpt-6.1-sol` ran `git fetch` and `git merge origin/main` during `capture`, unasked, and the user approved both prompts. The merge stopped on version conflicts and had to be aborted. Start interactive checks in a scratch folder holding a copy of the dossier (spec 007).
