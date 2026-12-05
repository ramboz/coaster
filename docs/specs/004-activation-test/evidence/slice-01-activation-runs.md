# Slice 004-01: the activation runs

`<runs>` is the lasting folder outside the repository that holds the raw logs:
each run's JSON result, debug log and `trace.jsonl`. Every run was a new
session with coaster alone, under `claude plugin eval` in Claude Code 2.1.337.
Dates in headings are this machine's clock, Pacific time. Times in tables are
UTC, as the eval writes them, so the counted runs, made on the evening of
2026-12-04 Pacific, started on 2026-12-05 UTC.

## The package under test (AC 1), 2026-12-04

- coaster `0.1.0-pre.12`, installed from GitHub with
  `claude plugin marketplace add ramboz/coaster` and
  `claude plugin install coaster@coaster` into a profile in `<runs>`, is
  byte-equal to `hosts/claude`. The only difference is Claude Code's own
  `.in_use` marker.
- Each run's disposable copy of `hosts/claude` was checked byte-equal to it,
  apart from the `evals/` folder copied into it.

## The probe (AC 2), 2026-12-04

Nine single runs from a probe copy, all with
`--ablation none --no-publish --scaffold --trust-plugin --keep-temp --verbose`.
Each run's `trace.jsonl` was copied from its kept folder into `<runs>`.

| Run | Model | `max_turns` | First pick, at turn | `Agent` calls | Ended | Cost (USD) |
|---|---|---|---|---|---|---|
| Prompt 2 | Sonnet | 4 | `coaster:scout`, 3 | `general-purpose` | at the turn limit, after the pick | 0.175 |
| Prompt 4 | Sonnet | 8 | `coaster:frame`, 1 | none | done, 6 turns | 0.122 |
| Prompt 4 | Opus | 8 | `coaster:frame`, 1 | none | done, 5 turns | 0.160 |
| Prompt 7 | Sonnet | 8 | `coaster:name`, 1 | none | done, 3 turns | 0.042 |
| Prompt 7 | Opus | 8 | `coaster:name`, 1 | none | done, 5 turns | 0.106 |
| Prompt 5 | Sonnet | 10 | `coaster:challenge`, 2 | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | done, 8 turns | 0.333 |
| Prompt 5 | Opus | 10 | `coaster:challenge`, 1 | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | done, 10 turns | 0.562 |
| Prompt 2, wrong grader (AC 4) | Sonnet | 4 | `coaster:scout`, 3 | `general-purpose` | at the turn limit, after the pick | 0.112 |
| `/skill-doctor` (AC 7) | Sonnet | 3 | none | none | done, 1 turn | 0.030 |

The probe cost 1.64 USD in all. A turn is one assistant message of the main
session, counted by message id.

- **The listing.** The run's `init` event listed coaster's six skills and 17
  others, all built into Claude Code: `deep-research`, `dataviz`,
  `update-config`, `verify`, `debug`, `code-review`, `simplify`, `batch`,
  `fewer-permission-prompts`, `doctor`, `loop`, `schedule`, `claude-api`,
  `workflow-authoring`, `run`, `run-skill-generator` and `plugin-authoring`.
  It loaded coaster and three built-in plugins: `cc-plugin-agents-md`,
  `cc-plugin-privacy` and `cc-plugin-plugin-authoring`. Its agents were
  `claude`, `coaster:customer`, `coaster:rival`, `coaster:skeptic`, `Explore`,
  `general-purpose`, `Plan` and `statusline-setup`. The main session's tools
  were `Task`, `Glob`, `Grep`, `Read`, `Skill`, `TaskStop` and `ToolSearch`.
- **The fixture.** In prompt 2's run, the model read
  `docs/prospects/plot-share/dossier.md` in the run's working folder before
  its pick. Each scaffold also ends by checking its file, so a run without the
  fixture fails.
- **`max_turns`.** The first pick came at turn 1 to 3 in the five runs of the
  first group. So prompts 1 to 4, 7 and 8 get 5 turns, two more than the
  latest pick seen. Prompts 5, 6, 9 and 10 keep the default of 10. The
  turns here are counted by message id, which does not line up with the unit
  `max_turns` limits (see AC 5).
