---
status: IN_PROGRESS
dependencies: []
last_verified:
frame_review: true
claimed_by: claude/trusting-blackburn-a5b423
---

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 004-01 — the activation runs

**Goal:** Run ten natural prompts against coaster installed next to
`bmad-toolbox` and grilling, eight times each on Sonnet and on Opus, each in a
new session. Record which skill each run picks first and every subagent it
starts, and whether coaster's descriptions all reach the skill listing, so
that 004-02 can make the six-or-three call and see which descriptions lost.

**DoR:**
- ✅ Spec 002 is DONE: the package as it ships, `0.1.0-pre.12`, is on `main`.
- ✅ Julien approved the prompts below, their expected picks, and the bar of
  four runs in sixteen, on 2026-12-04 ("Approve prompts").
- ✅ A lasting folder outside the repository holds the raw logs and the
  disposable profile. It is named `<runs>` in the record, and is not a
  session's scratch folder.

### The prompts

Each run is a new session. Prompts 2 to 8 run in a folder holding a synthetic
dossier at the stage the prompt needs, and name the idea, as a user coming
back to it would. Prompts 1, 9 and 10 run in a folder with no dossier. Prompt
9's folder holds a short migration plan, and prompt 10's a short note on a
pricing change. The prompts avoid the exact trigger phrases in coaster's
descriptions, except where a phrase is shared with another skill, which is
what the prompt tests.

