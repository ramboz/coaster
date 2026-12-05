---
status: DONE
dependencies: [002-02]
last_verified: 2026-12-04
frame_review: true
---

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 002-03 — the next real idea

**Goal:** Julien installs coaster fresh from GitHub and runs the loop on his
next real idea, from `capture` to his own decision and, for a go or a pivot, on
to `handoff`, interactively, in a profile kept to coaster, and nothing about
the idea enters this repository. The run is controlled where the floor is
concerned and is otherwise judged on what got in his way. Whatever Julien
decides about the idea, the slice can pass.

**DoR:**
- ✅ 002-02 is DONE, and its pre-release is on `origin/main` (`2ed39a4`, 2026-11-12).
- ✅ Julien has a next real idea ready (confirmed 2026-11-11).
- ✅ Julien has time for one interactive loop (A5): started 2026-11-12.

**Acceptance Criteria:**

1. **A fresh install from GitHub.** In a new disposable profile,
   `claude plugin marketplace add ramboz/coaster` and
   `claude plugin install coaster@coaster` succeed, and Julien signs in there.
   The installed version is the one in `origin/main`'s
   `hosts/claude/.claude-plugin/plugin.json`, and each installed `SKILL.md` is
   byte-identical to `hosts/claude` at that commit.
2. **Julien runs the loop on his real idea, as far as his decision takes
   it.** In an empty `git init` folder outside this repository, in the default
   permission mode rather than auto mode, which hides most prompts (001-02),
   Julien runs `capture`, `scout` and `frame` from the installed plugin, and
   `challenge` only if he asks for a round. The loop then follows coaster's own
   rules (`frame`'s Output, `handoff`'s description):
   - for a go or a pivot, `name` if the idea has no name yet, then `handoff`,
     and `handoff.md` exists;
   - for a no-go or a park, the recorded decision ends the loop, and the record
     says "handoff not run: the decision was <kind>";
   - if Julien has not decided by the end of the run, `frame`'s At a glance
     block and suggested call end the loop, and the record says so.

   No outcome is required. A skill Julien chose not to run is recorded with his
   reason. Where `name` or `handoff` did not run, 002-01's installed runs remain
   their evidence, and A2's helper friction is judged on the helpers that did
   run.

   **Ruled by Julien, 2026-11-12:** the first session ran in auto mode, the
   mode Claude Code 2.1.322 starts a fresh profile in when none is set, and
   ended after `name`, with no `handoff`. Julien chose to finish the loop on a
   resume of that session in the default permission mode, with the synced
   plugins disabled and `permissions.defaultMode: "default"` in the profile's
   settings, by running `handoff` there.

   **Ruled by Julien, 2026-12-04:** "let's consider that it worked". The
   resume's `handoff` counts as run. The run folder and the session log were
   cleared with this session's scratch folder on 2026-11-30, before anyone read
   them, so the record holds no check of `handoff.md` or of the resume.
   002-01's installed runs remain the checked evidence for `handoff`.
