---
status: IN_PROGRESS
skill:
use_cases: [UC-1, UC-2, UC-3, UC-4, UC-5, UC-6, UC-9, UC-10, UC-11]
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on first use and link the term to docs/memory/glossary.md (or jig's lexicon). See docs/workflow.md "Self-defining vocabulary". -->

# Spec 004: The activation test

> Reserved on 2026-12-04 as a local provisional number with `workflow.py new
> --no-push`, as spec 002 was, so that pushing the reservation to the public
> `main` stays Julien's call. Serves the release check "R-04's activation test
> has a result, and the six or three call is made" in the
> [Claude Code first release](../../releases/claude-code-first-release.md).

## Overview

coaster ships six skills whose descriptions decide when Claude Code picks
them. R-04, in coaster's own dossier, is the risk that those descriptions lose
to other installed skills that answer the same phrases: BMAD's Deep Recon and
Forge Idea, and grilling. The evidence says overlap between descriptions, not
the number of skills, drives wrong picks (`S-06`), and that a new pack's
descriptions are dropped first when the listing overflows (`RCH-03`). The
three-skill variant of the pack is held until this test.

This spec runs natural prompts against coaster installed next to those
competitors, on Sonnet and on Opus, and records which skill each run picks
first and every subagent it starts. That also tests ADR-0003's B2: that the
main model never starts coaster's hat agents outside `challenge`. Then Julien
makes the six-or-three call by a rule set before the runs, and any description
that lost to a competitor is sharpened and run again.

### Current state (verified 2026-12-04)

- Claude Code 2.1.337 has `claude plugin eval` (its `--help`, and the
  plugin-evals page of Claude Code's docs). A case is a folder holding
  `prompt.md` or `case.yaml`, with graders of type `regex`, `tool_used`,
  `tool_order`, `file_exists`, `llm` or `baseline`. A `tool_used` grader
  matches a regex against the tool call's JSON input, so a `Skill` call can be
  matched by its skill name, and `min: 0, max: 0` checks a tool was not used.
- Each eval run loads only the plugin under test: no user settings, no other
  installed plugins, no `~/.claude/skills`, no CLAUDE.md. A case's `plugins:`
  key lists "plugin directories under test, relative to the case directory".
  The docs do not show it loading several plugins.
- `claude plugin eval --help` in 2.1.337: runs are bounded by each case's
  `max_turns` and `timeout_seconds`; `--runs` overrides a case's run count,
  which defaults to 3; `--max-cost-usd` stops the suite and reports partial
  results; `--model` sets the model for all cases; `--scaffold` runs each
  case's `scaffold_script`, which is off by default; `--keep-temp` keeps each
  run's scaffold folder. The docs give `max_turns` a default of 10, and list a
  `case.yaml` `context:` block with `scaffold_script`, `history_file` and
  `add_dirs`. Nothing here has tried `history_file`.
- `--eval-dir` must be a folder below the plugin; absolute paths and `..` are
  refused. A case file can itself be the target. An `evals/` folder inside
  `hosts/claude` would be copied to users with the plugin, and nothing in the
  docs excludes it.
- The result JSON gives each grader's verdict and the suite's cost, but no
  list of tool calls. `--verbose` writes per-message events to the debug log.
  A headless `claude -p --output-format stream-json --verbose` run carries
  every `tool_use` with its input.
- Under the default two-arm run, `tool_used` graders on `Skill` are shown as an
  indicator, not scored, unless `arm: both` is set; `--ablation none` runs one
  arm and scores everything. A run started from a Claude Code session keeps its
  report local; elsewhere the HTML report is published to claude.ai as a
  private artifact unless `--no-publish` is passed.
- `/skill-doctor` is a session command that shows each skill's context cost
  and use, and prints text under `-p`. `claude plugin details <name>` prints a
  plugin's projected always-on token cost and per-skill estimates.
- No eval case, prompt set or fixture exists in this repository.
- The competitors, as coaster's dossier recorded them on 2026-10-21:
  `bmad-toolbox` 6.13.0-next from the `bmad-code-org/bmad-plugins`
  marketplace, eight skills including Deep Recon and Forge Idea (`S-01`,
  `V-01`); grilling, in the `mattpocock-skills` plugin of Anthropic's official
  marketplace, 21 skills (`LND-12`, `S-08`). Deep Recon's description answers
  "research this", "market research" and "competitor research"; Forge Idea's
  answers "pressure-test this idea", "stress-test my thinking" and "harden
  this idea" (`V-02`).
- `scout`'s description defers its research to an installed skill that handles
  deep, market or competitor research, naming Deep Recon. `challenge`'s defers
  to an installed grilling or pressure-testing skill, and asks first before one
  that issues verdicts. Each hat agent's description says it is "Started only
  by coaster's challenge skill, never for other work."

## Decisions

- **Method: `claude plugin eval` if a probe shows it can load the competitors
  (Julien, 2026-12-04).** 004-01 first checks whether one eval case loads
  coaster and both competitors. If it does, the test runs under
  `claude plugin eval`, as the release plan says. If not, it runs headless in a
  disposable profile with all three installed from their marketplaces, as specs
  001 and 002 did, and the release plan's retirement path is amended to say so.
- **The six-skill pack only (Julien, 2026-12-04).** The test runs the pack as
  it ships. The three-skill variant is built only if the result calls for it.
- **The six-or-three rule, set before the runs (Julien, 2026-12-04).** The
  three-skill variant comes back if coaster's own skills take each other's
  prompts, such as `capture` firing for a framing prompt, because merging them
  removes those pairs. It also comes back if coaster's descriptions are
  dropped or cut short from the skill listing (`RCH-03`) and shortening them
  cannot keep all six in it, Julien's addition after the frame critique. A
  prompt lost to a competitor is met by sharpening the six descriptions
  (`S-06`), not by changing the number of skills.
- **A deferred pick is a loss (Julien, 2026-12-04).** `scout` defers its
  research to Deep Recon, and `challenge` to grilling-type skills. A run that
  picks one of those directly skips coaster's step, and with it the dossier
  update that scope 3 relies on. So it counts against the prompt. Its fix is a
  line in that skill's description saying to start there, since the skill
  hands off by itself. Julien sees the wording before it ships.
- **Sonnet and Opus (Julien, 2026-12-04).** Selection can differ by model, and
  users run both.
- **Each run is a new session.** The dossier is in the run's folder, as when a
  user comes back to an idea another day, and the prompt names the idea.
  Nothing earlier in the session points at coaster, so the descriptions alone
  decide. Within the loop, each stage ends by suggesting the next, which can
  only help. For a coaster miss that counts, 004-02 checks that flow too,
  before the call.
- **Sixteen runs a prompt.** Each prompt runs eight times on each model. A
  loss counts for a prompt when it shows in at least four of its sixteen runs
  (A5).
- **The first pick is the measure.** A run's result is its first `Skill` call,
  or none. Later calls, such as `scout` handing research to Deep Recon as its
  description allows, are listed but do not change the result. Every `Agent`
  call is listed with its `subagent_type`.
- **The cases stay out of the package.** They live outside `hosts/claude`, so
  users never download them, and the release plan's no-go on test harnesses
  allows this one. The competitors' files are never committed here.
- **Nothing is published.** Every eval run passes `--no-publish`.
- **Julien installs the competitors.** Adding a third-party marketplace and
  installing from it is Julien's step, as signing in is. The record gives each
  plugin's version and source.
- **Raw logs are kept in a lasting folder outside the repository**, never in a
  session's scratch folder, until the slice is DONE (slice 002-03's learning).
  The prompts are written for this test and hold nothing private.

## Non-goals

- Building or testing the three-skill variant, unless 004-02's call brings it
  back. It would then get its own spec.
- What happens after a hand-off: whether grilling or a research skill, once
  picked, still gets the dossier updated. That is scope 3, deferral to richer
  skills (R-03).
- Activation in claude.ai chat (R-02, and the refinement entry "Activation on
  natural phrasing in chat"). This test gives that entry Claude Code's result
  only.
- A hit-rate target for releases, or a standing activation suite in CI.
- Changing the competitors, or reporting their behaviour upstream.

## Assumptions

- **A1.** One eval case can load several plugin folders through `plugins:`,
  including coaster's and two competitors', and the run's `system/init` event
  shows all three. The docs' plural wording suggests it; nothing shows it.
  004-01's AC 2 probes it, and the method decision above covers a no.
- **A2.** The competitors' current versions still answer the phrases `V-02`
  recorded on 2026-10-21. 004-01 re-reads their installed descriptions before
  the prompts are fixed, and the record notes any change.
- **A3.** A `tool_used` grader can match an `Agent` call by its
  `subagent_type`, as it matches a `Skill` call by its skill name. The docs
  show the second, not the first. The stream-json log or the debug log is the
  fallback, and the record says which one listed the calls.
- **A4.** A low `max_turns` stops runs of prompts 1 to 4, 7 and 8 soon after
  their first pick, before a skill does much work. 004-01's probe sets the
  value and records why. Prompts 5, 6, 9 and 10, where a hat could start a
  turn or two after the first pick, for instance as the subagent of a
  competitor's skill, keep the default of 10. A run that reaches its limit
  before the measure is complete is run again with twice the turns, so a limit
  set too low costs runs, not results.
- **A5.** Sixteen runs tell a rare loss from a common one. Activation varies
  between runs: 62% with one skill installed and 58% with ten in round 1 of
  the first dossier (`FR:C-03`). By the binomial, a bar of four in sixteen is
  met about 7% of the time at a true loss rate of 10%, and about 75% of the
  time at 30%. Six runs could not separate those. The cost is 160 runs a
  suite, and the probe sets a ceiling.
- **A6.** `/skill-doctor` runs under `-p` in the disposable profile and prints
  each coaster skill's listing cost. If it does not, `claude plugin details`
  gives the projected cost.
- **A7.** A case's `history_file` gives a run one earlier exchange, as the docs
  say. 004-02 uses it to check a counted coaster miss within the loop's flow.
  If it does not work, the record says so and Julien makes the call without
  that check.
- **A8.** The listing check shows whether coaster's six descriptions fit
  beside these two packs, in a profile with no usage history. It does not
  reproduce a real user's listing: `RCH-03` drops descriptions past 1% of the
  context window, least-invoked first, so a user with more skills installed,
  or with use that favours other skills, has less room. So 004-01 also records
  the headroom, the listing budget against the length of all listed
  descriptions for each model, and 004-02 reads that as well as the yes or
  no. The check runs before the counted runs, while no skill has been used.
  004-01 also compares the probe's listing with the profile's, which shows
  only whether the eval sandbox lists skills as a clean profile does.

## Decomposition

**SPIDR axis: Path.** SPIDR is jig's split of work by Spike, Path, Interface,
Data or Rules. 004-01 takes the main path: it runs the test and records the
result, which alone may be enough for the call. 004-02 takes the branch that
result opens: Julien's call by the rule, and, where a competitor took a
coaster prompt, sharper descriptions shipped as a pre-release and run again.
A spike is not needed: the one unknown, whether an eval case loads the
competitors, is a probe inside 004-01 with a fallback already chosen.

The frame critique on 2026-12-04 found the first draft's six runs too few,
the session context unstated, and two rule questions open. Julien settled the
two questions, and the draft took the rest.

## Slices

- [004-01 — the activation runs](slice-01-activation-runs.md)
- [004-02 — the six-or-three call](slice-02-six-or-three.md)

## Deferred decisions this spec reaches

| Entry in `docs/refinement-todo.md` | What happens |
|---|---|
| Six skills or three | 004-02 resolves it by the rule above. |
| Activation on natural phrasing in chat | 004-02 adds Claude Code's result to it. The entry stays open until R-02's chat-path run. |
| Testing framework | This is the first spec with tests beyond ad-hoc runs. 004-01 records its choice for the activation test only, and the Markdown skills get no other tests (release plan no-go). |
