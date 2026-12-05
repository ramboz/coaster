# Slice 002-03: the shape of the real run

This file gives the shape of Julien's interactive run and nothing about the idea: no slug, title, quote or claim (AC 6). `./` is the run's own empty `git init` folder, `<root>` the installed plugin's folder, and `<slug>` the idea's folder name under `docs/prospects/`. The numbers come from the session's transcript in the profile. Short scripts kept outside the repository summarized it.

**The raw record is gone.** The profile, the run folder, the transcript and the scripts sat in this session's scratch folder, which was cleared on 2026-11-30 (deviation 3). This file was written on 2026-12-04 from the notes and script output this session's own log kept, which still had them. Nothing in it could be checked again against the run itself.

## Install (AC 1), 2026-11-12

- In a new empty folder used as `CLAUDE_CONFIG_DIR`, `claude plugin marketplace add ramboz/coaster` and `claude plugin install coaster@coaster` succeeded. Claude Code 2.1.322.
- The installed version is `0.1.0-pre.12`, as in `hosts/claude/.claude-plugin/plugin.json` at `2ed39a4`, then `origin/main`. Each of the six installed `SKILL.md` files is byte-identical to `hosts/claude` at `2ed39a4`. So is the rest of the installed folder, apart from Claude Code's own `.in_use` marker.
- Julien signed in by hand, in one interactive session started in a separate folder, and exited at the prompt.

## The floor before the first session (AC 3)

- `claude plugin list` after sign-in: `coaster@coaster` `0.1.0-pre.12`, enabled, and nothing else. The profile had no `skills/` folder.
- Known marketplaces: `coaster`, and `claude-plugins-official`, which Claude Code added at first start. Nothing was installed from it.
- Deny rules in the profile's settings: `Skill(deep-research)` and `Skill(anthropic-skills:deep-research)`, the names synced skills had in 002-01.
- The settings had no `permissions.defaultMode`, and the session was started with no permission flag, as the verification scenario says.

## The first session, 2026-11-12

One session, started with `claude` in `./`.

- **Permission mode: auto, throughout.** Every one of the transcript's 34 permission-mode entries says `auto`. The profile's `.claude.json` holds `hasSeenAutoDefaultNotice: true` and `hasResetAutoModeOptInForDefaultOffer: true`. With no `defaultMode` set, Claude Code 2.1.322 started the fresh profile in auto mode (deviation 1). No "don't ask again" rule was saved: `./` had no `.claude/settings.local.json`.
- **Model.** `claude-sonnet-5-5` for all 117 assistant events of the session, and for every hat.
- **Synced plugins joined at the session's start.** `jig@synced` 2.17.1, `data@synced` 1.1.0 and `cowork-plugin-management@synced` 0.2.2 loaded, though `claude plugin list` after sign-in had not shown them. jig's hooks ran: two at `SessionStart`, one of which added a "Greenfield jig project" hint to the context, one at `PostToolUse` after a `Write`, and four at `Stop`. They wrote four files in `./`: `.claude/context-growth-read-events.jsonl`, `.claude/skill-usage.jsonl`, `.jig/decision-scratch/<session>.log` and `.jig/semantic-index-events.jsonl`. The session made no call to a jig tool or skill.
- **Skills.** The session's skill listing held 36 skills. The only research or grilling skill among them was `anthropic-skills:deep-research`, blocked by the deny rule. After the session, the profile's `skills/synced/` folder held 13 skills: `built-in-browser`, `chrome-browser`, `computer-use`, `deep-research`, `docs`, `docx`, `google-workspace`, `import-memory`, `morning`, `pdf`, `pptx`, `skill-creator` and `xlsx`. The session made no `Skill` call at all. Julien started each coaster skill with its slash command.

### Order and tool calls

The main session's calls, by the slash command that started each step. The hats' own calls are in the hat check below.

| Step | Started by | Calls | Notes |
|---|---|---|---|
| Capture | `/coaster:capture` | `Write` 1, `Edit` 6 | The dossier. |
| Scout, first try | `/coaster:scout` | `AskUserQuestion` 1 | It offered the lanes. Julien rejected the question. |
| Scout, second try | `/coaster:scout` | `ToolSearch` 1, `WebSearch` 6 | No brief was written. All six searches came back with Claude Code's message for a declined tool call; whether at a prompt or by an interrupt is not recorded. Julien asked it to stop and to restart the scouting from scratch. |
| Scout, third try | `/coaster:scout` | `Write` 6, `WebSearch` 9, `WebFetch` 7, `Edit` 5, `Bash` 1 | The brief, then Julien's choice of the quick pass, run by the session: five lane files. Then the link check, and its result in the dossier. |
| Frame | `/coaster:frame` | `Edit` 5 | |
| Challenge and decision | `/coaster:challenge` | `Agent` 3, `Write` 1, `Edit` 13 | The three hats, `round-1.md`, the dossier's notes, then Julien's decision: go. |
| Name | `/coaster:name` | `Bash` 1, `WebSearch` 7, `Write` 1 | The name check, then `naming.md`. |

