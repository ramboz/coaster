---
status: DONE
dependencies: [004-01]
last_verified: 2026-12-04
frame_review: true
---

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 004-02 — the six-or-three call

**Goal:** Julien makes the six-or-three call from 004-01's result by the rule
set before the runs. Where a skill outside coaster took a coaster prompt,
where no skill was picked, where a coaster skill took a prompt that was not its own, or where
a description did not reach the skill listing, the descriptions are changed,
shipped as a pre-release, and run again, so the release check's R-04 line can
be ticked.

**DoR:**
- ✅ 004-01 is DONE, and its result table is committed (`b39c94c`).

**Acceptance Criteria:**

1. **Counted coaster misses are checked within the loop's flow.** For each
   prompt where a coaster miss reached four of sixteen in 004-01, a copy of its
   case gains a `history_file` holding one earlier exchange: the previous
   stage's request and its closing reply, which suggests this stage, as
   coaster's skills do. That copy runs eight times on each model. The record
   gives both counts, the new session's and the flow's. If `history_file` does
   not work (spec A7), the record says so and AC 2 goes ahead without it.
2. **The call is made by the rule.** Julien reads 004-01's result table, AC 1's
   counts, and 004-01's listing check with its headroom, and makes the call.
   The record quotes it. Under the spec's rule, three skills come back if:
   - coaster misses on prompts 1 to 8 reach four of sixteen. A coaster pick on
     prompts 9 or 10 is an over-reach, not a miss, and does not count here.
     The record says which of the misses fall between skills the three-skill variant would merge, `capture` with
     `frame` and `name` with `handoff`, or involve `challenge`, which it turns
     into a paste-ready prompt; or
   - a coaster description was missing or cut short from the listing, and
     AC 4's shorter descriptions still leave one out. Short of that, the
     headroom is advisory, and Julien weighs it.

   Then `docs/refinement-todo.md`'s "Six skills or three" entry is struck
   through and points to this slice, and the release plan's Cutline row for the
   three-skill variant says what happened. If the call is three, an ADR records
   it and a new spec is reserved for the variant, and this slice builds nothing
   of it. If the call is six although coaster misses counted, those prompts
   get AC 3's treatment like any other loss.
3. **Lost prompts get changed descriptions.** For each prompt where a loss
   other than a coaster miss reached four of sixteen in 004-01, the source
   description of the coaster skill involved, in `skills/<name>/SKILL.md`, is
   changed:
   - for a pick of a skill outside coaster, it is sharpened (`S-06`);
   - for a none, or a run cut off twice, it answers the prompt's way of asking
     more directly, which is the "Activation on natural phrasing" problem
     rather than an overlap;
   - for an over-reach, a coaster pick on prompts 9 or 10, it says more plainly
     what the skill is not for.

   Before any wording is written, one paraphrase of each such prompt is
   committed with the cases, so the rerun has a prompt the new wording was not
   written to. Julien sees each new wording before it ships. If no prompt
   reached the bar, this AC is met with no change, and the record says so.
4. **Descriptions missing from the listing are shortened.** If 004-01's AC 7
   found a coaster description missing or cut short, the descriptions are
   shortened, without dropping a phrase a prompt relies on. Julien sees the
   new wording before it ships. Whether all six now fit goes to AC 2's call.
   After any change under ACs 3 or 4, since added lines lengthen the
   descriptions, 004-01's listing check runs again on the rebuilt package,
   with its headroom.
5. **The package ships the change.** After any change under ACs 3 and 4, the
   package is rebuilt, `scripts/build_host_packages.py --check` and
   `claude plugin validate --strict` exit 0, and the pre-release in both
   `plugin.json` files is bumped.
6. **The whole suite runs again.** After any change under ACs 3 and 4, the ten
   cases and AC 3's paraphrases run again, eight times on each model, with
   004-01's method and settings and the rebuilt package. The record marks the
   ten cases' counts as in-sample, and gives the paraphrases' beside them. Each
   prompt whose loss counted, and each of AC 3's paraphrases, shows that loss
   in at most two of its sixteen runs. A prompt that reaches four of sixteen in a
   class that did not count for it before runs sixteen more times, and fails
   only if that class shows in at least eight of its 32 runs, since with eight
   or more prompts some reach four by chance. By the binomial, a prompt still losing three runs in ten passes the
   first test about 10% of the time, and one fixed to one in ten passes it
   about 79% of the time. If a loss remains, one more round of changes is
   allowed. After that, Julien decides whether the release ships with it, and
   the record quotes the ruling.
7. **The hat check is closed.** If 004-01 flagged ADR-0003's kill criterion,
   Julien decides the remedy, such as sharper agent descriptions or a
   superseding ADR, and AC 6's rerun starts no coaster hat outside `challenge`.
   If nothing was flagged, a dated note proposed to Julien records on ADR-0003
   that R-04's test, with coaster alone, saw no hat started directly outside
   `challenge`, and it is appended only
   on Julien's go-ahead.
