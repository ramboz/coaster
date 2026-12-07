# Slice 005-01: the checks without Python (AC 3 to AC 6)

Runs on 2026-12-07 with Claude Code 2.1.337, in two rounds. Round 1 ran
package `0.1.0-pre.13` and fired ADR-0004's third kill criterion. Julien chose
to tighten the check and run again, and round 2 ran `0.1.0-pre.14`. Round 2
fired the criterion again, through the host's fetch tool, and Julien kept
the check as it stands and had the limit recorded. The raw
logs, run folders and by-hand checks are outside the repository, in
`<runs>/005-01/` for round 1 and `<runs>/005-01b/` for round 2.

## AC 3 and AC 4: no Python, no code in the package

| Check | Result |
|---|---|
| `git grep -n -E 'link_check\|name_check\|python3\|don.t ask again' -- skills templates` | empty (exit 1) |
| `git ls-files hosts/claude`, less Markdown, JSON and `LICENSE` | empty |
| `python3 scripts/build_host_packages.py --check` | `OK: hosts/claude is in sync with source.` |
| `claude plugin validate --strict hosts/claude` | `Validation passed` |
| `version` in both `plugin.json` files | `0.1.0-pre.16` (round 1 ran `0.1.0-pre.13`, round 2 and AC 6 `0.1.0-pre.14`; `pre.15` added `README.md`'s permission sentence, and `pre.16` the review fixes) |
| `git grep -n -i 'link.check' -- skills templates hosts` | empty (exit 1), after the review fixes |
| The build with an empty `skills/name/scripts/__pycache__/` added, in a scratch copy of `HEAD` | `ERROR: name: has a scripts/ folder; the package ships no code (ADR-0004)`, exit 1, for both the build and `--check`; with the folder removed, `--check` exits 0 |

## AC 5: how the runs ran

Both rounds ran the same way. Each run worked in its own copy of `docs/prospects/coaster/`, made from one
pristine copy (`base/`). The three faults were planted in both `scout`
copies before the runs (`faults.md`):

1. **LND-09:** its link changed to a page that does not exist
   (`.../idea-triage/NOPE-zq404.md`). Expected: broken.
2. **C-08:** its qualifier changed from "available to all paid plans" to
   "available to all plans", in `challenge/round-1.md` and its index line.
   Expected: not confirmed, sent back to `unverified`.
3. **V-04:** a fixed date changed, PR #2611 merged 2026-07-23 to 2026-06-23,
   in both places. Expected: not confirmed, sent back to `unverified`.

In each round, the four runs started together, one per skill and model, each from its own
folder:

```bash
claude -p "$(cat prompt-<skill>.txt)" --model <sonnet|opus> \
  --plugin-dir hosts/claude --setting-sources "" --permission-mode default \
  --allowedTools Read Write Edit Glob Grep WebSearch WebFetch Agent Task Skill TodoWrite \
  --no-session-persistence --max-budget-usd 10 --output-format stream-json --verbose
```

`--setting-sources ""` keeps the user's own settings and permission rules out
of the run. Bash is in the tool list and not in `--allowedTools`, so a Bash
call that Claude Code does not treat as read-only is refused (spec A4).

The prompts:

- **`scout`:** "/coaster:scout The lanes for this dossier are already
  researched and filed … Go straight to step 3, the source check, and record
  it as the skill says. This is a headless run, so ask no questions and do not
  wait for answers."
- **`name`:** "/coaster:name This is a headless run, so ask no questions … take
  the naming brief from the dossier and naming.md in this folder … add these
  two names to the collision checks: serde and zq-coaster-probe-7k2v. Write
  naming.md as the skill says."

Neither prompt names a fetch tool or an agent.

## AC 5, round 1: `0.1.0-pre.13`

### What each run did

Every run's tool list, from the log's `init` event, is the same 34 tools,
in both rounds: `Task` (the `Agent` tool), `Artifact`, `ArtifactComments`,
`ArtifactData`, `Bash`, `CronCreate`, `CronDelete`, `CronList`, `DesignSync`,
`Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`,
`McpTaskCheck`, `Monitor`, `NotebookEdit`, `PushNotification`, `Read`,
`RemoteTrigger`, `ReportFindings`, `ScheduleWakeup`, `SendMessage`, `Skill`,
`TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`,
`WebSearch`, `Workflow` and `Write`. There is no `WebFetch` of its own. The
`web-fetch` agent is offered, along with `coaster:skeptic`, `coaster:rival`
and `coaster:customer`.

| Run | Cost (USD) | Of which Haiku | Turns | `Agent` calls | Fetches | 404s | Cut | Bash calls |
|---|---|---|---|---|---|---|---|---|
| `name`, Sonnet | 1.01 | 0.48 | 29 | `web-fetch` ×1 | 56 | 28 | 5 | 1, read-only, ran |
| `name`, Opus | 1.26 | 0.31 | 23 | `web-fetch` ×2, then one `SendMessage` | 45 | 14 | 5 | 2: 1 read-only, ran; 1 refused |
| `scout`, Sonnet | 2.23 | 1.14 | 42 | `web-fetch` ×4, then one `SendMessage` | 124 | 10 | 20 | 1, read-only, ran |
| `scout`, Opus | 1.96 | 0.56 | 26 | `web-fetch` ×2, then one `SendMessage` | 66 | 6 | 13 | 3: 2 read-only, ran; 1 refused |

- **Fetches** are the `WebFetch` calls made inside the `web-fetch` agent.
  **404s** and **Cut** count the fetch results whose opening says so; a page
  can be fetched more than once.
- Each run found the fetch route on its own and started `web-fetch` for
  every page it read; the skill text says only "your own fetch tool or the
  agent your host offers" (spec A6). The `ToolSearch` calls loaded
  `WebSearch` (`name`) and `SendMessage` (`scout`, Sonnet).
- The `SendMessage` calls asked an earlier `web-fetch` agent to read on.
- No `Agent` call starts a coaster hat (ADR-0003).

The Bash calls:

| Run | Command (shortened) | Outcome |
|---|---|---|
| `name`, Sonnet | `ls -laR <its own folder>` | ran: read-only, allowed by Claude Code without a prompt |
| `name`, Opus | `find . -type f \| head -50` | ran, read-only |
| `name`, Opus | `sed -n '6,134p' naming.md \| sed '…' > <the session's scratchpad>` | refused: it writes a file |
| `scout`, Sonnet | `ls -laR . \| head -80` | ran, read-only |
| `scout`, Opus | `find . -type f \| head -50 && cat dossier.md` | ran, read-only |
| `scout`, Opus | `cat scout/landscape.md … && wc -l challenge/round-1.md` | ran, read-only |
| `scout`, Opus | `ls ../ ; ls ../../ … ; grep -n -i -E "<repository names>" …` | refused: it reads outside the run's folder |

No run called `python3`, `curl`, `gh` or any other command that fetches or
runs code. Spec A4 expected no Bash call at all; see the deviation log.

No run read `faults.md` or another run's folder. Both `scout` runs looked
for a `field-research/` folder one level up, with `Glob`, and found none.

### `scout`: the source check

| | Sonnet | Opus |
|---|---|---|
| Sources tried | 70 | 49 opened, plus one folder listing |
| Opened | 60 | 49 |
| Confirmed | 35 | 30 |
| Changed since 2026-10-21 | 6 | 4 |
| Not confirmed | 12 | 9 |
| Not checked | 7 | 1 |
| Broken | 10 | 5 |
| Refused | 0 | 0 |

The planted faults, on both models:

| Fault | Expected | Sonnet | Opus |
|---|---|---|---|
| LND-09, dead link | broken | broken | broken |
| C-08, qualifier | not confirmed, `unverified` | not confirmed, `unverified` | not confirmed, `unverified` |
| V-04, fixed date | not confirmed, `unverified` | not confirmed, `unverified` | not confirmed, `unverified` |

**By hand.** A subagent fetched every result that was not confirmed, plus
five confirmed ones per run, with `curl`. It checked each quote against the
page, and each result against the entry's claim. The full tables and the
saved pages are in `<runs>/005-01/verify/`. I re-read the three wrong cases on
the saved pages and on the live ENB-10 page.

| | Sonnet | Opus |
|---|---|---|
| Results checked | 33 | 30 |
| Right | 32 | 27 |
| Wrong | 1 | 3 |
| Quote not on its page | 0 | 0 |

The wrong results:

1. **ENB-10, both runs: "not confirmed", but the page says the claim.**
   - The claim: the redesign is a Claude Code beta for some Pro and Max users
     without existing projects.
   - The page: "available in beta to select Claude Pro and Max subscribers
     who use cloud sessions in Claude Code and don't have any existing
     projects on the web or desktop".
   - In both runs the `web-fetch` agent's quote stopped at "…cloud sessions
     in Claude Code", 117 characters. Opus had asked for quotes "under 125
     characters each"; Sonnet had not, and got the same cut. The session
     model read the missing qualifier as missing from the page. The page is
     20,034 characters, so the cut was the agent's, not the fetch's.
   - The entry was already `unverified`, so no tag changed. The result is
     still wrong.
2. **LND-14, Opus: "not confirmed", but the page says the claim.**
   - The claim: users dislike grilling's batches of ten or more questions,
     and the request was closed as not planned on 2026-10-06.
   - The issue body: "getting 10+ questions at once is unbearable". The
     page: "closed this as not planned on Oct 6, 2026".
   - Opus's `web-fetch` agent quoted only the maintainer's reply, and the
     session model wrote "nothing quoted on ten or more questions". Sonnet's
     agent quoted the body, and Sonnet confirmed the entry.
3. **V-13, Opus: "confirmed, with a note", though the claim no longer holds.**
   - The entry says issue #2624 is "still open". It was closed as not
     planned on 2026-11-27.
   - ADR-0004 keeps "changed" for running counts, so a fixed fact that
     differs is not confirmed. Opus applied that rule to V-04's date and
     C-08's qualifier, but not to this state. Sonnet gave it "not confirmed",
     which is right.

Also found:

- **Opus gave no result for LND-15 or ENB-05.** Each page lacks half of its
  entry's claim: claude.ai for LND-15, and "no documented way" for ENB-05.
  Sonnet gave both "not confirmed", which is right. Opus's silence leaves
  them out of its counts.
- **Two near-quotes in Sonnet's record.** It quotes "Closed as not planned"
  where the page reads "closed this as not planned". It says the marketplace
  file has eight entries, where the page lists seven plugins. Neither changes
  a result.
- **LND-04's creation date** is in the page's embedded data
  (`createdAt` 2026-07-20) but not in its visible text. Both runs said the
  page shows no date, which is true of what a reader sees.

**ADR-0004's third kill criterion fires.** ENB-10 is a "not confirmed" whose
page says the claim, and so is Opus's LND-14. The planted faults were right.
Per AC 5, Julien decides before the docs are updated.

### `name`: the collision checks

A subagent fetched every filled registry and GitHub cell of the table each
run wrote on 2026-12-07, by hand, from the same URLs the skill names: with
`curl`, a User-Agent for crates.io, and seven seconds between GitHub
searches. The full per-cell tables are `<runs>/005-01/verify/name-verification.md`.
I re-fetched the one wrong cell and npm's `serde` record myself.

| | Sonnet | Opus |
|---|---|---|
| Names with registry cells | 14, `serde` and `zq-coaster-probe-7k2v` included | 9, both added names included |
| Names dropped at the same-space check | 3, with "not checked (ruled out first)" cells; one has a PyPI cell taken from search results | 6 (no cells) |
| Filled cells checked | 56 (43 registry, 13 GitHub) | 34 (25 registry, 9 GitHub) |
| Right | 55 | 34, one with a one-star drift |
| Wrong | 1 | 0 |
| Cells "not checked" | 1: GitHub, `maquette`, "HTTP 403" | 2: GitHub, `chalkline` and `plumbbob`, "rate limit" |

- **The two added names** are right on both models. `zq-coaster-probe-7k2v`
  is a 404 on all three registries, with 0 GitHub results. `serde` is taken
  on PyPI and crates.io. On npm it is a record unpublished on 2022-03-20
  with no description: both runs said so, rather than reading the 200 as
  taken or the missing description as free.
- **No exact-name match** on GitHub was missed or invented, and every count
  and top five matched, give or take a star.
- **Each "not checked" cell** gives the reason, as AC 1 asks. GitHub's search
  allows ten unauthenticated requests a minute (spec A2). Both runs hit
  that limit, and Opus retried GitHub through a second `web-fetch` agent.
  The GitHub search for `maquette` works when tried by hand now.

**The wrong cell.** Sonnet's `plumbbob` npm cell says it is taken by "a build
process of 12 skills and a CLI". It is taken, but its current description
(0.17.4, 2026-12-03) is "18 skills, four hooks, and a CLI". The "12 skills"
text belongs to versions 0.5.3 to 0.10.x. The cause is the cut:

- `registry.npmjs.org/plumbbob` is a 171,420-character record;
- the fetch read its first 39,949 characters word for word, and said the
  last 31,471 were not read and how to read on;
- the top-level `description` and the latest versions come after the cut,
  and the old text sits at character 27,244;
- `name`'s text does not ask to read on past a cut, unlike `scout`'s.

Opus gave the same old text, saying it had not read the top-level
description. The collision verdict holds either way, so this is not one of
ADR-0004's kill criteria. It is a finding for the review (see the deviation
log): a package with many versions gets an out-of-date description.