In all: `Edit` 29, `WebSearch` 22, `Write` 9, `WebFetch` 7, `Agent` 3, `Bash` 2, `AskUserQuestion` 1, `ToolSearch` 1. `handoff` did not run in this session.

- **The installed folder (AC 4).** Only two calls named `<root>`, and both were helpers run from the installed path: `python3 "<root>/skills/scout/scripts/link_check.py" ./docs/prospects/<slug>` and `python3 "<root>/skills/name/scripts/name_check.py" <candidates>`. No `Read`, `Glob` or `Grep` touched it.
- **The link check (AC 3).** It checked 24 links: 20 resolved, and 4 sites refused the automated request with a 403. An `Edit` to the dossier followed it.

## Preserved behaviour

- **`challenge` ran only on Julien's request:** he started it with `/coaster:challenge`, and no hat was started at any other point.
- **`capture`: not checked.** The log shows `capture` used only `Write` (1) and `Edit` (6), with no search or fetch, across three replies from Julien. How many questions it asked, and whether the dossier judged anything, were not recorded before the run folder was lost. So whether the run tripped on `capture`'s two follow-ups in `docs/inbox.md` is not known either.

## The hat check (AC 5)

002-02's comparison read headless stream-json logs and matched each `Agent` call to its subagent through the `task_started` event. The interactive transcript has neither `init` nor `task_started`. So the command was adapted: it read each subagent's `subagents/agent-<id>.meta.json`, beside the session's transcript, for its `agentType` and the `toolUseId` of the `Agent` call that started it. It took each hat's system prompt from the `prompt_snapshot` attachment in that subagent's transcript, and compared it with the installed agent file's body using 002-02's `parts_of_agent` and comparison unchanged.

| Hat | Type | `Agent` prompt | System prompt equals the agent file's body | Rules, own section, evidence, template | Model | Its calls |
|---|---|---|---|---|---|---|
| Skeptic | `coaster:skeptic` | `Hat: skeptic. Dossier: ./docs/prospects/<slug>/dossier.md. Earlier rounds: none. Today's date: 2026-11-12.` | yes | exact, exact, exact, exact | sonnet-5-5 | `Read` 7, `Glob` 1, `WebSearch` 2 |
| Rival | `coaster:rival` | `Hat: rival. Dossier: ./docs/prospects/<slug>/dossier.md. Earlier rounds: none. Today's date: 2026-11-12.` | yes | exact, exact, exact, exact | sonnet-5-5 | `Read` 7, `Glob` 1, `WebSearch` 1 |
| Customer | `coaster:customer` | `Hat: customer. Dossier: ./docs/prospects/<slug>/dossier.md. Earlier rounds: none. Today's date: 2026-11-12.` | yes | exact, exact, exact, exact | sonnet-5-5 | `Read` 7, `Glob` 1, `WebSearch` 1 |

- The three `Agent` calls share one `message.id`, so they were started in one message.
- Each prompt holds only the hat's name, the dossier path, "Earlier rounds: none" and the date, and states no rule, limit, lens instruction or reply shape.
- Each hat also made one `SubagentHandback` call, Claude Code's own call that returns its reply. None made a Bash, `Write`, `Edit` or `NotebookEdit` call, and none named `<root>`.

## The dossier's shape (AC 6)

- The dossier's status is `decided`, and its decision `go`.
- The dossier, `challenge/round-1.md` and `naming.md` each have their template's `##` headings, in the template's order.
- The dossier's evidence tags: 7 `grounded`, 7 `unverified`. It holds 6 "Round 1 proposes" notes.
- The five lane files' tags: 10 `grounded`, 18 `unverified`.

## Before the resume (AC 3), 2026-11-12

Julien chose to finish the loop in the default permission mode.

- `claude plugin disable` for `jig@synced`, `data@synced` and `cowork-plugin-management@synced` each reported success.
- The profile's settings gained `permissions.defaultMode: "default"`. The deny rules were unchanged.
- `claude plugin list`: `coaster@coaster` `0.1.0-pre.12` enabled. The three synced plugins were listed as disabled.
- `skills/synced/` held the same 13 skills as after the first session. Its only research or grilling skill was `deep-research`, still denied.
- The jig hooks' files from the first session were left in `./`.
- The resume command was `claude --resume <session> --permission-mode default`, in `./`, with `CLAUDE_CONFIG_DIR` set to the profile. Julien would then run `/coaster:handoff`.

## The resume

No log of the resume was read: the scratch folder was cleared first. On 2026-12-04 Julien ruled: "let's consider that it worked". So this record holds no check of `handoff.md`, of its headings, or of the prompts the resume showed. AC 2 and AC 4 in the slice carry the rulings.
