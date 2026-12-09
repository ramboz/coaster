---
status: DONE
dependencies: [006-03]
last_verified: 2026-12-08
frame_review: true
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on
     first use and link the term to docs/memory/glossary.md (or jig's lexicon).
     See docs/workflow.md "Self-defining vocabulary". -->

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 007-01 — `challenge` on Copilot CLI, and the docs for three hosts

**Goal:** A Copilot CLI user asks coaster for a challenge round and gets one
from the three hats, run as Copilot agents from the installed package, and
every live doc says what runs on Claude Code, Codex CLI and Copilot CLI.

**DoR:**
- 006-03 is DONE, so the Copilot package ships `challenge` and its hats.
- Julien agrees to the model runs on their Copilot account and one headless
  Claude Code run, and to installing the changed package in their Copilot
  home from a local marketplace, moved back to `main` afterwards. *Agreed
  2026-12-08: Julien chose the local marketplace over pushing a branch,
  since 006 already ran the install from GitHub.*

**Acceptance Criteria:**

1. **`challenge` names Copilot.** The hats route in `skills/challenge/SKILL.md`
   covers Copilot CLI: the model starts the three hats with Copilot's `task`
   tool, as `coaster:skeptic`, `coaster:rival` and `coaster:customer`, all in
   one turn, each with the same four-item prompt as in Claude Code. The Claude
   Code route keeps its meaning. Every host's manifest reads the same new
   pre-release, `--check` passes, and the Claude package passes `claude plugin
   validate --strict`.
2. **A round on Copilot, headless.** In a fresh `COPILOT_HOME` with the changed
   package installed from the worktree as a local marketplace, on the
   default model,
   `challenge` on a copy of coaster's own dossier writes the next
   `challenge/round-N.md`. Its events log shows:
   - three `task` calls in one turn, naming the three agents, each prompt
     holding only the hat's name, the dossier path, the earlier rounds' paths
     and the date;
   - each hat on the session's model, with its agent file's body whole in its
     system prompt;
   - each hat calling only tools on its list, none in the plugin's folder or
     the Copilot home, and no shell or write call;
   - a round file whose headings match `templates/challenge-round.md`, and
     whose section for each hat holds every line of that hat's reply section.

   The run records the model, and whether any hat searched the web, without
   requiring it. The same round runs once more with `--model
   claude-sonnet-5.5`, recording the same points; an extra item in a prompt
   is recorded, not failed, since the exploration saw one there.
3. **The hats' tools, on the path `challenge` uses.** An agent with the hats'
   exact `tools:` line, started with `task` from a skill, calls `web_search`
   and `web_fetch` with success, makes no other call, and has no `sql`,
   `skill`, shell or write tool by its own list and by its system prompt
   (ADR-0005's check run). The coaster hats cannot be started for a check
   outside a round, so a throwaway probe plugin carries the agent; the
   exploration's probe counts, since this slice does not change the agent
   files. The tools a hat gets when started with `copilot --agent` are
   recorded from `session.tool_baseline`.
4. **A round in Claude Code, headless.** With the changed Claude package
   loaded by `--plugin-dir`, as spec 002's slice 04 ran it, `/coaster:challenge`
   on a copy of coaster's own dossier starts the three subagents
   `coaster:skeptic`, `coaster:rival` and `coaster:customer` in one message,
   each prompt holding only the four items, and writes the round file.
5. **Julien's run.** Julien runs `challenge` interactively on Copilot in their
   signed-in home, with the changed package, on a dossier of their choice that
   stays outside the repository. The evidence records the round's engine, the
   hats' agents and tools, any prompt Julien saw, the settings, and the
   package version and commit (spec A1).
6. **The docs say what runs where.** No live doc says `challenge` cannot run
   on Copilot, or that coaster is only a Claude Code plugin:
   - `README.md`: the Copilot section and "Where it works" say `challenge`
     runs its hats there; the status line and "Not done yet" say that `scout`,
     `frame`, `name` and `handoff` have not been run on Codex or Copilot and
     that Codex has no `challenge` in this release;
   - `PITCH.md`, `CLAUDE.md`'s project line and `docs/product-vision.md` name
     the three hosts;
   - `docs/architecture.md` says how Copilot starts the hats, and that a hat
     started directly with `--agent` also gets Copilot's `skill` and `sql`;
   - a claim that `challenge` ran on Copilot names the models it ran on, in
     the evidence;
   - the release plan gets dated notes for Julien's scope 2 call and scope 3's
     outcome on each host;
   - `docs/refinement-todo.md` resolves "Copilot hats in parallel" and gives
     "Codex's `challenge` route" its new trigger;
   - the release workflow's install note gives the Codex and Copilot commands
     too, closing its `docs/inbox.md` item.
7. **Nothing private ships.** The term and path searches pass on everything
   this slice commits, and no dossier from the runs is committed.

### Verification scenario

**Preconditions:** 006-03 DONE. Copilot CLI `1.0.124-1` or later, the version
recorded. A scratch folder outside the repository for each run, holding a copy
of the dossier. A snapshot of Julien's Copilot `settings.json` and
`config.json` before the local install. Julien's install is moved back to
`main` from GitHub afterwards, with the version it loads recorded.

**Invocation:** `--check` and `claude plugin validate --strict`; `copilot plugin
marketplace add <worktree>` and `copilot plugin install` in a fresh home; `<runs>/copilot-challenge/tools/run.sh` for the round, and
`tools/analyze.py` on its events log; the exploration's `taskprobe` and
`agentcheck-*` runs for AC 3; `claude -p '/coaster:challenge challenge this'
--model sonnet --permission-mode acceptEdits --allowedTools
"WebSearch,WebFetch" --output-format stream-json --verbose --plugin-dir
hosts/claude --settings '{"enabledPlugins":{"coaster@coaster":false}}'` for
AC 4; Julien's interactive run.

**Preserved behavior:** The Codex package changes only in `README.md` and the
version. The Claude package also changes in `challenge`'s hats route, which
AC 4 runs; its Claude Code meaning stays.

**Code revision / dirty-change identity:** the commit holding the changed
package, with its version. *Observed:* `cb171e8`, package `0.2.0-pre.4`,
Copilot CLI `1.0.124-2`, Claude Code `2.1.339`, installed from the worktree as
a local marketplace (Copilot) and by `--plugin-dir` (Claude Code). After
`v0.2.0` was released mid-slice, the commits were rebased onto it
(`cb171e8` became `069a481`, at `0.3.0-pre.1`), and AC 5's fix and the
README rebuild landed in `14604db` and `ff327f3`, where one more Copilot
round ran.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1 | The hats route names Copilot's `task`; one new version; `--check` and validation pass | The route names both hosts and Copilot's `task`, and leaves out a round number; `0.2.0-pre.4` in all five manifests; `--check` exit 0; strict validation passes; build 297 lines | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-1-challenge-names-copilot) |
| 2 | 2 | A Copilot round from three parallel `task` calls, minimal prompts, whole system prompts, read-only hats, template headings, sections whole | Default model `gpt-6.1-sol`: three `task` calls in one turn, four-line prompts, bodies whole, 45 `view` calls in the run folder and nothing else, headings match, every reply line in the round; no web call. Sonnet: the same with background `task`s, four-item prompts, 21 web calls, one word moved in one skeptic line | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-2-a-round-on-copilot-headless) |
| 3 | 3 | A `task`-started agent with the hats' tools line calls both web tools and has no `sql`, `skill`, shell or write tool; the `--agent` tool set recorded | The probe agent: five tools, both web calls succeed, no other call, no `sql`, skills or shell section in its system prompt. `--agent`: seven tools, with `skill` and `sql` | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-3-the-hats-tools-on-the-path-challenge-uses) |
| 4 | 4 | A Claude Code round from three subagents in one message | Three `Agent` calls in one message, four-line prompts, bodies whole, read and web calls only, inside the run folder; headings match; every reply line in the round | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-4-a-round-in-claude-code-headless) |
| 5 | 5 | Julien's run recorded | ADR-0005's model kill criterion fired here; the spec's "ADR-0005's checks" gives Julien's disposition. Copilot `1.0.124-2`, signed-in home, `gpt-6.1-sol`, `pre.4` live from the worktree: three `task` calls in one turn, four-line prompts, bodies whole, `view` and `glob` only, headings match, sections whole. The model passed `model: claude-opus-5.5` to each hat (now forbidden by the route), and ran an unasked `git fetch` and `git merge origin/main`, both approved | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-5-juliens-run) |
| 6 | 6, 7 | Docs updated; searches clean | README, PITCH, `CLAUDE.md`, vision, architecture, release plan, refinement-todo, inbox, learnings and the release note updated; the path, name and term searches find nothing on `git diff origin/main`, `git log -p origin/main..HEAD` or the tree; no run dossier committed | pass | [evidence](evidence/slice-01-copilot-challenge.md#ac-6-the-docs-say-what-runs-where), [evidence](evidence/slice-01-copilot-challenge.md#ac-7-nothing-private-ships) |

**DoD:**
- [x] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [x] The package change is a new pre-release, and the Claude package still
      passes `claude plugin validate --strict`.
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
      Notes column receives any load-bearing per-slice invariant
      (it's preserved across regen).
- [x] Primer hygiene per spec 025-01 rule: this slice closes the spec, so
      check `CLAUDE.md` and compress or drop the spec's Active-specs entry.
      (`CLAUDE.md` lists no entry for 007: nothing to drop.)

**Anti-horizontal-phasing check:** after this slice, a Copilot CLI user can run
a challenge round with the three hats, as Claude Code users can, and the docs
tell users of each host what they get.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

1. **The frame critique reshaped AC 3 and added AC 4.** Its first round
   found that a hat started with `copilot --agent` also gets Copilot's
   `skill` and `sql`, so the draft's AC 3 checked a path `challenge` never
   uses, on the hat's own word. AC 3 now reads the tools of a `task`-started
   probe agent from its calls and system prompt, and records the `--agent`
   set; A4 and A5 cover the models tried and the `--agent` extras. The
   shared text ships to Claude Code too, so AC 4 runs a Claude Code round.
2. **A local marketplace, not a pushed branch** (Julien, 2026-12-08): 006
   already ran the install from GitHub, so every Copilot run in this slice
   loads the package from the worktree.
3. **"Round number" joined the prompt's leave-out list.** The Sonnet
   exploration round added "This is round 2." to each prompt; on the new
   text, Sonnet's prompts had four items.
4. **`v0.2.0` shipped mid-slice.** Julien merged release PR #5 at 01:32 UTC,
   before the slice's package change. In Julien's interactive session, the
   model then ran `git fetch` and `git merge origin/main` in the worktree,
   unasked, and the merge stopped on the five manifests' versions. The merge
   was aborted and the slice's commits rebased onto `616348b` (Julien's
   choice), and the version became `0.3.0-pre.1` in place of `0.2.0-pre.4`
   (Julien, 2026-12-08), with `CONTRIBUTING.md`'s Versions paragraph saying
   so. The README's status line, `PITCH.md` and the vision's note now say
   what `v0.2.0` shipped.
5. **"Pass no model of your own" joined the hats route** (Julien,
   2026-12-08). In AC 5's run the model passed `model: claude-opus-5.5` to
   each hat. This fired ADR-0005's kill criterion "a Copilot hat … runs on
   another model"; the spec's "ADR-0005's checks" gives the disposition. A
   headless round never passes a model, so the fix is shown only not to
   break anything (`ff327f3`'s round), and an inbox item asks the next
   interactive Copilot run to check it. AC 4's Claude Code round ran on
   `cb171e8`, before this sentence, so the final route's last sentence has
   not been run on Claude Code; DoR consent covered one Claude Code run.
6. **AC 5's run was in the worktree, not outside the repository.** Its
   placeholder dossier and round were moved to the scratch folder and are not
   committed. The unasked git commands are why
   `docs/memory/learnings.md` now says to run interactive checks in a scratch
   folder.
7. **Recorded, not changed:** on `gpt-6.1-sol` the hats searched the web in
   one round of three (spec A2); the Sonnet parent moved one word in one
   copied line, where `challenge` says to copy each section as the hat
   replied it; every parent also used the shell. Listing commands ran
   (`git status`, `ls`, `head`, `find docs`, `grep`), and the rest needed an
   approval the headless runs could not give: Copilot's `python3` heredocs
   and a `sed` loop, and in Claude Code a `find` with a bare glob, a `find`
   in the profile's folder, a `cd` before `git` and a `python3` heredoc. None
   came from a hat.
8. **Left for after the slice:** `v0.2.0`'s release note gives only Claude
   Code's commands, since the workflow fix came after the release, and its
   README says `challenge` cannot start its hats on Copilot. The next release
   carries both fixes; editing `v0.2.0`'s note by hand is Julien's call.
9. **The run tools outside the repository are weaker than the evidence**
   (deferred: the sweep's last row).
   `analyze.py` flags a hat path only under `installed-plugins` or
   `.copilot`, which no hat path in this slice's setup could reach, and
   `round_check.py` checks that each reply line is in the round, not that the
   section is in one piece. The evidence's claims rest on separate checks of
   every hat path against its run folder, and the craft review confirmed
   them against the events. Fix both before reusing them.
10. **Dates** in this slice and spec are Julien's local dates; the evidence's
    clock times are UTC.
11. **`0.3.0-pre.1` absorbed later package bytes without a new version.**
    The version was set in `069a481`, at the rebase. After it, `14604db`
    added a sentence to `challenge`, `ff327f3` rebuilt the packages'
    `README.md`, and the review fixes changed `README.md` again; every
    package copies it. `CONTRIBUTING.md` bumps the pre-release on every
    package-byte change so that installs update, but `0.3.0-pre.1` was never
    published: every install of it was a scratch home or Julien's, loading
    live from the worktree, and Julien's is back on `v0.2.0`. The first push
    publishes it with these bytes.
12. **ADR-0005's open questions** are struck with a dated pointer to the
    spec's "ADR-0005's checks", as `docs/conventions.md` allows for an
    accepted record.

### Reconciliation sweep

Against `origin/main` at `616348b` (`v0.2.0`), the slice's base after the
rebase; a diff against an older local `main` also lists specs 002 to 006.

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | `updated` | Per-host install notes, status line, "Where it works", "What's inside" and "Not done yet" say what runs on each host and what `v0.2.0` shipped; rebuilt into the three packages. |
| `docs/specs/README.md` | `updated` | Regenerated by `workflow.py status-board` during the slice; the close-out regenerates it once more after DONE. |
| `docs/product-vision.md` | `updated` | The "Later: Codex and Copilot" phase gained a dated note: both shipped in `v0.2.0`, Codex with five skills. |
| `docs/architecture.md` | `updated` | The hats section: Copilot's `task` route, the `--agent` extras (`skill`, `sql`) and the `model` argument; the leftover "Copilot hats use too" wording moved out of the Claude mechanics. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `updated` | `CLAUDE.md`'s project line names the hosts and Codex's five skills. No `AGENTS.md`. No Active-specs entry for 007 to compress. |
| `docs/inbox.md` | `updated` | The release-note item closed; a new item asks the next interactive Copilot run to check "Pass no model of your own". |
| `docs/refinement-todo.md` | `updated` | "Copilot hats in parallel" resolved; "Codex's `challenge` route" given its new triggers and the release note's line; "What Copilot's always URL answer saves" notes scope 2 was assumed; "The build's line bound" untouched in substance, since the build did not change. |
| `docs/memory/**` | `updated` | Three learnings: how a Copilot agent is started decides its tools; `task`'s `model` argument; run interactive checks outside a working checkout. |
| `docs/decisions/adr-0005-three-host-packages.md` | `updated` | Its two open questions struck with a dated pointer to the spec's "ADR-0005's checks", which records C2 and the Copilot kill criteria (deviation 12). |
| `docs/decisions/README.md` / ADR index | `no-op` | No ADR was added or superseded, and no Context summary changed; `adr.py check-index` is clean. |
| `PITCH.md`, `CONTRIBUTING.md`, `docs/releases/host-parity.md`, `.github/workflows/release.yml` | `updated` | PITCH names the hosts; CONTRIBUTING records `0.3.0-pre.N`; the release plan gets dated notes for scopes 1 to 3 and `v0.2.0`, its status left for Julien; the release note's install commands cover all three hosts. |
| `skills/challenge/SKILL.md` and the packages | `updated` | The hats route names Copilot's `task`, and leaves out a round number and a model; the Claude and Copilot packages carry it; all five manifests at `0.3.0-pre.1`. |
| `v0.2.0`'s published release note and README | `deferred` | Published before this slice's fixes; the next release carries them. Editing `v0.2.0`'s note by hand is Julien's call (deviation 8). |
| The run tools outside the repository (`analyze.py`, `round_check.py`) | `deferred` | Deviation 9's limits. They live in `<runs>`, not the repository; the trigger is the next slice that reuses them, which fixes them first. |