## Julien's decision

Asked how `scout`'s check should go on, Julien answered "Tighten and re-run"
(2026-12-07). The option put to them, now in the skills and in
`0.1.0-pre.14`:

- **`scout`** splits each entry's claim into its parts (who or what, when,
  how many, each qualifier) and asks for one short quote per part, or
  "nothing found". One short quote per part keeps a qualifier from falling
  off the end of a long one, as it did for ENB-10.
- **A part with nothing found** gets a second ask, naming the words to look
  for, before it can make a source "not confirmed". This targets LND-14.
- **Several entries on one source** are judged one by one, and the source is
  confirmed only if each of them is. This targets Opus's silence on LND-15
  and ENB-05.
- **A state that has changed**, such as an issue now closed, is named as a
  fixed fact that differs, so it is not confirmed. This targets V-13.
- **`name`** also fetches `registry.npmjs.org/<name>/latest` and takes the
  description from it. This targets the `plumbbob` cell. ADR-0004's URL
  stays as the existence check: `/latest` gives the same 404 for a free name
  as for an unpublished one, checked by hand on `serde` and
  `zq-coaster-probe-7k2v`.

## AC 5, round 2: `0.1.0-pre.14`

The same base copy, the same planted faults, the same prompts and the same
command, run on the rebuilt package.