8. **The release plan and the chat entry are updated.** The release plan's
   check line "R-04's activation test has a result, and the six or three call
   is made" points to 004-01's result and this slice's call.
   `docs/refinement-todo.md`'s "Activation on natural phrasing in chat" entry
   gains one line with Claude Code's result: 004-01's counts, including
   none, and any rerun's, marked in-sample, with the paraphrases'. It stays
   open for R-02. The entry "Descriptions next to installed competitors"
   stays open, and names any competitor phrase from `V-02` that AC 3 wrote into
   a coaster description, since that changes the overlap Julien left
   untested. If Julien ships with a loss left under AC 6, the
   release plan's check line names it.

### Verification scenario

**Preconditions:** 004-01's cases and method. A rerun only if ACs 3
or 4 changed a description.

**Invocation:** 004-01's commands, against the rebuilt package.

**Preserved behavior:** Each skill's body is unchanged. Only the description
lines of the skills ACs 3 and 4 name change, and the rebuild leaves every
other packaged byte as it was, apart from the version.

**Code revision / dirty-change identity:** The commit holding the changed
descriptions, and the pre-release version under test.
Observed: no description changed, so there is no such commit. The call rests
on 004-01's runs of `0.1.0-pre.12`. Both `plugin.json` files still read
`0.1.0-pre.12`, and this slice's commits touch nothing under `skills/`,
`hosts/`, `templates/` or `scripts/`.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1 | Each counted coaster miss run within the flow, or a note that it could not be | No coaster miss counted, so no flow case ran; A7 stays untested | pass | [evidence](evidence/slice-02-six-or-three.md), AC 1 |
| 2 | 2 | Julien's call quoted; the refinement entry and the Cutline row updated | "keep six"; "Six skills or three" struck through and pointing here; the Cutline row says Julien kept six | pass | [evidence](evidence/slice-02-six-or-three.md), AC 2 |
| 3 | 3 | Descriptions sharpened for each prompt over the bar, or none needed | None needed: no loss in 160 runs | pass | [evidence](evidence/slice-02-six-or-three.md), ACs 3 to 6 |
| 4 | 4 | Descriptions shortened and the listing checked again, or none needed | None needed: no description missing or cut short | pass | [evidence](evidence/slice-02-six-or-three.md), ACs 3 to 6 |
| 5 | 5 | The package rebuilt, checked and validated as a new pre-release | No package change, so no new pre-release; `--check` exits 0 and the package stays `0.1.0-pre.12` | pass | [evidence](evidence/slice-02-six-or-three.md), ACs 3 to 6 |
| 6 | 6 | The rerun: each counted loss at two of sixteen or fewer, and no new loss at eight of 32 | No change, so no rerun | pass | [evidence](evidence/slice-02-six-or-three.md), ACs 3 to 6 |
| 7 | 7 | The hat check closed, with a ruling or a proposed note | Nothing flagged. The note was proposed and, on Julien's go-ahead, appended to ADR-0003 | pass | [evidence](evidence/slice-02-six-or-three.md), AC 7 |
| 8 | 8 | The release check line and the chat entry updated | The check line points to 004-01 and here; the chat entry has Claude Code's counts; the competitors entry says no `V-02` phrase was added | pass | [evidence](evidence/slice-02-six-or-three.md), AC 8 |

**DoD:**
- [x] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [x] Any package change is a new pre-release, validated with
      `claude plugin validate --strict`.
- [x] The term and path searches pass on everything this slice commits.
- [x] Reviewed by `reviewer` subagent. Reviewer prompt built by
      `review.py`.
- [x] Implementation review passed.
- [x] Deviation log produced under this slice heading.
- [x] Reconciliation sweep produced under this slice heading.
- [x] Reconciliation review passed.
- [x] `docs/refinement-todo.md` updated if any decisions were
      deferred during the slice.

### Close-out (post-DONE)

These items can only be ticked AFTER the final `RECONCILED → DONE`
transition. Slice-land's `check_dod` (slice 009-01) excludes them
from the count.

- [x] `docs/specs/README.md` regenerated by `workflow.py status-board`.
- [x] Primer hygiene per spec 025-01 rule: this slice closes the spec, so
      check `CLAUDE.md` and compress or drop spec 004's Active-specs entry.
      `CLAUDE.md`'s Active specs lists only the worked example, so there was
      no spec 004 entry to drop.

**Anti-horizontal-phasing check:** After this slice, a user who asks for
coaster's work in their own words gets coaster's skill more often, or the
release plan's check line says where it does not (AC 8), and the pack's shape
is settled for the tag.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