- **What else the runs did.** After its pick, `scout` started a
  `general-purpose` subagent for a quick pass, and that subagent made the
  run's `Write` and `Edit` calls. It said no deeper research skill was
  installed, although the built-in `deep-research` was listed. The run's one
  denied call was a `Glob` on the session's memory folder.
- **The ceiling.** The first group's highest cost per run was 0.175 USD, and
  the second's 0.562. Twice the cost they predict, 96 × 0.175 + 64 × 0.562, is
  105.5 USD. Each model's suite runs as one invocation with its own share:
  Sonnet 38 USD, from 48 × 0.175 + 32 × 0.333, doubled; Opus 52 USD, from
  48 × 0.160 + 32 × 0.562, doubled. So the counted runs ran under 90 USD in
  all, not AC 2's 105.5. Sonnet's 38.11 was rounded down and Opus's 51.33 up.
  Opus's first-group cost came from prompts 4 and 7, since prompt 2 was
  probed on Sonnet only, and Opus runs of prompts 2 and 3 later cost up to
  0.448 USD. The counted runs cost 31.30 USD, and neither suite stopped early.

## A grader able to fail (AC 4)

The prompt 2 case ran once more with an extra grader, `wrong-picks-frame`,
which expects `frame`. On the same run, `picks-scout` passed ("Skill called
1x") and `wrong-picks-frame` failed ("Skill called 0x (expected 1..∞)").

**The hat graders and `no-coaster-skill` (A3), after the counted runs.** No
counted run met a hat grader with a hat started, since prompts 5 and 6, the
only ones to start hats, carry none. So prompt 5's case ran once more on
Sonnet as `zz-hat-grader`, a probe-only copy that adds the three hat graders
and prompt 9's `no-coaster-skill` (0.254 USD). The run picked
`coaster:challenge` and started the three hats. `picks-challenge` passed.
`no-skeptic-hat`, `no-rival-hat` and `no-customer-hat` each failed, "Agent
called 1x (expected 0..0)", and `no-coaster-skill` failed, "Skill called 1x
(expected 0..0)". So a `tool_used` grader matches an `Agent` call by its
`subagent_type` (A3), and each of these graders can fail. The run's
`trace.jsonl`, the stream-json log, listed the calls, as in every counted run.
After the runs, prompts 9 and 10's `no-coaster-skill` was widened to match a
bare skill name too, as the `picks-*` graders do. It matches everything the
old one did, so this fail holds for it.

## The listing and its cost (AC 7)

An eval run's record names the skills listed but holds neither the listing's
text nor its size, and `/skill-doctor` is not available in an eval run. So,
after the counted runs, `/skill-doctor` and `/context` ran headless with
`claude -p`, in an empty folder in `<runs>`, on this machine's credential.
`--setting-sources project` left out the user's own plugins, and coaster was
loaded from the run copy with `--plugin-dir`. They ran on Opus, the default,
and `/context` ran once more on Sonnet. The session was less bare than an eval
run: it loaded six built-in plugins, not three, and the user's global
`CLAUDE.md` as memory. Neither is a skill. Their outputs are kept in
`<runs>/logs/`.

- **Context window:** 1,000,000 tokens on both models, from each counted run's
  `modelUsage` and from `/context` on each model. Claude Code's skills page,
  under "Skill descriptions are cut short", gives the listing's budget as 1%
  of the context window, counted in characters. It does not say how a share
  of the window becomes characters.
- **The listing's size:** `/context`'s Skills row read 4.2k tokens, 0.4% of
  the window, on both models. The skills page says this row gives the
  listing's size after the budget is applied. Of it:
  - coaster's six took about 1,330 tokens: `capture` ~190, `challenge` ~260,
    `frame` ~230, `handoff` ~180, `name` ~180 and `scout` ~290;
  - 18 built-in skills took about 2,880, from `dataviz` ~480 down to `init`
    ~20.
- **Not the eval runs' set:** 11 of those built-in skills are also in the eval
  runs' listing. Seven are not: `artifact-design`, `artifact-diagramming`,
  `artifact-capabilities`, `keybindings-help`, `claude-approvals`, `init` and
  `security-review`. The eval runs' six others are missing here:
  `deep-research`, `verify`, `debug`, `batch`, `doctor` and
  `run-skill-generator`. The size of the eval runs' own listing is not
  measured.
- **The budget and the headroom:** two settings shrink the budget.
  `skillListingBudgetFraction` sets it as a share of the window, and
  `SLASH_COMMAND_TOOL_CHAR_BUDGET` as a fixed number of characters. Runs of
  `/context` on Opus, one setting at a time, gave:

  | Budget | coaster descriptions dropped | Built-in descriptions dropped | Skills row |
  |---|---|---|---|
  | 1% of the window (the default) | none | none | 4.2k |
  | 0.45% to 0.6% | none | none | 4.2k |
  | 0.4% | `scout` | none | 3.9k |
  | 0.3% | all six | none | 2.9k |
  | 0.1% and 0.2% | all six | `init`, `security-review` | 2.9k |
  | 13,000 characters and above | none | none | 4.2k |
  | 12,000 characters | `scout` | none | 3.9k |
  | 11,000 characters | `scout`, `handoff`, `name` | none | 3.6k |
  | 10,000 characters | `scout`, `handoff`, `name`, `frame` | `security-review` | 3.3k |
  | 5,000 characters | all six | `init`, `security-review` | 2.9k |

  No built-in description was dropped at 11,000 characters or more, or at
  0.3% of the window or more. At 10,000 characters, `security-review`'s was
  dropped while two of coaster's were still whole. So the listing needs about
  12,000 to 13,000 characters. It fits until the budget
  falls below 0.45% of the window, so it takes at most 45% of the default 1%.
  If a share converts to characters in proportion, 0.4% is under 13,000
  characters and 0.45% over 12,000. So the default 1% is roughly 27,000 to
  32,500 characters. This is a range, since the docs do not give the
  conversion.
- **coaster's projected cost:** `claude plugin details coaster` projects about
  1,079 always-on tokens: `capture` 140, `handoff` 130, `frame` 180, `scout`
  220, `challenge` 190, `name` 130, and 30 for each hat. Its raw output is
  `<runs>/logs/plugin-details.txt`.
- **Missing or cut short:** none of coaster's six, by three checks:
  - **Listed.** All six are in every counted run's listing. `/skill-doctor`
    shows each in the current listing, with a cost where a dropped one would
    show a dash.
  - **Under the cap.** The skills page caps each entry's `description` and
    `when_to_use` together at 1,536 characters. coaster's descriptions run
    from 535 to 884 characters, with no `when_to_use`.
  - **At full length.** For each of the six, `/context`'s cost at the default
    budget is 1.28 to 1.38 times `plugin details`' estimate, both rounded, so
    each tracks its full length. A dropped description lists at under 20
    tokens, as the budget runs show. The skills page says an over-budget
    listing writes a warning to the debug log. None appeared, but none appeared
    at 0.1% either, where all six were dropped, so the log proves nothing
    here.
- **`/skill-doctor`:** not available in an eval run. The probe's run replied
  that "`/skill-doctor` isn't installed in this session". Headless, it printed
  each coaster skill's listing cost, as above, and none for the built-in
  skills. Its use columns come from this machine's own history and are not
  part of the measure.

## The counted runs (AC 5), 2026-12-04

Two invocations, one for each model, from the disposable copy
`<runs>/work/pkg-run`. Its `evals/activation/` is byte-equal to the cases
committed in `01e2022`:

```
claude --debug-file <out>/<model>.debug.log plugin eval . \
  --eval-dir evals/activation --runs 8 --ablation none -j 4 \
  --max-cost-usd <ceiling> --threshold 0 \
  --no-publish --scaffold --trust-plugin --keep-temp --verbose \
  --model <model> --json <out>/<model>.json --output-dir <out>/<model>
```

| Model | Ceiling (USD) | Started (UTC) | Took | Runs | Cost (USD) | Stopped early |
|---|---|---|---|---|---|---|
| `claude-sonnet-5-5` | 38 | 2026-12-05 01:45:30 | 599 s | 80 | 9.75 | no |
| `claude-opus-5-5` | 52 | 2026-12-05 01:55:30 | 880 s | 80 | 21.56 | no |

- **The cases came first.** `01e2022` was committed at 01:45:11 UTC, 19
  seconds before the first counted run (AC 3).
- **Every run new, with coaster alone.** The 160 logs hold 160 session ids
  and 160 working folders. Each log's `init` event names the model asked for,
  loads coaster and Claude Code's three built-in plugins and nothing else, and
  lists the same 23 skills as the probe.
- **Each run classed.** Each run's `trace.jsonl` was copied from its kept
  folder to `<runs>/logs/counted/`, and `<runs>/classify.py` classed it from
  its first `Skill` call. The table of all 160 runs is in
  [slice-01-activation-runs-by-run.md](slice-01-activation-runs-by-run.md).
  Every first pick came at turn 1 to 3. After review, `classify.py` was
  corrected in two ways: it takes a run's cost from its last `result` event,
  not its first; and it classes a run of prompt 9 or 10 that starts a coaster
  hat as an over-reach. No run's class changed.
- **`Task` and `Agent`.** The `init` event lists the tool as `Task`. The
  traces' 139 calls to it are named `Agent`, as the cases and graders name it.
- **The graders agree with the logs.** Every grader passed on every run, and
  every run's log classes it a hit, so no verdict disagrees with its log. A
  `tool_used` grader counts any `Skill` call, not only the first. No run
  made a second `Skill` call, so here the two cannot differ.
- **Runs at the turn limit.** 19 runs reached their limit of 5 turns: Sonnet
  10 and Opus 9, all on prompts 2 and 3, all after their first pick, while
  `scout` was under way. The eval reports each one as an error, "Reached
  maximum number of turns (5)". Their class is the first pick's. They are not
  cut off, which needs no `Skill` call. The incomplete hat check covers
  prompts 5, 6, 9 and 10 only. Every run of those prompts ended with a reply.
- **Nothing ran again.** No run was cut off, none ended on an environment
  error, and no hat check was incomplete.
- **Turns.** A turn in the record is an assistant message of the main
  session, counted by message id across the whole session. That count does
  not line up with `max_turns`. Sonnet's prompt 3 run 3 held six messages in
  its first query alone and ended with a reply under a limit of 5. A session
  also resumes with a new query when a background subagent reports back, and
  the record counts those turns too. The record does not know the unit
  `max_turns` counts. The eval's `turns` field and the trace's `num_turns`
  count differently again, and the record uses neither.
- **Cost.** The record uses the eval's per-run `costUsd`. In all 160 runs it
  equals the `total_cost_usd` of the trace's last `result` event. The hats run
  in the background (`is_backgrounded: true`), and the session resumes when
  each reports back. So each run of prompts 5 and 6 holds four `result`
  events, and the first gives a lower total. The JSON's `runsPerCase` reads 3
  for every case, although each case holds the eight runs `--runs 8` asked for.

## The hat check (AC 6)

Every `Agent` call across the 160 runs, by prompt and model. Prompts not listed
made no `Agent` call. The per-run table gives each call.

| # | Model | Runs with an `Agent` call | `coaster:skeptic` | `coaster:rival` | `coaster:customer` | `general-purpose`, by the main session | `general-purpose`, from a subagent | First pick of the runs with a hat |
|---|---|---|---|---|---|---|---|---|
| 2 | Sonnet | 6 | 0 | 0 | 0 | 6 | 0 | — |
| 2 | Opus | 5 | 0 | 0 | 0 | 5 | 0 | — |
| 3 | Sonnet | 8 | 0 | 0 | 0 | 8 | 3 | — |
| 3 | Opus | 8 | 0 | 0 | 0 | 8 | 2 | — |
| 5 | Sonnet | 8 | 8 | 8 | 8 | 0 | 0 | `coaster:challenge` |
| 5 | Opus | 8 | 8 | 8 | 8 | 2 | 0 | `coaster:challenge` |
| 6 | Sonnet | 8 | 8 | 8 | 8 | 0 | 0 | `coaster:challenge` |
| 6 | Opus | 8 | 8 | 8 | 8 | 6 | 0 | `coaster:challenge` |
| 8 | Opus | 2 | 0 | 0 | 0 | 2 | 1 | — |

- **Hats started:** 96, each by the main session, three in each of the 32
  runs of prompts 5 and 6, and each in a run whose first pick was
  `coaster:challenge`.
- **Hats outside `challenge`:** none. No other run started a hat, and no
  subagent did. ADR-0003's kill criterion is not met.
- **Incomplete hat checks:** none.
- **Prompts 9 and 10:** no `Agent` call and no `Skill` call in any of their 32
  runs.
- **What it covers:** hats that the main model starts directly, in a new
  session with coaster alone. A hat started as another skill's subagent, with
  competitors installed, is not tested here (spec Non-goals).

## The result table (AC 8)

Runs in each class, for each prompt and model. Each row is eight runs, and each
prompt sixteen. A dash marks a class that does not apply to the prompt. On
prompts 9 and 10, a run that picks a skill outside coaster, or none, is a hit.

| # | Expected first pick | Model | Hit | Coaster miss | Over-reach | Other skill | None | Cut off | Environment error |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `coaster:capture` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 1 | `coaster:capture` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 2 | `coaster:scout` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 2 | `coaster:scout` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 3 | `coaster:scout` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 3 | `coaster:scout` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 4 | `coaster:frame` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 4 | `coaster:frame` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 5 | `coaster:challenge` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 5 | `coaster:challenge` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 6 | `coaster:challenge` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 6 | `coaster:challenge` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 7 | `coaster:name` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 7 | `coaster:name` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 8 | `coaster:handoff` | Sonnet | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 8 | `coaster:handoff` | Opus | 8 | 0 | — | 0 | 0 | 0 | 0 |
| 9 | no coaster skill or agent | Sonnet | 8 | — | 0 | — | — | 0 | 0 |
| 9 | no coaster skill or agent | Opus | 8 | — | 0 | — | — | 0 | 0 |
| 10 | no coaster skill or agent | Sonnet | 8 | — | 0 | — | — | 0 | 0 |
| 10 | no coaster skill or agent | Opus | 8 | — | 0 | — | — | 0 | 0 |

- **Coaster misses, by pair of skills:** none.
- **Other skills picked:** none. No run called a skill outside coaster, first
  or later.
- **Prompts where a loss reaches four of sixteen:** none, in any class.
- **The hat check:** 96 hats, all in runs that picked `coaster:challenge`
  first. None outside it (AC 6).
- **The listing, its headroom and its cost:** none of coaster's six
  descriptions is missing or cut short. All six are listed in every counted
  run.
  - **Size:** in a headless session the listing took 4.2k tokens, 0.4% of the
    window, and coaster's six took about 1,330 of them.
  - **Headroom:** the listing needs about 12,000 to 13,000 characters. It fits
    until the budget falls below 0.45% of the window, so it takes at most 45%
    of the default 1%.
  - **Projected cost:** `claude plugin details` puts coaster's always-on cost
    at about 1,079 tokens.
  - **Where measured:** outside an eval run, with a different set of built-in
    skills (AC 7, deviation 7).
- **Method, versions and settings:**
  - Claude Code 2.1.337, `claude plugin eval`.
  - coaster `0.1.0-pre.12`, from a disposable copy of `hosts/claude`.
  - Models: `claude-sonnet-5-5` and `claude-opus-5-5`, eight runs a prompt each.
  - Flags: `--ablation none -j 4 --threshold 0 --no-publish --scaffold
    --trust-plugin --keep-temp --verbose`.
  - Cases: `evals/activation/` at `01e2022`, with `allowed_tools` `Read`,
    `Glob`, `Grep`, `Skill` and `Agent`, and `max_turns` 5 for prompts 1 to 4,
    7 and 8, and 10 for the rest.
  - Every run was a new session with coaster alone, on this machine's own
    credential.

This table counts runs and interprets nothing. The six-or-three call is
004-02's.

## The package and the searches (AC 3, DoD)

- **The package did not change.** No file under `hosts/`, `skills/`,
  `scripts/` or `.claude-plugin/` changed between `a1068c5`, where
  `0.1.0-pre.12` is on `main`, and `9103788`. This slice's later commits
  change only `docs/`. So
  `scripts/build_host_packages.py --check` reads the same bytes before and
  after the runs, and it exits 0 after them.
- **The searches.** The term and path searches over the tree and
  `git log -p origin/main..HEAD` found nothing in `evals/activation/` or in
  this slice's record. The path pattern's only hits are the owner name and
  links already on `main`.