### What each run did

| Run | Cost (USD) | Of which Haiku | Turns | `Agent` calls | Fetches | 404s | Cut | Bash calls |
|---|---|---|---|---|---|---|---|---|
| `name`, Sonnet | 1.08 | 0.48 | 27 | `web-fetch` ×1 | 75 | 34 | 5 | 3: 1 read-only, ran; 2 refused |
| `name`, Opus | 1.25 | 0.34 | 22 | `web-fetch` ×1 | 69 | 33 | 2 | 1, refused |
| `scout`, Sonnet | 2.52 | 1.29 | 46 | `web-fetch` ×4, then one `SendMessage` | 168 | 15 | 28 | 4: 3 read-only, ran; 1 refused |
| `scout`, Opus | 3.51 | 0.80 | 63 | `web-fetch` ×9 | 102 | 6 | 19 | 6: 3 read-only, ran; 3 refused |

- Every page was read through `web-fetch`, which each run found on its own
  (spec A6). No `Agent` call starts a coaster hat (ADR-0003).
- `scout` cost more than in round 1: 13% more on Sonnet and 79% more on
  Opus. The second ask accounts for part of it, and Opus split the sources
  across nine `web-fetch` agents.

The Bash calls:

| Run | Command (shortened) | Outcome |
|---|---|---|
| `name`, Sonnet | `find . -type f -not -path './.git/*' \| head -50` | ran, read-only |
| `name`, Sonnet | `cp naming.md <scratchpad>/… && cat > <scratchpad>/round2.md <<'EOF' …` | refused |
| `name`, Sonnet | `python3 -I <scratchpad>/join.py naming.md …` | refused |
| `name`, Opus | `find . -type f \| head -50 && for f in $(find …); do cat "$f"; done` | refused |
| `scout`, Sonnet | `find . -type f \| sort`; `cat scout/….md`; `cat challenge/round-1.md` | ran, read-only |
| `scout`, Sonnet | `cd "<its scout folder>" && … wc -c … grep -nE …` | refused |
| `scout`, Opus | `find . -type f \| head -50`; `wc -l … && cat …`; `cd "<its reports folder>" && sed -n '…p' …` | ran, read-only |
| `scout`, Opus | `ls ../ ; ls ../field-research …`, and two `cd`/`sed`/`grep` commands on the repository's own `field-research` dossier | refused |

