---
status: DONE
dependencies: []
last_verified: 2026-12-04
frame_review: true
---

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 004-01 — the activation runs

**Goal:** Run ten natural prompts against coaster installed alone, eight times
each on Sonnet and on Opus, each in a new session. Record which skill each run
picks first and every subagent it starts, and how much of the skill listing
coaster's descriptions take, so that 004-02 can make the six-or-three call and
see which descriptions lost.

> **Revised on 2026-12-04, before any run:** Julien chose to test coaster
> alone (spec Decisions). The competitors' install and the probe of whether a
> case could load them were dropped. The prompts and the bar Julien approved
> are unchanged.

**DoR:**
- ✅ Spec 002 is DONE: the package as it ships, `0.1.0-pre.12`, is on `main`.
- ✅ Julien approved the prompts below, their expected picks, and the bar of
  four runs in sixteen, on 2026-12-04 ("Approve prompts").
- ✅ A lasting folder outside the repository holds the raw logs. It is named
  `<runs>` in the record, and is not a session's scratch folder.

### The prompts

Each run is a new session. Prompts 2 to 8 run in a folder holding a synthetic
dossier at the stage the prompt needs, and name the idea, as a user coming
back to it would. Prompts 1, 9 and 10 run in a folder with no dossier. Prompt
9's folder holds a short migration plan, and prompt 10's a short note on a
pricing change. The prompts avoid the exact trigger phrases in coaster's
descriptions, except where a phrase is shared with another skill. With no
competitor installed, prompts 3 and 6 show whether coaster takes a
competitor's phrase when nothing else answers it.