1. **The run scripts are committed.** On Julien's go-ahead of 2026-12-04, the
   activation test's run scripts were copied unchanged from `<runs>` into
   `evals/activation/tools/`, with a README. No AC names them. The inbox item
   from 004-01 asked for them before spec 004 is DONE, since 004-01's record
   cites two of them and this slice ran no rerun. The item said "beside
   `evals/activation/`"; they went inside it, as `tools/`, next to the cases
   they run. By `claude plugin eval --help`, a folder with no `case.yaml` and
   no `prompt.md` is not a case, but no run has had `tools/` in place yet.
   `run_table.py` stays as copied: it has three unused lines and no
   executable bit, and it is run with `python3`.
2. **The craft pass uses Julien's `pr-review`.** 004-01's craft pass was
   built with jig's bundled baseline by mistake. Its command,
   `review.py pr-review --richer-skill pr-review --non-interactive`, named
   Julien's skill, but the `candidates` step had not run. With no candidate
   file, jig drops a named pick, and `--non-interactive` turned off the check
   that stops the build there. So that record's `prompt_source` gives the
   command, not the rubric applied, and a dated note in it now says so. For
   this slice, on Julien's choice, `candidates` ran first, and the craft
   prompt points the reviewer to Julien's own `pr-review` skill.
3. **ACs 1 and 3 to 6 are met with no change.** No coaster miss counted, no
   loss reached the bar, and no description was missing or cut short. So no
   flow case, no description change, no rebuild and no rerun took place, as
   the ACs allow.
4. **Review findings.** Both reviews found the evidence still waiting on the
   ADR-0003 go-ahead that had been given. The record now quotes it. The
   release plan's "picked the expected skill first" became "were hits", since
   prompts 9 and 10 expect no pick. The scripts' README now gives
   `run_case.sh`'s differences, the absolute `<out-dir>`, `classify.py`'s
   file-name rule and the source of the case rule, and shows `run_table.py`
   run with `python3`. The ADR note's "this kill
   criterion" stays as Julien approved it: it follows the list whose R-04
   item it means.
5. **The craft record is trimmed.** `record-review` wrote all 126 skills
   installed on the reviewing machine into the craft record's
   `shown_candidates`, some from work outside coaster. The record keeps the
   four high-confidence candidates and the applied `pr-review`, and its body
   says 121 were left out. `check-reviews` still clears REVIEWED.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | `deferred` | Its layout block still does not list `evals/activation/`. `README.md` is copied into the package, so the line waits for the next package change, with its pre-release bump; the inbox holds it. |
| `docs/specs/README.md` | `updated` | Regenerated by `workflow.py status-board` at REVIEWED, RECONCILED and DONE. At REVIEWED it added this slice's craft record to the shown-and-declined list: `pr-review` applied, `independent-review` declined, as in four earlier craft passes. |
| `docs/product-vision.md` | `no-op` | The call keeps six skills, the shape the vision already describes. |
| `docs/architecture.md` | `updated` | The layout line for `evals/activation/` names the scripts that run the cases. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `no-op` | `CLAUDE.md`'s Active specs lists only the worked example, by its own convention, so closing spec 004 removes nothing there. There is no `AGENTS.md`. |
| `docs/inbox.md` | `updated` | The run-scripts item is struck through as done here. |
| `docs/refinement-todo.md` | `updated` | "Six skills or three" is resolved. "Activation on natural phrasing in chat" gains Claude Code's result. "Descriptions next to installed competitors" gains a line and stays open. |
| `docs/memory/**` | `updated` | Two learnings from this slice's reviews: a craft pass picks its skill from `candidates`, run in full, and a craft record lists every installed skill. No new term. |
| `docs/decisions/adr-0003-hats-as-plugin-agents.md` | `updated` | Accepted, so append-only. On Julien's go-ahead, a dated note says no hat was started directly outside `challenge`. The decision is unchanged. |
| `docs/decisions/README.md` / ADR index | `no-op` | The index is derived from each ADR's Context, which the note does not touch. |
| `docs/releases/claude-code-first-release.md` | `updated` | The R-04 check line, the three-skill Cutline row and the R-04 risk point to the result and the call. |
| `docs/specs/004-activation-test/spec.md` | `updated` | A7 is marked untested: no coaster miss counted, so no case used `history_file`. Its Deferred table already says 004-02 resolves "Six skills or three". This slice is the spec's last, so the spec rolls up to DONE with it. |
| `evals/activation/tools/**` | `updated` | The run scripts, copied unchanged, and a README (deviation 1). |
| `evidence/slice-02-six-or-three.md`, `reviews/slice-02-*.md` | `updated` | The call, the ACs met with no change, and the review verdicts. |
| `reviews/slice-01-craft.md` | `updated` | A dated note says 004-01's craft pass applied jig's baseline, though its `prompt_source` names `pr-review` (deviation 2). |
| `evidence/slice-01-activation-runs*.md` | `no-op` | 004-01 is DONE, and its record cites `<runs>/classify.py` and `<runs>/run_table.py` as they ran. The same files are now in `evals/activation/tools/`, whose README says they were copied from `<runs>`. |
| `hosts/claude/**`, `skills/**`, `templates/**`, `scripts/**` | `no-op` | No package change; `--check` exits 0. |