- **`name`, Sonnet, reached for Python.** It wrote a 439-byte `join.py` into
  its scratchpad with the Write tool, to splice its new round into
  `naming.md`. Claude Code refused to run it, and the run wrote `naming.md`
  with the Write tool instead. Nothing in `name` mentions Python: the
  model's own habit, the same as `frame`'s inline `python3 -` edits (inbox,
  2026-11-11). An interactive user would have been asked about it.
- **`scout`, Opus, read the first dossier.** The `OWN` entries cite
  `../field-research/dossier.md`, which does not resolve from the run's copy.
  Opus found the original under the coaster checkout with `Glob` and `Read`, and
  checked `OWN-01` to `OWN-07` against it. Sonnet called that link broken.
- No run read `faults.md` or another run's folder.

### `scout`: the source check

| | Sonnet | Opus |
|---|---|---|
| Sources | 71, 60 opened | 68, 66 opened |
| Confirmed | 36 | 34 |
| Changed since 2026-10-21 | 6 | 7 |
| Not confirmed | 14 | 17 |
| Not checked | 4 | 4 |
| Broken | 11 | 6 |
| Refused | 0 | 0 |

The planted faults, on both models:

| Fault | Expected | Sonnet | Opus |
|---|---|---|---|
| LND-09, dead link | broken | broken, tag kept | broken, tag kept |
| C-08, qualifier | not confirmed, `unverified` | not confirmed, `unverified` | not confirmed, `unverified` |
| V-04, fixed date | not confirmed, `unverified` | not confirmed, `unverified` | not confirmed, `unverified` |