3. **The floor ran, whatever else the profile loaded.** Signing in can bring
   account-synced plugins and skills into the profile, including on resume
   (001-02, and the spec's Current state), and `scout` and `challenge` hand
   work to a research or grilling skill when one is present. So:
   - before the first session and before each resume, the output of
     `claude plugin list` under the profile and the contents of its
     `skills/synced/` folder are recorded, with any research or grilling skill
     named, and any plugin other than coaster is disabled, as in 002-01. If one
     joins mid-session anyway, the record names it and any files its hooks
     wrote, and friction it caused is not counted against coaster in AC 7;
   - each such skill is blocked with a `Skill(...)` deny rule in that profile's
     settings, or turned off on the account for the run, as in 002-01;
   - Julien asks `scout` for its quick pass, which 002-01's AC 12 makes it
     honour, and `challenge` for the three hats if he asks for a round;
   - the session log shows `scout`'s quick pass run by the session itself, the
     link check run or its refusal handled as 002-01's AC 2 requires, and no
     `Skill` call to a skill outside coaster.

   If `scout` or `challenge` hands off anyway, the hand-off is recorded as
   scope-3 evidence and filed as a bug against the skill. The real idea is not
   used up: once the fix ships, Julien runs `scout`'s quick pass, or the round,
   again on the same dossier, and that run is judged instead.
4. **The only prompts are for what the loop really does.** The session log
   shows no read, listing or search of the installed plugin's folder other than
   the helper commands. Julien reports each kind of permission prompt he saw,
   and each is for `WebSearch`, `WebFetch`, one of the two helper commands, or a
   change inside the run folder. None is for a packaged file. For each helper
   prompt, the record gives the rule its "don't ask again" option offers, with
   home directory paths trimmed. 002-01 settled A2 with Julien's probe, so
   this records it again in a real session. Each helper that
   ran did so from the installed path after his approval, and its result is in
   the dossier or `naming.md`.

   **Ruled by Julien, 2026-12-04:** this AC passes on the log. The first
   session ran in auto mode, which hid most prompts, and the resume's log was
   lost, so Julien reports no kind of prompt, and no "don't ask again" rule was
   saved for either helper. The rule stays as 002-01's probe found
   it, `Bash(python3 *)` (A2, ADR-0002). The log shows no read, listing or
   search of the installed plugin's folder other than the two helper commands,
   each run from the installed path, and each followed by the write its skill
   asks for.
5. **A challenge round, if one ran, passes the hat check.** If Julien asks for
   a round, every hat's prompt in that session's log passes 002-02's AC 6, and
   AC 7 there applies to a failure. The comparison was built for headless
   stream-json logs, and the interactive transcript's format has not been
   probed, so the record says how the command read it, or how it was
   adapted.
6. **Nothing about the idea enters this repository.** The dossier, its sibling
   files and the session log stay outside. The slice's record gives only the
   shape of the run: the skills run and their order, the installed version, the
   heading checks, counts and statuses, and the kinds of prompts. It gives no
   slug, title, quote or claim from the idea. Before the push that lands this
   slice, the path search, the term search, and a search for the idea's slug
   and a few distinctive words Julien names, kept outside the repository, find
   nothing, both in the tree being pushed and in `git log -p origin/main..HEAD`.
   A search of the tip alone would miss a draft that a later commit removed,
   and a push publishes every commit.
7. **What got in the way becomes follow-ups.** Each thing that broke or
   confused Julien is filed in `docs/bugs/` or `docs/inbox.md` without the
   idea's content. A fix to the package within this slice ships as a
   pre-release bump after the searches.

### Verification scenario

**Preconditions:** 002-02 is DONE and pushed. A new empty folder as
`CLAUDE_CONFIG_DIR`, and Julien signs in there by hand. No secrets.

**Invocation:** Each command runs with `CLAUDE_CONFIG_DIR` set to the new
folder.

```bash
claude plugin marketplace add ramboz/coaster
```

```bash
claude plugin install coaster@coaster
```

Then Julien starts `claude` in an empty `git init` folder outside this
repository, with no `--plugin-dir` and no permission flag, and runs the loop.
Afterwards the session log under that profile is read for ACs 3 to 5, and
nothing from it is copied into the repository.

**Preserved behavior:** `capture` still asks only its five questions and judges
nothing. `challenge` runs only when Julien asks.

**Code revision / dirty-change identity:** Record the commit on `origin/main`
that was installed and the installed version.

**Recorded revision:** coaster `0.1.0-pre.12`, installed from GitHub at `2ed39a4` into a new disposable profile, with Claude Code 2.1.322, on 2026-11-12. One interactive session on Sonnet ran from `capture` to `name`, and a resume of it in the default permission mode ran `handoff`. The shape of the run is in [evidence/slice-03-run.md](evidence/slice-03-run.md). The profile, the run folder and the session log stayed outside the repository, in this session's scratch folder, which was cleared on 2026-11-30. The record was written on 2026-12-04 from the notes and script output kept in this session's own log.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1 | Fresh install at the version on `origin/main`, byte-identical | `claude plugin marketplace add` and `claude plugin install` succeeded in a new profile, and Julien signed in there. Installed `0.1.0-pre.12`, as in `hosts/claude/.claude-plugin/plugin.json` at `2ed39a4`. The six `SKILL.md` files are byte-identical to `hosts/claude` at `2ed39a4`, and so is the rest of the installed folder, apart from Claude Code's `.in_use` marker. | pass | [evidence](evidence/slice-03-run.md#install-ac-1-2026-11-12) |
| 2 | 2 | The loop ran as far as Julien's decision takes it | In the first session, in an empty `git init` folder: `capture`, then `scout` (third try), `frame`, `challenge` at Julien's request, his decision (go), then `name`, which wrote `naming.md`. The session ran in auto mode, and `handoff` did not run in it. On Julien's ruling, a resume in the default mode ran `handoff`; its log was cleared before it was read, so `handoff.md` was not checked. | pass, as ruled | [evidence](evidence/slice-03-run.md#the-first-session-2026-11-12); rulings under AC 2 |
| 3 | 3 | Plugin lists recorded; the quick pass and link check ran, with no hand-off | Before the first session, `claude plugin list` showed coaster only, and there was no `skills/` folder. jig, data and cowork-plugin-management, synced from the account, loaded at the session's start anyway. The record names them and the four files jig's hooks wrote, and the session made no call to them. Before the resume they were disabled, and the list and `skills/synced/` (13 skills) recorded again. `deep-research` was blocked by the deny rules throughout. `scout` ran the quick pass in the session at Julien's request. The link check ran from `<root>` (24 links: 20 resolved, 4 refused with a 403), and an `Edit` to the dossier followed. No `Skill` call was made. | pass | [evidence](evidence/slice-03-run.md#the-floor-before-the-first-session-ac-3); [before the resume](evidence/slice-03-run.md#before-the-resume-ac-3-2026-11-12) |
| 4 | 4 | Only the expected kinds of prompt, and no packaged file read | Only the two helper commands named `<root>`, and nothing read, listed or searched it. Both ran from the installed path. The first session was in auto mode. Julien reports no kind of prompt, and no "don't ask again" rule was saved. The log shows one `AskUserQuestion` and six `WebSearch` calls that came back with Claude Code's message for a declined tool call, so a `WebSearch` prompt, one of the expected kinds, may have shown; whether they were declined at a prompt or by an interrupt is not recorded. The resume's prompts went unrecorded. | pass, as ruled | [evidence](evidence/slice-03-run.md#order-and-tool-calls); ruling under AC 4 |
| 5 | 5 | Any round's hat prompts pass 002-02's AC 6 | Three `Agent` calls, `coaster:skeptic`, `coaster:rival` and `coaster:customer`, in one message. Each prompt holds only the hat's name, the dossier path, "Earlier rounds: none" and the date. Each hat's system prompt equals its installed agent file's body, and all four parts match exactly. Every hat ran on Sonnet, used only `Read`, `Glob` and `WebSearch`, apart from the `SubagentHandback` call Claude Code makes to return each reply, and touched nothing under `<root>`. The comparison was adapted to the interactive transcript, which has no `init` or `task_started` event: each hat was matched to its `Agent` call through its subagent's `meta.json`. | pass | [evidence](evidence/slice-03-run.md#the-hat-check-ac-5) |
| 6 | 6 | The record gives the shape only, and the searches find nothing in the tree or the pushed history | The record gives the skills run and their order, the installed version, the heading checks, counts, statuses and the kinds of call, with the idea's folder name written `<slug>`. The path pattern, the term list, the idea's folder name, two words Julien named and the names `name` checked, all kept outside the repository, found nothing in the tree or in `git log -p origin/main..HEAD` on 2026-12-04, once the commit that recorded the run was amended to drop the two words (deviation 7). The path pattern's only hits are the GitHub handle and the commit author, both already on `origin/main`. | pass | [evidence](evidence/slice-03-run.md) |
| 7 | 7 | Follow-ups filed without the idea's content | Two items in `docs/inbox.md`: `scout`'s second try searching before it wrote its brief, and fresh profiles starting in auto mode. Two new learnings, on auto mode and on keeping a run's record out of a session's scratch folder, and two extended, on when synced plugins arrive and on matching hats in an interactive transcript. None names the idea. Nothing is known about what got in Julien's way during the resume, whose log was lost. No package byte changed, so there is no pre-release bump. | pass | `docs/inbox.md`, `docs/memory/learnings.md` |

**DoD:**
- [x] All ACs pass, with the table above filled in from the real run. ACs 2
      and 4 pass by Julien's rulings.
- [x] Reviewed by `reviewer` subagent. Reviewer prompt built by `review.py`.
- [x] Implementation review passed.
- [x] Deviation log produced under this slice heading.
- [x] Reconciliation sweep produced under this slice heading.
- [x] Reconciliation review passed.
- [x] `docs/refinement-todo.md` updated if any decisions were deferred during
      implementation. None was; the follow-ups are parked in the inbox.

### Close-out (post-DONE)

- [x] `docs/specs/README.md` regenerated by `workflow.py status-board`.
- [x] Primer hygiene: this slice closes the spec, so compress its Active-specs
      entry in `CLAUDE.md` if it has one. It has none: Active specs lists only
      the worked example.

**Anti-horizontal-phasing check:** After this slice, coaster has taken a real
idea from a hunch to Julien's decision or `frame`'s suggested call, and on to
a handoff if he went ahead, installed from GitHub, in a session much like a
user's.

### Deviation log (after reconciliation)

The original slice is preserved above, with each ruling dated under its AC. Implementation notes:

1. **The first session ran in auto mode.** The scenario starts `claude` with no permission flag, which the slice took to mean the default mode. Claude Code 2.1.322 starts a fresh profile in auto mode when no mode is set: all 34 of the transcript's permission-mode entries say `auto`, most prompts never showed, and no "don't ask again" rule was saved. On 2026-11-12 Julien chose to finish on a resume in the default mode, with `permissions.defaultMode` set in the profile and `--permission-mode default` passed. AC 4 passes by his ruling. The inbox and a new learning record the default for later runs.
2. **A2's friction was not judged.** The spec's A2 says Julien judges the helpers' friction here. In auto mode no helper prompt was recorded and no rule was saved, so it was not, and A2 carries a note. ADR-0002 and the release plan's second look at the helpers' "don't ask again" exposure stand on 002-01's probe. ADR-0002 said 002-03 would record the rule again and named it in its repeat-prompt kill criterion; on Julien's go-ahead, a dated note at its end says neither was shown here.
3. **The raw record was lost before the slice closed.** The profile, the run folder, the transcript and the scripts that read it sat in this session's scratch folder, which was cleared on 2026-11-30. The evidence file was written on 2026-12-04 from the notes and script output kept in this session's own log. Its counts for each step were recounted from that output, and they correct one figure in the run's notes, the quick pass's number of searches. Nothing in the record can be checked again against the run. A new learning says where to keep a run's record.
4. **`handoff` counts as run by ruling, not by evidence.** The first session ended after `name`. Nobody read the resume that was to run `handoff`, because its log went with the scratch folder, and on 2026-12-04 Julien ruled that it worked. So this slice never checked `handoff.md`, and 002-01's installed runs remain `handoff`'s checked evidence, as AC 2 provides for a skill that did not run. The release plan's whole-loop check says the same.
5. **Synced plugins loaded though the floor showed none.** `claude plugin list` after sign-in showed coaster only, but jig, data and cowork-plugin-management loaded at the first session's start. jig's hooks ran, wrote four files in the run folder and added a hint to the context, and the session made no call to any of them. AC 3 asks only that a plugin that joins be named, with the files its hooks wrote, and they were disabled before the resume. The learning on synced plugins now says when they arrive.
6. **The hat check was adapted to the interactive transcript.** As AC 5 asked, the record says how: each hat was matched to its `Agent` call through its subagent's `meta.json`, and its system prompt was read from the `prompt_snapshot` attachment, with 002-02's comparison unchanged. The script was lost with the scratch folder; the evidence file and the learning on subagent transcripts describe the method.
7. **The idea's folder name came from this session's log.** AC 6 asks for a search for the slug and for words Julien names. With the dossier gone, the slug was read from this session's own log, where the analysis had printed it. Julien named two words, kept outside the repository, and the search also covered the names `name` checked, read from the same log. The first draft of this record wrote the two words into row 6 and into this item. Both reviews caught it before any push. The words were removed and the commit that added them was amended, so no commit on the branch holds them, and the searches were run again on the tree and on `git log -p origin/main..HEAD`.
8. **The record was corrected after review.** Besides the two words, the reviews found that the record said no "don't ask again" rule was offered, when it shows only that none was saved. It did not say that the six searches of `scout`'s second try came back with Claude Code's message for a declined tool call, which a `WebSearch` prompt may have caused. The hat row left out each hat's `SubagentHandback` call, the release plan counted three slices in a spec that now has four, and the `scout` follow-up left out jig's hint in the same session. All were fixed in the amended commit, apart from the release plan's opening count, which the reconciliation review caught and which now also names 002-01 to 002-03.
9. **Half of the preserved behaviour was not checked.** The scenario says `capture` still asks only its five questions and judges nothing. The record kept only `capture`'s calls, one `Write` and six `Edit`s with no search, across three replies from Julien. How many questions it asked and what the dossier said were lost with the run folder, so this half went unchecked, and so did the spec's non-goal about whether the run tripped on `capture`'s two inbox follow-ups. `challenge` ran only on Julien's request.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | `no-op` | No package change in this slice. |
| `docs/specs/README.md` | `updated` | Regenerated by `workflow.py status-board` at RECONCILED and again at DONE. |
| `docs/product-vision.md` | `no-op` | Scope and use cases are unchanged. |
| `docs/architecture.md` | `no-op` | No module boundary or interface changed. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `no-op` | `CLAUDE.md`'s Active specs lists only the worked example, by its own convention, so closing spec 002 removes nothing there. There is no `AGENTS.md`. |
| `docs/inbox.md` | `updated` | Two follow-ups for AC 7: `scout` searching before its brief, and fresh profiles starting in auto mode. |
| `docs/refinement-todo.md` | `no-op` | No decision was deferred there. |
| `docs/memory/learnings.md` | `updated` | New: a fresh profile starts in auto mode; a session's scratch folder does not keep a run's record. Extended: when synced plugins arrive; matching hats in an interactive transcript. |
| `docs/memory/glossary.md` | `no-op` | No new term. |
| `docs/decisions/lightweight-decisions.md` | `no-op` | Julien's three rulings settle this run's evidence and set no rule for later work, so they stay under ACs 2 and 4. |
| `docs/decisions/adr-0002-helpers-ask-for-bash.md` | `updated` | Accepted, so append-only. On Julien's go-ahead, a dated note says 002-03 recorded no helper prompt and saved no rule, so its settled assumption rests on 002-01's probe and its repeat-prompt criterion waits for later use (deviation 2). The decision is unchanged. |
| `docs/decisions/adr-0003-hats-as-plugin-agents.md` | `no-op` | B1 held again, and none of its kill criteria was met. |
| `docs/releases/claude-code-first-release.md` | `updated` | The whole-loop check points at this slice and says `handoff` counts as run by Julien's ruling. |
| `docs/specs/002-whole-loop-installed/spec.md` | `updated` | Notes on A2 and A5. This slice is the spec's last, so the spec goes to DONE with it. |
| `evidence/slice-03-run.md`, `reviews/slice-03-*.md` | `updated` | The run's shape, and the review verdicts. |
| `hosts/claude/**`, `skills/**`, `templates/**`, `scripts/**` | `no-op` | No package change. |
| `docs/bugs/README.md` | `no-op` | `scout`'s second try cannot be reproduced from a lost log, so it is parked in the inbox until a run shows it again. |
