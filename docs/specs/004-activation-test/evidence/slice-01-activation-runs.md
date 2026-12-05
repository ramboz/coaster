# Slice 004-01: the activation runs

`<runs>` is the lasting folder outside the repository that holds the raw logs:
each run's JSON result, debug log and `trace.jsonl`. Every run was a new
session with coaster alone, under `claude plugin eval` in Claude Code 2.1.337.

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
  latest pick seen. Prompts 5, 6, 9 and 10 keep the default of 10.
- **What else the runs did.** After its pick, `scout` started a
  `general-purpose` subagent for a quick pass, and that subagent made the
  run's `Write` and `Edit` calls. It said no deeper research skill was
  installed, although the built-in `deep-research` was listed. The run's one
  denied call was a `Glob` on the session's memory folder.
- **The ceiling.** The first group's highest cost per run was 0.175 USD, and
  the second's 0.562. Twice the cost they predict, 96 × 0.175 + 64 × 0.562, is
  105.5 USD. Each model's suite runs as one invocation with its own share:
  Sonnet 38 USD, from 48 × 0.175 + 32 × 0.333, doubled; Opus 52 USD, from
  48 × 0.160 + 32 × 0.562, doubled.

## A grader able to fail (AC 4)

The prompt 2 case ran once more with an extra grader, `wrong-picks-frame`,
which expects `frame`. On the same run, `picks-scout` passed ("Skill called
1x") and `wrong-picks-frame` failed ("Skill called 0x (expected 1..∞)").

## The listing and its cost (AC 7)

- **Context window:** 1,000,000 tokens on both models, from each run's
  `modelUsage`. `RCH-03`'s budget, 1% of it, is about 10,000 tokens.
- **coaster's share:** `claude plugin details coaster` projects about 1,079
  always-on tokens: `capture` 140, `handoff` 130, `frame` 180, `scout` 220,
  `challenge` 190, `name` 130, and 30 for each hat. That is about a tenth of
  the budget.
- **Everything else listed:** an eval run's record holds the names of the 17
  other skills, not their descriptions, so their length is not measured here.
- **Missing or cut short:** all six coaster skills are in the listing. Whether
  a description was cut short cannot be read from the record, which does not
  hold the listing text.
- **`/skill-doctor`:** not available in an eval run. The run replied that
  "`/skill-doctor` isn't installed in this session". By A6, `claude plugin
  details` gives the cost instead.