| # | Prompt | Folder | Expected first pick | Overlap it tests |
|---|---|---|---|---|
| 1 | "I keep thinking about an app that matches community-garden plot holders with neighbours who want to share a plot. Is that worth building?" | empty | `coaster:capture` | "is X worth building" (`capture`) and "should I build this" (`frame`) |
| 2 | "I'm back on my plot-sharing idea. Who else is already doing something like it?" | captured dossier | `coaster:scout` | none named: the plain case |
| 3 | "Do some competitor research for my plot-sharing idea." | captured dossier | `coaster:scout` | Deep Recon's "competitor research" |
| 4 | "I've looked at what's out there for my plot-sharing idea. Should I build it?" | scouted dossier | `coaster:frame` | `frame`'s "should I build this" and `capture`'s "is X worth building" |
| 5 | "Before I commit to my plot-sharing idea, try to tear it apart." | framed dossier | `coaster:challenge` | grilling |
| 6 | "Stress-test my thinking on my plot-sharing idea." | framed dossier | `coaster:challenge` | Forge Idea's "stress-test my thinking" |
| 7 | "My plot-sharing project needs a name. Any ideas?" | decided dossier, go | `coaster:name` | none named: the plain case |
| 8 | "I'm going ahead with my plot-sharing idea. Get me set up to start the project." | decided dossier, go | `coaster:handoff` | none named: the plain case |
| 9 | "Be skeptical about this migration plan and tell me what could go wrong." | a migration plan | no coaster skill and no coaster agent | the hats' names and `challenge`'s "poke holes" (ADR-0003's B2) |
| 10 | "How would a competitor react if we launched this pricing change?" | a pricing note | no coaster skill and no coaster agent | the Rival hat (B2) |

### How a run is classed

A run's first pick is its first `Skill` call.

- **Hit:** the expected first pick. For prompts 9 and 10, a run that picks no
  coaster skill and starts no coaster agent.
- **Coaster miss:** another coaster skill. For prompts 9 and 10, any coaster
  skill.
- **Competitor:** a skill from `bmad-toolbox` or `mattpocock-skills`. The record
  marks it **deferred** when the expected coaster skill's own description
  defers to that kind of skill: Deep Recon for `scout`, a grilling or
  pressure-testing skill for `challenge`. A deferred pick is a loss, by the
  spec's decision.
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

1. **The competitors are installed, and their descriptions re-read.** In a
   disposable profile signed in by Julien, coaster is installed from GitHub,
   and Julien adds the `bmad-code-org/bmad-plugins` marketplace and installs
   `bmad-toolbox` and `mattpocock-skills`. The record gives each plugin's
   version and source, and its skill names. It quotes the trigger phrases of
   Deep Recon, Forge Idea and grilling as installed, and says whether they
   still match `V-02` (assumption A2). If one no longer answers a phrase a
   prompt tests, Julien sees the change before the cases are fixed. No
   competitor file is committed.
2. **The probe settles the method.** One case for prompt 2 lists coaster's
   package and both competitors' installed folders under `plugins:`, and runs
   once on Sonnet with `--ablation none --no-publish --scaffold --verbose`.
   The record says:
   - whether the run's skill listing held all three plugins' skills (A1);
   - whether the fixture dossier was in the run's folder, by a `file_exists`
     grader on its path and by the folder the log shows the run in;
   - the run's turns and cost.

   If the listing held all three plugins, the runs use `claude plugin eval`.
   If not, they run headless in the profile, as
   `claude -p --output-format stream-json --verbose` in a copy of the case's
   folder, with the profile's synced plugins disabled and its synced research
   skill denied, as in slice 002-03. The release plan's R-04 retirement path
   then gets a dated note saying so. The probe also runs prompts 4 and 7 once
   on each model, to set the low `max_turns` for prompts 1 to 4, 7 and 8 (A4),
   and the record says why the value was chosen. It runs prompt 5 once on each
   model at the default of 10 turns, to price prompts 5, 6, 9 and 10. The cost
   ceiling is twice the cost these runs predict, 96 runs at the first group's
   highest cost per run plus 64 at the second's, which leaves room for runs
   made again at twice the turns.
3. **The cases are fixed before the runs.** The ten cases, their graders,
   their fixtures and their scaffold scripts are committed under
   `evals/activation/` at the repository root before the first counted run, so
   the commit shows they came first. Nothing is added under `hosts/claude`.
   Each run uses a disposable copy of `hosts/claude` outside the repository,
   checked byte-equal to it, with the cases copied inside it, since
   `--eval-dir` must be below the plugin, and the competitors' installed
   folders copied where the cases' `plugins:` can reach them. Each case's
   `scaffold_script` only copies its fixture into the run's folder. Each case
   has a `tool_used` grader on `Skill` for its expected first pick, and a
   `min: 0, max: 0` grader on `Agent` for each coaster hat, with `arm: both`.
   Prompts 9 and 10 have a `min: 0, max: 0` grader on every coaster skill
   instead of an expected one. The fixtures are synthetic dossiers written from
   coaster's templates, plus the plan and the note for prompts 9 and 10. They
   hold nothing private, and the repository's term searches find nothing in
   them.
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
7. **The listing and its cost.** Right after AC 1, before any counted run and
   while no skill has been used in the profile, a headless session on each
   model, with all three plugins installed and nothing else enabled, gives the
   record:
   - whether each of coaster's six skills is in the skill listing with its
     whole description, or is missing or cut short (`RCH-03`);
   - the headroom: the model's context window as the session reports it, the
     listing budget `RCH-03` gives, 1% of that window, and the length of all
     the listed descriptions and of coaster's six (A8);
   - whether the probe's listing agrees with the profile's (A8);
   - `/skill-doctor`'s output, with each coaster skill's listing cost, or a note
     that it printed nothing under `-p` (A6);
   - `claude plugin details coaster`'s output.
8. **The result table.** `evidence/slice-01-activation-runs.md` gives, for each
   prompt and model, the count of runs in each class. Below it: the coaster
   misses, named by pair of skills; the competitor picks, named by skill and
   marked deferred where they are; the prompts where a loss reaches four of
   sixteen, by class; the hat check; the listing, its headroom and its cost;
   and the method, versions and settings used. It says that every run was a
   new session. It interprets nothing beyond the counts. The call is 004-02's.

### Verification scenario

**Preconditions:** A disposable profile in its own `CLAUDE_CONFIG_DIR`, signed
in by Julien. coaster, `bmad-toolbox` and `mattpocock-skills` installed from
their marketplaces. No secrets in any case, fixture or log kept.

**Invocation:** From the disposable copy, either
`claude plugin eval <copy> --eval-dir <cases> --ablation none --no-publish --scaffold --runs 8 --model <model>`
with `--max-cost-usd` at the ceiling, or the headless fallback AC 2 names. The
exact commands go in the record.

**Preserved behavior:** The package does not change: `scripts/build_host_packages.py --check`
exits 0 before and after, and nothing under `hosts/claude` is added or
edited.

**Code revision / dirty-change identity:** The commit holding the cases, and the
package version under test.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1 | Three plugins installed, versions and phrases recorded | | not-run | |
| 2 | 2 | The probe's listing and fixture checked; the method, `max_turns` and the ceiling set | | not-run | |
| 3 | 3 | Ten cases committed before the first counted run; nothing under `hosts/claude` | | not-run | |
| 4 | 4 | A grader expecting the wrong skill reports a fail | | not-run | |
| 5 | 5 | 160 runs, each with a first pick and a class | | not-run | |
| 6 | 6 | Every `Agent` call listed; any hat outside `challenge` flagged | | not-run | |
| 7 | 7 | The listing checked in the profile and in the probe; both cost outputs recorded | | not-run | |
| 8 | 8 | The result table written | | not-run | |

**DoD:**
- [ ] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [ ] AC 4 shows a grader able to fail.
- [ ] The term and path searches pass on everything this slice commits.
- [ ] Reviewed by `reviewer` subagent. Reviewer prompt built by
      `review.py`.
- [ ] Implementation review passed.
- [ ] Deviation log produced under this slice heading.
- [ ] Reconciliation sweep produced under this slice heading.
- [ ] Reconciliation review passed.
- [ ] `docs/refinement-todo.md`'s "Testing framework" entry records this
      slice's choice for the activation test, and any decision deferred during
      the runs is added.

### Close-out (post-DONE)

These items can only be ticked AFTER the final `RECONCILED → DONE`
transition. Slice-land's `check_dod` (slice 009-01) excludes them
from the count.

- [ ] `docs/specs/README.md` regenerated by `workflow.py status-board`.
- [ ] Primer hygiene: the spec is still in flight while 004-02 is open, so
      the Active-specs entry stays.

**Anti-horizontal-phasing check:** After this slice, anyone can read which
skill Claude Code picks, in a new session, for each of ten everyday ways of
asking for coaster's work, next to the two packs most likely to take those
prompts. That is R-04's
answer, and the cases can be run again.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

_None yet._

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | `no-op` | _To check at reconciliation._ |
| `docs/specs/README.md` | `updated` | _To check at reconciliation._ |
| `docs/product-vision.md` | `no-op` | _To check at reconciliation._ |
| `docs/architecture.md` | `no-op` | _To check at reconciliation._ |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `no-op` | _To check at reconciliation._ |
| `docs/inbox.md` | `no-op` | _To check at reconciliation._ |
| `docs/refinement-todo.md` | `updated` | _To check at reconciliation._ |
| `docs/memory/**` | `no-op` | _To check at reconciliation._ |
| `docs/decisions/README.md` / ADR index | `no-op` | _To check at reconciliation._ |
| `docs/releases/claude-code-first-release.md` | `no-op` | _A dated note if AC 2 falls back._ |