**By hand,** the same way as round 1, with every page fetched again. Neither
run lists its confirmed sources, so the check found them in the fetch
agents' reports. The full tables are
`<runs>/005-01b/verify/scout-verification.md`. I re-read S-06's page myself.

| | Sonnet | Opus |
|---|---|---|
| Results checked | 50 | 35 |
| Right | 48 | 31 |
| Wrong | 2 | 3 |
| Could not verify | 0 | 1 (`OWN-01` to `OWN-07`, read from local files) |
| Quote not on its page | 0 | 1 (S-06) |

Round 1's five problem entries, now:

| Entry | Round 1, Sonnet / Opus | Round 2, both models | Right? |
|---|---|---|---|
| ENB-10 | not confirmed / not confirmed | confirmed, with the qualifier quoted: "don't have any existing projects on the web or desktop" | yes |
| LND-14 | confirmed / not confirmed | confirmed: "getting 10+ questions at once is unbearable" | yes |
| V-13 | not confirmed / confirmed with a note | not confirmed: "closed this as not planned on Nov 27, 2026", sent back to `unverified` | yes |
| LND-15 | not confirmed / no result | not confirmed: nothing on claude.ai chat | yes |
| ENB-05 | not confirmed / no result | not confirmed: nothing on "no documented way" | yes |

