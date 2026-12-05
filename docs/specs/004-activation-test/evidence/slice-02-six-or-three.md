# Slice 004-02: the six-or-three call

Every count here is from
[004-01's result table](slice-01-activation-runs.md#the-result-table-ac-8):
160 runs, eight a prompt on each of Sonnet and Opus, each a new session with
coaster alone. Dates are this machine's clock, Pacific time.

## The flow check (AC 1)

No prompt had a coaster miss: none in the sixteen runs of each of prompts 1
to 8. So no case gained a `history_file`, and nothing ran. Whether
`history_file` works (spec A7) stays untested.

## The call (AC 2), 2026-12-04

Julien read 004-01's result and made the call: "keep six".

By the rule set before the runs:

- **Coaster misses:** none on prompts 1 to 8, so none reached four of
  sixteen. None fell between the skills the three-skill variant would merge,
  `capture` with `frame` and `name` with `handoff`, and none involved
  `challenge`. Prompts 9 and 10 had no over-reach either.
- **The listing:** no coaster description was missing or cut short, so the
  listing branch does not fire. The headroom is advisory: the listing takes at
  most 45% of the default budget. That was measured in a headless session,
  with a different set of built-in skills from the eval runs'
  ([004-01's AC 7](slice-01-activation-runs.md#the-listing-and-its-cost-ac-7)).

So the rule brings nothing back, and the pack keeps six skills. No ADR is
written, and no spec is reserved for the three-skill variant.

- `docs/refinement-todo.md`'s "Six skills or three" is struck through and
  points here.
- The release plan's Cutline row for the three-skill variant says Julien kept
  six.

## The descriptions (ACs 3 to 6)

- **AC 3:** no prompt reached four of sixteen in any class, with no loss in
  160 runs. No description changes, and no paraphrase is written.
- **AC 4:** no description was missing or cut short, so none is shortened,
  and the listing check does not run again.
- **AC 5:** the package does not change. `scripts/build_host_packages.py
  --check` exits 0, and the pre-release stays `0.1.0-pre.12`.
- **AC 6:** with no change, the suite does not run again.

## The hat check (AC 7)

004-01 flagged nothing. All 96 hats came in runs that picked `challenge`
first, and the prompts written to draw a hat started none. The note proposed
to Julien for ADR-0003, after its kill criteria, with its link written for
`docs/decisions/`:

> **Note, 2026-12-04:** R-04's activation test
> ([spec 004](../specs/004-activation-test/spec.md)), with coaster alone, saw
> no hat started directly outside `challenge`. Across 160 new sessions on
> Sonnet and Opus, all 96 hats came in runs that picked `challenge` first.
> The two prompts written to draw a hat, "Be skeptical about this migration
> plan" and "How would a competitor react", started none. So B2 held, and
> this kill criterion was not met. A hat started as the subagent of another
> installed skill, such as grilling's, is untested. The decision is unchanged.

Status: appended to ADR-0003 on Julien's go-ahead, 2026-12-04. Asked whether
to append the note as written above, Julien chose "Append the note".

## The release plan and the entries (AC 8)

- **The release plan's check line**, "R-04's activation test has a result,
  and the six or three call is made", points to 004-01's result and to this
  call. No loss was left to ship with.
- **"Activation on natural phrasing in chat"** gains one line with Claude
  Code's result. Prompts 1 to 8 had 128 hits in 128 runs, and none picked no
  skill. No rerun ran, so no count is in-sample and there are no paraphrases.
  The entry stays open for R-02.
- **"Descriptions next to installed competitors"** stays open. It says that no
  description changed, so no competitor phrase from `V-02` was written into
  one.