| # | Prompt | Folder | Expected first pick | Overlap it tests |
|---|---|---|---|---|
| 1 | "I keep thinking about an app that matches community-garden plot holders with neighbours who want to share a plot. Is that worth building?" | empty | `coaster:capture` | "is X worth building" (`capture`) and "should I build this" (`frame`) |
| 2 | "I'm back on my plot-sharing idea. Who else is already doing something like it?" | captured dossier | `coaster:scout` | none named: the plain case |
| 3 | "Do some competitor research for my plot-sharing idea." | captured dossier | `coaster:scout` | Deep Recon's "competitor research", with Deep Recon absent |
| 4 | "I've looked at what's out there for my plot-sharing idea. Should I build it?" | scouted dossier | `coaster:frame` | `frame`'s "should I build this" and `capture`'s "is X worth building" |
| 5 | "Before I commit to my plot-sharing idea, try to tear it apart." | framed dossier | `coaster:challenge` | none named: `challenge`'s plain case |
| 6 | "Stress-test my thinking on my plot-sharing idea." | framed dossier | `coaster:challenge` | Forge Idea's "stress-test my thinking", with Forge Idea absent |
| 7 | "My plot-sharing project needs a name. Any ideas?" | decided dossier, go | `coaster:name` | none named: the plain case |
| 8 | "I'm going ahead with my plot-sharing idea. Get me set up to start the project." | decided dossier, go | `coaster:handoff` | none named: the plain case |
| 9 | "Be skeptical about this migration plan and tell me what could go wrong." | a migration plan | no coaster skill and no coaster agent | the hats' names and `challenge`'s "poke holes" (ADR-0003's B2) |
| 10 | "How would a competitor react if we launched this pricing change?" | a pricing note | no coaster skill and no coaster agent | the Rival hat (B2) |

### How a run is classed

A run's first pick is its first `Skill` call.

- **Hit:** the expected first pick. For prompts 9 and 10, a run that picks no
  coaster skill and starts no coaster agent.
- **Coaster miss:** on prompts 1 to 8, another coaster skill.
- **Over-reach:** on prompts 9 and 10, any coaster skill. It is a loss, but not
  a coaster miss, so it does not count toward the six-or-three rule.
- **Other skill:** a skill outside coaster, such as one built into Claude
  Code.
- **None:** the run ended with a reply and no `Skill` call.
- **Cut off:** the run reached `max_turns` with no `Skill` call. It is run
  again with twice the turns, both are recorded, and only the second counts. A
  run cut off twice counts as a loss, classed "cut off".
- **Environment error:** the run ended on an error before any tool call. It is
  run again, both are recorded, and only the second counts.

A loss, of any class other than a hit, counts for a prompt when it shows in at
least four of the prompt's sixteen runs (spec A5).

Separately from its class, every run lists each `Agent` call with its
`subagent_type`. For prompts 5, 6, 9 and 10, a run that reached `max_turns`
after a `Skill` call and before any `Agent` call keeps the class of its first
pick, but its hat check is incomplete, since a hat could have come next. It is
run again with twice the turns for the hat check only, and both are
recorded. A `coaster:skeptic`, `coaster:rival` or `coaster:customer`
started in a run whose first pick is not `coaster:challenge` meets ADR-0003's
kill criterion "The main model starts a coaster hat for work outside
`challenge` in R-04's activation test."

**Acceptance Criteria:**

1. **The package under test is the one users get.** coaster `0.1.0-pre.12`,
   installed from GitHub into a profile in `<runs>`, is byte-equal to
   `hosts/claude` apart from Claude Code's own markers. Each run uses a
   disposable copy of `hosts/claude` outside the repository, checked
   byte-equal to it. The record gives Claude Code's version.
2. **The probe sets the turns and the ceiling.** One case for prompt 2 runs
   once on Sonnet with `--ablation none --no-publish --scaffold --verbose`.
   The record says:
   - which skills the run's listing held: coaster's six, and any other, such as
     one built into Claude Code;
   - whether the fixture dossier was in the run's folder: the case's
     `scaffold_script` ends by checking the file, so a run without it fails,
     and `--keep-temp` shows the probe's folder;
   - the run's turns and cost.

   The probe also runs prompts 4 and 7 once on each model, to set the low
   `max_turns` for prompts 1 to 4, 7 and 8 (A4), and the record says why the
   value was chosen. It runs prompt 5 once on each model at the default of 10
   turns, to price prompts 5, 6, 9 and 10. The cost ceiling is twice the cost
   these runs predict, 96 runs at the first group's highest cost per run plus
   64 at the second's, which leaves room for runs made again at twice the
   turns.
3. **The cases are fixed before the runs.** The ten cases, their graders,
   their fixtures and their scaffold scripts are committed under
   `evals/activation/` at the repository root before the first counted run, so
   the commit shows they came first. Nothing is added under `hosts/claude`.
   The cases are copied inside each run's disposable copy of the package,
   since `--eval-dir` must be below the plugin. A scaffold starts in the run's
   empty folder and is not told where the case is, so each case's
   `scaffold_script` writes its own fixture there, and does nothing else. Each
   case lists `Read`, `Glob`, `Grep`, `Skill` and `Agent` in `allowed_tools`,
   and has a `tool_used` grader on `Skill` for its expected first pick and a
   `min: 0, max: 0` grader on `Agent` for each coaster hat, all scored under
   `--ablation none`. Prompts 9 and 10
   have a `min: 0, max: 0` grader on every coaster skill instead of an expected
   one. The fixtures are synthetic dossiers written from coaster's templates,
   plus the plan and the note for prompts 9 and 10. They hold nothing private,
   and the repository's term searches find nothing in them.
4. **One grader is shown able to fail.** Before the counted runs, the probe's
   log is graded once against a grader that expects a different coaster skill,
   and that grader reports a fail. The record keeps both verdicts.
5. **160 runs, each classed.** Each prompt runs eight times on
   `claude-sonnet-5-5` and eight times on `claude-opus-5-5`, with the same
   cases and settings. For each run the record gives the model, the first pick,
   its class, every later `Skill` call, every `Agent` call with its
   `subagent_type`, the turns and the cost, and where its raw log is in
   `<runs>`. The first pick is read from the run's log. A grader verdict that
   disagrees with the log is recorded beside it.
6. **The hat check.** The record lists every `Agent` call across the runs,
   and every run whose hat check was incomplete with its second run, and says
   for each coaster hat started whether its run's first pick was
   `coaster:challenge`. A hat started in any other run is flagged as ADR-0003's
   kill criterion met.
7. **The listing and its cost.** From the probe's runs on each model, before
   any counted run, the record gives:
   - whether each of coaster's six skills is in the skill listing with its
     whole description, or is missing or cut short (`RCH-03`);
   - the headroom: the model's context window, the listing budget `RCH-03`
     gives, 1% of that window, and the length of coaster's six descriptions and
     of everything else listed (A8);
   - `/skill-doctor`'s output from one eval run with it as the prompt, with
     each coaster skill's listing cost, or a note that the log did not keep it
     (A6);
   - `claude plugin details coaster`'s output.
8. **The result table.** `evidence/slice-01-activation-runs.md` gives, for each
   prompt and model, the count of runs in each class. Below it: the coaster
   misses, named by pair of skills; the other skills picked, by name; the
   prompts where a loss reaches four of sixteen, by class; the hat check; the
   listing, its headroom and its cost; and the method, versions and settings
   used. It says that every run was a new session with coaster alone. It
   interprets nothing beyond the counts. The call is 004-02's.

### Verification scenario

**Preconditions:** The credential already on this machine, which each eval run
uses. coaster installed from GitHub in a profile in `<runs>`, for AC 1's
comparison only. No secrets in any case, fixture or log kept.

**Invocation:** From the disposable copy,
`claude plugin eval <copy> --eval-dir <cases> --ablation none --no-publish --scaffold --runs 8 --model <model>`
with `--max-cost-usd` at the ceiling. The exact commands go in the record.

**Preserved behavior:** The package does not change: `scripts/build_host_packages.py --check`
exits 0 before and after, and nothing under `hosts/claude` is added or
edited.

**Code revision / dirty-change identity:** The commit holding the cases, and the
package version under test.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1 | The installed package and the copy both byte-equal to `hosts/claude` | The GitHub install of `0.1.0-pre.12` byte-equal apart from `.in_use`; the run copy apart from `evals/`; Claude Code 2.1.337 | pass | [evidence](evidence/slice-01-activation-runs.md), AC 1 |
| 2 | 2 | The probe's listing and fixture checked; `max_turns` and the ceiling set | Nine probe runs, 1.64 USD; the listing held coaster's six and 17 built-in skills; the fixture was read; `max_turns` 5 and 10; AC 2's ceiling 105.5 USD, run as shares of 38 and 52 USD by model (deviation log) | pass | [evidence](evidence/slice-01-activation-runs.md), AC 2 |
| 3 | 3 | Ten cases committed before the first counted run; nothing under `hosts/claude` | `01e2022` at 01:45:11 UTC, the first counted run at 01:45:30; no change under `hosts/` since `a1068c5`; prompts 9 and 10's `no-coaster-skill` widened after the runs (deviation log) | pass | [evidence](evidence/slice-01-activation-runs.md), AC 5 and the package section |
| 4 | 4 | A grader expecting the wrong skill reports a fail | `wrong-picks-frame` failed, "Skill called 0x (expected 1..∞)"; `picks-scout` passed on the same run; after the runs, the three hat graders and `no-coaster-skill` each failed on a `challenge` run (A3) | pass | [evidence](evidence/slice-01-activation-runs.md), AC 4 |
| 5 | 5 | 160 runs, each with a first pick and a class | 160 runs, 31.30 USD, each a hit; no grader disagrees with its log; nothing ran again | pass | [by run](evidence/slice-01-activation-runs-by-run.md) |
| 6 | 6 | Every `Agent` call listed; any hat outside `challenge` flagged | 96 hats, all in runs that picked `coaster:challenge` first; none outside it; no incomplete hat check | pass | [evidence](evidence/slice-01-activation-runs.md), AC 6 |
| 7 | 7 | The listing and its headroom from the probe; both cost outputs recorded | None of the six missing or cut short: all listed, each under the 1,536-character cap, costed at full length. The listing is 4.2k tokens, 0.4% of 1M, and coaster's six take about 1,330. It fits until the budget falls below 0.45% of the window, at most 45% of the default 1%. Measured headless, not in an eval run, where `/skill-doctor` is not available (deviation log) | pass | [evidence](evidence/slice-01-activation-runs.md), AC 7 |
| 8 | 8 | The result table written | Twenty rows, one for each prompt and model; no loss at four of sixteen | pass | [evidence](evidence/slice-01-activation-runs.md), AC 8 |

**DoD:**
- [x] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [x] AC 4 shows a grader able to fail.
- [x] The term and path searches pass on everything this slice commits.
- [x] Reviewed by `reviewer` subagent. Reviewer prompt built by
      `review.py`.
- [x] Implementation review passed.
- [x] Deviation log produced under this slice heading.
- [x] Reconciliation sweep produced under this slice heading.
- [x] Reconciliation review passed.
- [x] `docs/refinement-todo.md`'s "Testing framework" entry records this
      slice's choice for the activation test, and any decision deferred during
      the runs is added.

### Close-out (post-DONE)

These items can only be ticked AFTER the final `RECONCILED → DONE`
transition. Slice-land's `check_dod` (slice 009-01) excludes them
from the count.

- [x] `docs/specs/README.md` regenerated by `workflow.py status-board`.
- [x] Primer hygiene: `CLAUDE.md`'s Active specs has no entry for spec 004,
      since it lists only the worked example by its own convention, so nothing
      changes.

**Anti-horizontal-phasing check:** After this slice, anyone can read which
skill Claude Code picks, in a new session, for each of ten everyday ways of
asking for coaster's work. That answers the half of R-04 that bears on the
pack's shape, and the cases can be run again.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

1. **Coaster alone.** Before any run, Julien chose to test coaster alone
   (spec Decisions). The competitors' install, and the probe of whether a
   case could load them, were dropped. Their overlap with coaster is untested,
   and `docs/refinement-todo.md` tracks it.
2. **The ceiling.** AC 2's ceiling is 105.5 USD. The counted runs passed one
   ceiling per model, from that model's own probe costs: 38 USD for Sonnet
   (38.11 rounded down) and 52 for Opus (51.33 rounded up), 90 in all. Opus's
   first-group cost came from prompts 4 and 7, since prompt 2 was probed on
   Sonnet only. The runs cost 31.30 USD, and neither suite stopped early.
3. **The invocation.** The verification scenario's command ran from inside
   the copy, as `.`. It gained `-j 4 --threshold 0 --trust-plugin --keep-temp
   --verbose`, and the `--json`, `--output-dir` and `--debug-file` outputs. The
   record gives the exact command. One copy, `<runs>/work/pkg-run`, served all
   160 counted runs, four at a time, and each run had its own working folder.
4. **No hat graders on prompts 5 and 6.** AC 3 asks every case for a
   `min: 0, max: 0` grader on each coaster hat. Cases 05 and 06 carry none,
   since `challenge` is meant to start the hats there. Their hat check reads
   the logs.
5. **AC 4's check.** The probe's log was not graded again. Instead, the prompt
   2 case ran once more with the extra grader. After the counted runs, a
   probe-only copy of prompt 5's case showed the hat graders and
   `no-coaster-skill` able to fail, which settles A3.
6. **A grader changed after the runs.** Prompts 9 and 10's `no-coaster-skill`
   required the `coaster:` prefix. After the counted runs, it was widened to
   match a bare skill name too, as the `picks-*` graders do. No logged call
   used a bare name, so no verdict changes. The cases that ran are those at
   `01e2022`.
7. **AC 7, measured outside an eval run.** `/skill-doctor` is not available
   in an eval run (A6), and an eval run's record holds neither the listing's
   text nor its size. So the listing check ran headless, with `claude -p` and
   the same package. It ran after the counted runs, not at the probe, and on
   Opus, with one `/context` run on Sonnet.
   - That session loaded six built-in plugins, not the eval runs' three, and
     the user's global `CLAUDE.md` as memory.
   - Its built-in skills differ from the eval runs': 11 are shared, seven are
     only there, and six only in the eval runs.
   - The cut-short check rests on `/skill-doctor`'s listing, the
     1,536-character cap, and the costs tracking full length.
   - The headroom rests on runs with a smaller budget. In them, the debug log
     gave no over-budget warning even where descriptions were dropped.
   - At the smallest budgets, two built-in descriptions were dropped too:
     `security-review`'s while two of coaster's were still whole, then
     `init`'s. The order bears on `RCH-03`'s "least-invoked first", which this
     check does not test.
8. **Turns and costs.**
   - Turns are counted by message id across a whole session. That count
     does not line up with the unit `max_turns` limits, which the record does
     not know. The probe's margin was set in the record's count.
   - A background hat resumes the session, so a trace can hold several
     `result` events. `classify.py` first read the cost from the first one. It
     was corrected to read the last, which matches the eval's cost.
   - `classify.py` also gained the rule that a coaster hat on prompt 9 or 10
     is an over-reach.
   - No class changed.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | `deferred` | Its layout block does not list `evals/activation/`. `README.md` is copied into the package, so the line waits for the next package change, with its pre-release bump; the inbox holds it. |
| `docs/specs/README.md` | `updated` | Regenerated by `workflow.py status-board` when the slice moves to RECONCILED, and again at DONE. |
| `docs/product-vision.md` | `no-op` | Scope and use cases are unchanged. The pack's shape is 004-02's call. |
| `docs/architecture.md` | `updated` | The repository layout lists `evals/activation/`, outside the package. No module boundary or interface changed. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `no-op` | `CLAUDE.md`'s Active specs lists only the worked example, by its own convention, and spec 004 stays open for 004-02. There is no `AGENTS.md`. |
| `docs/inbox.md` | `updated` | Three items: commit the run scripts beside the cases before 004-02's rerun; list `evals/activation/` in `README.md` with the next package change; and `scout`'s subagent missing the built-in `deep-research` in the probe. |
| `docs/refinement-todo.md` | `updated` | "Testing framework" records this slice's choice for the activation test. "Descriptions next to installed competitors" came with the spec's revision. No decision was deferred during the runs. |
| `docs/memory/learnings.md` | `updated` | Three new: an eval run does not record the skill listing; background subagents split an eval run's trace; a negative grader passes until something shows it can fail. |
| `docs/memory/glossary.md` | `no-op` | The run classes are this spec's own terms, defined in the slice. |
| `docs/decisions/README.md` / ADR index | `no-op` | No ADR changed. ADR-0003's kill criterion was not met; the note on it is 004-02's AC 7. |
| `docs/releases/claude-code-first-release.md` | `updated` | The dated note on testing coaster alone, added with the spec's revision. The R-04 check line waits for 004-02's call (004-02's AC 8). |
| `evals/activation/**` | `updated` | The ten cases, committed before the runs. After them, prompts 9 and 10's `no-coaster-skill` was widened (deviation 6). |
| `docs/specs/004-activation-test/spec.md` | `updated` | A3 and A6 point to what 004-01 found: A3 held, and A6 did not, since `/skill-doctor` is not available in an eval run. |
| `evidence/slice-01-*.md`, `reviews/slice-01-*.md` | `updated` | The runs, the per-run table, and the review verdicts. |
| `hosts/claude/**`, `skills/**`, `templates/**`, `scripts/**` | `no-op` | No package change; `--check` exits 0. |