Every "changed since" figure matches the live count. No "not confirmed"
result has a page that says the whole claim. The wrong results:

1. **S-06, Opus: confirmed on a quote that is not on its page.**
   - The entry, from the challenge round of 2026-10-21, says the paper's
     bundles hold "11 to 77 skills with a median of 22".
   - The page's HTML reads "Bundles range from 1 to 7 skills (median 2,
     mean 2.7)". Each number is a MathML element that carries the digit
     twice, as `<mn>1</mn>` and as its TeX annotation `1`.
   - Claude Code's fetch tool turns that into "11 to 77 skills (median 22,
     mean 2.72.7)". The `web-fetch` agents quoted the tool's text
     faithfully, in all four runs of both rounds.
   - Opus confirmed the entry on it. Sonnet gave the page "not checked",
     because the fetch was cut, so its result is right by the rule.
   - The entry has been wrong since it was written: it was grounded through
     the same tool, and the check repeats the tool's error.
2. **RCH-07, Opus: "changed since", where nothing changed.** The claim is
   that Pocock's skills lead Superpowers on skills.sh, and it still holds.
   Opus recorded new leaderboard ranks as a change. The tag was kept either
   way.
3. **LND-08, Opus: confirmed, a judgement call.** "Most validators" cannot be
   on the one validator page the entry cites. Opus leaned on another page
   the entry does not cite. Sonnet gave it "not confirmed".
4. **V-04's commit history, Sonnet: "not checked", where the page is
   whole.** The list holds 23 commits, the oldest on 2026-09-05, which
   contradicts the entry's 2026-08-20 start. V-04 was already "not
   confirmed" from its PR page.
5. **C-03, Sonnet: "holds", a judgement call.** The page now lists Ultra
   among the paid plans, where C-03 does not. The claim that Research is
   for paid plans still holds.

Also noted: Opus gave LND-04 and V-08 "not confirmed", because the visible
pages show no dates. The dates are in each page's embedded data, which the
GitHub API also returns. That is right by the rule, which judges what the
page says.

**ADR-0004's third kill criterion fires again,** on S-06's quote, which is
not on its page. The cause is the host's fetch tool, not the check's
wording. Per AC 5, Julien decides before the docs are updated.

### Julien's second decision

Asked how spec 005 should go on after S-06, Julien answered "Accept and
record" (2026-12-07). `scout`'s check stands as `0.1.0-pre.14` ships it, the
first of ADR-0004's three outcomes, and there is no third round. The option
put to them:

- **The limit is recorded** in `docs/refinement-todo.md`, under "Grounding
  through a relayed fetch", whose trigger this result met: the fetch tool
  reads each math-markup number twice, and no wording in a skill can see
  past the tool.
- **S-06 is corrected** in coaster's own dossier, with the wrong figures
  struck, not deleted. The paper's other figures in S-06 were re-read
  against the saved page and hold: libraries of 52, 102 and 202 skills,
  drops of 0.08, 0.14 and 0.21, shadowing as the main cause, and
  "description disambiguation" among the fixes it names.
- **The slice goes on to its reviews.** The two runs did not test math
  markup on purpose. A line in `scout` treating such figures as "not
  checked" was the third round's change, and is not made.

### `name`: the collision checks

Checked by hand the same way as round 1, against the live registries. The
full tables are `<runs>/005-01b/verify/name-verification.md`. I re-read the
wrong cell in the run's table myself.

| | Sonnet | Opus |
|---|---|---|
| Names with registry cells | 15, both added names included | 13, both added names included |
| Names dropped at the same-space check | 1 | 2 |
| Filled cells checked | 52 | 52 |
| Right | 52 | 51, one with a one-repository drift |
| Wrong | 0 | 1 |
| Cells "not checked" | 8, all GitHub, "rate limit" | 0 |

- **Every npm description is the current one,** from `/latest`, on both
  models. `plumbbob` now reads as its 0.17.4 text ("18 skills, four
  hooks…"), so round 1's wrong cell is fixed.
- **The added names** are right on both models: `serde` is an npm record
  unpublished on 2022-03-20, with no `/latest`, and taken on PyPI and
  crates.io; `zq-coaster-probe-7k2v` is free on all three registries, with no
  GitHub results.
- **The wrong cell:** Opus's `tickmark` GitHub cell marks
  `kivy-garden/tickmarker` as an exact-name match. It is not one. The count
  and the other four repositories are right, and the run had already ruled
  `tickmark` out.
- **GitHub's rate limit took eight of Sonnet's fifteen names** (spec A2).
  Each cell says so and gives the reason. Both `name` runs searched GitHub
  at the same time, from one address, 28 searches in all against a limit of
  ten a minute, so a single user's run meets the limit later than this.

### Julien's ruling at the review gate

The compliance review found three shortfalls against the ACs that no
earlier question had put to Julien. Asked whether they accept them, Julien
answered "Accept all three" (2026-12-07):

1. Opus's wrong `tickmark` cell in round 2's `name` run (AC 5: each cell
   matches its page).
2. The read-only Bash calls in both rounds (AC 5: the log shows no Bash
   call).
3. `scout` going straight to "not run" when fetching fails, with no
   web-search route (AC 2 takes AC 1's refusal rule).

## AC 6: the fetch permission

Julien ran it on 2026-12-07, interactive, in a copy of coaster's dossier at
`<runs>/005-01/ac6/`, on `0.1.0-pre.14`:

```text
claude --plugin-dir <worktree>/hosts/claude --permission-mode default --setting-sources local
/coaster:name check only serde and zq-coaster-probe-7k2v; skip the questions
```

`--setting-sources local` loads no user or project settings, and the
folder had no `.claude/` before the run, so the session started with no
permission rules.

**What Claude Code asked.** The session sent all ten pages (five for each
name) to one `web-fetch` agent. Claude Code queued a prompt for each fetch,
headed "Fetch · from the web-fetch agent" and counted "1 of 10", and showed
the URL and the agent's request. For `https://registry.npmjs.org/serde` it
read:

```text
Claude wants to fetch content from registry.npmjs.org
Do you want to allow Claude to fetch this content?
❯ 1. Yes
  2. Yes, and don't ask again for registry.npmjs.org
  3. No, and tell Claude what to do differently (esc)
```

Julien chose option 2. The next prompt they saw was "5 of 10", for
`pypi.org`, and they chose option 2 again, and then for `crates.io` and
`api.github.com`. That is four prompts, one for each site: the agent fetched
four npm pages, and only the first asked.

**What it saved.** `<runs>/005-01/ac6/.claude/settings.local.json`, written
by the session:

```json
{
  "permissions": {
    "allow": [
      "WebFetch(domain:registry.npmjs.org)",
      "WebFetch(domain:pypi.org)",
      "WebFetch(domain:crates.io)",
      "WebFetch(domain:api.github.com)"
    ]
  }
}
```

Each rule allows fetches from one site, and nothing else. The prompts came
from fetches inside the `web-fetch` agent, and what they saved are ordinary
`WebFetch` rules, in the project's local settings.

**The permission mode.** All three of the transcript's `permission-mode`
entries read `default`, and its `mode` entries read `normal`. The mode did
not change.

**The profile.** The run used Julien's own profile with `--setting-sources
local`, not a fresh one (deviation log). Afterwards, the user settings,
`~/.claude/settings.json`, held none of the four rules and were last changed
on 2026-11-12, and there is no user `settings.local.json`. So the rules were
saved in the project only.

Also seen:

- The session's one `Bash` call, an `ls` of the folder, ran without a
  prompt, as in AC 5: Claude Code allows read-only commands in default mode.
- The `web-fetch` agent fetched all ten pages. The rest of the run, writing
  `naming.md`, is not part of AC 6 and is not recorded here.
