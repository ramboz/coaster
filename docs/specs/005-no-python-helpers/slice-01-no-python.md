---
status: DONE
dependencies: []
last_verified: 2026-12-07
frame_review: true
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on
     first use and link the term to docs/memory/glossary.md (or jig's lexicon).
     See docs/workflow.md "Self-defining vocabulary". -->

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 005-01 — coaster without Python

**Goal:** `scout` and `name` do their checks with the host's web tools, and
the two Python helpers and the build's handling of them are gone. The package
ships as a pre-release that runs no code on the user's machine, so no coaster
step asks to run Python, and the release check's item on the helpers closes.

**DoR:**
- ✅ Spec 004 is DONE and on `main` (`4825236`), and CI is green on `65faaf8`.
- ✅ The probes in the spec's Current state settled how each registry shows
  a missing name and what a fetch returns for a long page. Whether the model
  finds the fetch route unprompted is AC 5's to test (spec A6).
- ✅ Julien approved this spec and ADR-0004's decision on 2026-12-07 ("Approve
  as drafted"). ADR-0004 passed its frame critique and was accepted on
  2026-12-07, before any skill text changed.

**Acceptance Criteria:**

1. **`name` fetches the registries.** `skills/name/SKILL.md`'s lookup
   paragraph, for every host, replaces the helper. For each name left after
   the same-space check, `name` fetches the four pages ADR-0004 lists, all
   names in one request where the host fetches through an agent.
   - A registry's 404 reads as free there.
   - A package record reads as taken, with its one-line description.
   - The GitHub column gives `total_count` and the top five repositories by
     stars, marking any whose name matches exactly (ADR-0004).
   - Nothing runs `python3`, `gh` or any other shell command.
   - If a fetch is refused or fails, that column is done by web search, and
     `naming.md` says so. Otherwise it reads "not checked", with the reason
     and the page to open by hand. A name GitHub's rate limit refuses reads
     "not checked" too (spec A2).
   - No column records a result that no tool returned.
2. **`scout` checks the load-bearing sources.** `skills/scout/SKILL.md`'s
   step 3 and the link-check rule in `skills/_shared/evidence.md`, for every
   host, replace the helper.
   - `scout` opens the source of each entry indexed in the dossier's Evidence
     section, in one request where the host fetches through an agent. The
     request asks, for each source, whether the page loaded, the passage on
     the entry's claim quoted word for word from the part read in full, and
     whether the page was cut. Where the fetch offers to read on past the
     cut, it reads on, up to two more reads.
   - The session model judges each quote against its entry and gives one of
     ADR-0004's results: confirmed, changed since the access date, not
     confirmed, not checked, broken or refused. Support that shows only in a
     summary of a cut page counts as not checked. "Changed" is only for a
     figure the page presents as a running count, with both figures
     recorded; a fixed fact that differs is not confirmed.
   - The Evidence section records:
     - the date;
     - how many sources were opened, and the count for each result;
     - each source that is not confirmed, with its result and the quote;
     - that entries which are not indexed were not checked.
   - An entry whose source is not confirmed goes back to `unverified` in its
     lane file and its index line, with the quote kept (spec Decisions,
     Julien's call on approval). Every other result leaves the tag.
   - The refusal rule is AC 1's, with "not run" for "not checked".
3. **The skills say nothing of Python.**
   - The warnings to answer Yes rather than "don't ask again" are gone from
     `scout` and `name`.
   - `skills/challenge/hat-agent.md` no longer tells the hats they "neither
     run a helper".
   - `git grep -n -E 'link_check|name_check|python3|don.t ask again' --
     skills templates` returns nothing.
4. **The package ships no code.**
   - `skills/scout/scripts/` and `skills/name/scripts/` are deleted.
   - The build loses its `HELPERS` map, its path rewrite and its copy of
     `scripts/`, and fails if a source skill has a `scripts/` folder.
     `FORBIDDEN` keeps its `scripts/` and `python3 scripts/` entries, so a
     reference cannot creep back into the package.
   - After the rebuild, `git ls-files hosts/claude` lists no file other than
     Markdown, JSON and `LICENSE`.
   - `scripts/build_host_packages.py --check` and `claude plugin validate
     --strict hosts/claude` exit 0.
   - The pre-release in both `plugin.json` files goes to `0.1.0-pre.13`.
5. **Headless runs show both checks working without Python.** The rebuilt
   package is loaded with `--plugin-dir hosts/claude`, and each run is
   headless in `--permission-mode default`, with fetching allowed. Bash stays
   in the tool list but is not granted, and the record shows the run's tool
   list (spec A4). Each check runs once on Sonnet and once on Opus.
   - **`name`** runs on a copy of coaster's own dossier, with the prompt
     adding two names to check: one that is taken on at least one registry,
     and one made up. Each registry and GitHub cell matches the page, checked
     by hand against the page itself, not against the run's own report.
   - **`scout`'s check** runs on a copy of coaster's own dossier, which
     indexes about 30 entries in its Evidence section, with three faults
     planted in indexed entries:
     - a link changed to a page that does not exist;
     - a qualifier changed, such as "most" to "all";
     - a figure changed that the source does not show changing, such as a
       release date.
     Each run gives the dead link "broken", and the qualifier and the fixed
     figure "not confirmed", each sent back to `unverified`. Every other
     result that is not confirmed is checked by hand against the page, and so
     is a sample of five confirmed ones, each quote included. The record
     lists every result found wrong. A running count that changed since its
     access date is right when reported as changed.
   - The record gives how many sources were opened, how many pages were cut,
     how many ended "not checked", and what each run cost (spec A3).
   - Each log shows that the session found the fetch route without the text
     naming it (spec A6), and shows no Bash call (spec A4). It lists every
     `Agent` call, and none starts a coaster hat (ADR-0003).
   - A wrong result on a planted fault, a quote not on its page, or a "not
     confirmed" whose page says the claim fires ADR-0004's third kill
     criterion. Julien then decides before the docs are updated.
   - The raw logs are kept in `<runs>/005-01/`, and the record is in
     `evidence/slice-01-no-python.md`.
6. **The permission a fetch asks for is recorded.** Julien runs `name` once
   in an interactive session with `--permission-mode default` and a fresh
   profile, answers the first fetch prompt with "don't ask again", and the
   record states what Claude Code asked and what it saved (spec A1). The
   profile is checked afterwards for the saved rule and for the session's
   permission mode (inbox, 2026-12-04). If Julien does not run it, the record
   says so and that the path a fresh user takes is then untested, since every
   AC 5 run allows fetching in advance. The README then states only what
   Claude Code's documentation says about fetch permissions.
7. **The docs say coaster runs no code.**
   - `README.md`'s "What's inside" says the skills check pages with the
     host's web tools and that coaster runs no code. Its permission sentence
     follows AC 6. Its layout block lists `evals/activation/` (inbox,
     2026-12-04). `README.md` is copied into the package, so this rides on
     AC 4's pre-release.
   - `docs/architecture.md`: the tech stack loses its helpers; the "Helpers
     ask for Bash" section becomes one for ADR-0004; the "CLI output" row in
     Module boundaries goes.
   - `docs/product-vision.md`'s runtime line loses its helpers.
   - ADR-0002 is marked superseded with `adr.py supersede 0002 0004`, and the
     decision index is regenerated.
   - `docs/refinement-todo.md`'s entry "The helpers' 'don't ask again'
     exposure" is struck through and resolved by ADR-0004. A new entry,
     "Grounding through a relayed fetch", records that `scout`'s step 1
     grounds entries through the same agent in Claude Code 2.1.337, with a
     trigger: the host giving the session a fetch tool of its own, or a
     check run showing a quote that is not on its page.
   - The release plan's check line on the helpers says the exposure is gone,
     and points here.
   - The comment on CI's Python matrix gives the reason for the 3.9 floor
     that is left: the build script runs on contributors' `python3`.
   - The inbox items on the helpers' wording ("refused or fails") and on
     `name`'s web route are struck through, as done or moot.

### Verification scenario

**Preconditions:** ADR-0004 accepted. A copy of `docs/prospects/coaster/`
for each run, in `<runs>/005-01/`, with AC 5's faults planted in the `scout`
copy. Claude Code 2.1.337 or later, the version recorded.

**Invocation:** `claude -p --plugin-dir hosts/claude --permission-mode
default`, with fetching allowed and no Bash grant, `--output-format
stream-json --verbose`, on each model. AC 6 is Julien's interactive run.

**Preserved behavior:** `scout`'s other steps and `name`'s other sections are
unchanged. `capture`, `challenge` and the three hat agents change only where
`skills/_shared/evidence.md`'s link-check rule is rendered into them, and
`frame` and `handoff` do not change.

**Code revision / dirty-change identity:** the commit holding the rebuilt
`0.1.0-pre.13` package. Round 2 and AC 6 ran `0.1.0-pre.14` (`79cc21c`), and
the slice ships `0.1.0-pre.16`, whose changes after `pre.14` were not run
(deviation log).

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 3, 4 | The searches and file listing come back empty; `--check` and `validate --strict` exit 0; both versions read `0.1.0-pre.13` | Both empty; both exit 0; both versions read `0.1.0-pre.16` | pass, with the version deviation | evidence, AC 3 and AC 4 |
| 2 | 1, 5 | `name`'s cells match the pages, checked by hand, on each model, with Bash offered and not called | Round 2: Sonnet 52 of 52 cells right, 8 GitHub cells "not checked (rate limit)"; Opus 51 of 52, one exact-match mark wrong. Bash called read-only; Sonnet's `python3` call refused | pass, as ruled: Julien accepted the wrong cell and the read-only Bash calls ("Accept all three") | evidence, round 2, `name`; deviation log |
| 3 | 2, 5 | `scout`'s check gives the dead link "broken" and the two other planted faults "not confirmed", and no result checked by hand is wrong, on each model, with Bash offered and not called | Planted faults right on both models in both rounds. Round 2 wrong results: S-06 on Opus, a quote the fetch tool garbled (kill criterion 3), and four judgement calls or "not checked". Bash called read-only | pass, as ruled: S-06 fired kill criterion 3, and Julien chose "Accept and record"; the read-only Bash calls accepted with "Accept all three" | evidence, round 2, `scout`; Julien's second decision; deviation log |
| 4 | 6 | The prompt and the saved rule recorded, or Julien's choice not to run it | One prompt per site; "don't ask again" saved `WebFetch(domain:<site>)` in the project's local settings; mode stayed `default` | pass | evidence, AC 6 |
| 5 | 7 | Each doc in AC 7 updated | Every AC 7 doc updated, `README.md` last, from AC 6 | pass | `git log origin/main..HEAD` |

**DoD:**
- [x] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [x] The package change is a new pre-release, validated with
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
      Notes column receives any load-bearing per-slice invariant
      (it's preserved across regen).
- [x] Primer hygiene per spec 025-01 rule: this slice closes the spec, so
      check `CLAUDE.md` and compress or drop the spec's Active-specs entry.

**Anti-horizontal-phasing check:** after this slice, a user who installs
coaster and runs `name` gets its registry and GitHub lookup, and one who runs
`scout` gets a check of what the load-bearing sources say, with no prompt to
run Python and no Python file in the plugin.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

- **"Link check" became "Source check".** The step now checks what each
  source says, not only that its link loads. `scout`'s step 3 is "Check the
  sources", the dossier template's line is `**Source check:**`, and
  `challenge` and the hat agents say "source check". Older dossiers and
  records keep "link check", as history.
- **AC 5 ran twice (Julien, 2026-12-07, "Tighten and re-run").** Round 1, on
  `0.1.0-pre.13`, fired ADR-0004's third kill criterion: ENB-10 was "not
  confirmed" on both models, and LND-14 on Opus, though both pages say the
  claim. The fetch agent's quotes were cut short or picked the wrong passage,
  and the session model read the gap as absence. Round 2 ran on
  `0.1.0-pre.14`, which changes four things:
  - `scout` asks for one short quote per part of a claim;
  - a part with nothing found gets a second ask before "not confirmed";
  - entries that share a source are judged one by one;
  - a state that has changed counts as a fixed fact that differs.
  The evidence keeps both rounds.
- **Round 2 fired the kill criterion too, through the host (Julien,
  2026-12-07, "Accept and record").** Opus confirmed S-06 on "11 to 77
  skills (median 22)". The paper says "1 to 7 skills (median 2)": Claude
  Code's fetch tool reads each math-markup number twice, and the `web-fetch`
  agent quoted the tool's text faithfully. Every other round-2 result checked
  by hand that was wrong is a judgement call or a "not checked" (evidence,
  round 2). `scout`'s check stays as `0.1.0-pre.14` ships it. The limit is
  recorded under "Grounding through a relayed fetch" in
  `docs/refinement-todo.md`.
- **S-06 is corrected in coaster's own dossier,** which AC 7 does not list.
  The entry was grounded through the same tool on 2026-10-21 and was wrong
  from the start. The wrong figures are struck in `challenge/round-1.md`,
  in skeptic 4's critique and in the dossier's index line, and the right
  ones added, as `LND-03`'s date was corrected in round 1. No reading
  changes: they cite S-06 for shadowing and distinct descriptions, which
  hold.
- **AC 4's pre-release is `0.1.0-pre.16`, not `0.1.0-pre.13`.** The fix
  changed package bytes after `pre.13` was committed, so round 2 ran
  `pre.14`. AC 6 ran `pre.14` too. `README.md`'s permission sentence,
  written from AC 6, made `pre.15`, and the review fixes below made
  `pre.16`. Only `pre.16` is pushed.
- **One of `name`'s cells was wrong in round 2.** Opus marked
  `kivy-garden/tickmarker` as an exact-name match for `tickmark`. AC 5 asks
  every cell to match its page. It is the model's slip, since `name` says to
  mark only a name that is exactly the candidate, and not one of ADR-0004's
  kill criteria. It was in the round-2 report Julien read before choosing
  "Accept and record", but the question put to them was about S-06, so it
  went to them at the review gate. Julien accepted it on 2026-12-07 ("Accept
  all three").
- **`name` fetches a fifth page.** On npm it also fetches
  `registry.npmjs.org/<name>/latest` and takes the description from it. In
  round 1, Sonnet's `plumbbob` cell gave an old version's description,
  because the full record is 171,420 characters and its top-level
  description falls past the 40,000-character cut. ADR-0004's four URLs stay
  as they are, with the full npm record as the existence check, since
  `/latest` gives the same 404 for a free name and for an unpublished one.
  AC 1 names four pages; the extra page adds to them and replaces none. It
  also adds a third npm outcome to AC 1's free and taken: a record that says
  it was unpublished has no `/latest`, and reads "unpublished", with the
  date.
- **Bash was called, read-only.** Spec A4 expected no Bash call. In round 1,
  the runs made seven, all from the main session:
  - five read-only calls (`ls`, `find`, `cat`), which Claude Code ran
    without asking under `--permission-mode default`;
  - two refused: a `sed` writing to the session's scratchpad, and an `ls`
    of folders outside the run's own.
  None ran `python3`, `curl`, `gh` or any other command that fetches or runs
  code, which is what A4 guards against. Round 2 made fourteen: seven ran,
  all read-only, and seven were refused. One refused call was `name` on
  Sonnet running a `join.py` it had written into its scratchpad, to splice
  `naming.md`. That is the model's own habit, as with `frame`'s inline
  `python3 -` edits (inbox, 2026-11-11), and `name` never mentions Python.
  Still, an interactive user would have been asked about it. Left as an
  inbox item, since `name` has no file-tools line like `scout`'s. AC 5's
  "shows no Bash call" is not met. Julien accepted that at the review gate
  on 2026-12-07 ("Accept all three").
- **`scout` has no web-search route when fetching fails.** AC 2 takes AC 1's
  refusal rule, whose first step is to do the lookup by web search. For
  `scout`, a web search returns only snippets, and the check judges quotes
  from the part of a page read in full, so a snippet could never make a
  source more than "not checked". `scout` goes straight to "not run", and
  since the review its text says why. Julien accepted this at the review
  gate on 2026-12-07 ("Accept all three").
- **AC 6 ran in Julien's own profile, not a fresh one.** It used
  `--setting-sources local`, in a folder with no `.claude/`, so the session
  loaded no permission rules. Afterwards the project's `settings.local.json`
  held the four rules, and the user settings held none of them and had not
  changed since 2026-11-12 (evidence, AC 6).
- **The reviews changed `scout`, `README.md`, the build's docstring and
  `CONTRIBUTING.md`, in `0.1.0-pre.16`.** No run used these changes.
  - `scout`'s Output list still said "the link-check result". AC 3's search
    looks for `link_check`, with an underscore, so it passed; the line now
    says "the source-check result", and a search for `link.check` over
    `skills`, `templates` and `hosts` is empty.
  - `scout` reads a source that is a local file with the file tools, at the
    path the entry gives, and calls it broken if it is not there. In round
    2, Sonnet called the `OWN` entries' link broken and Opus found the file
    elsewhere.
  - A site the user declines gives its sources "refused", and only a check
    that can fetch nothing is "not run". `README.md` says the same.
  - Tags go back per entry: an entry judged confirmed keeps its tag beside a
    failed entry on the same source. Lane or round file, not lane file.
  - "Not checked" also covers a cut page where some parts are quoted and
    one has nothing found.
  - The no-workaround rule names `gh` and "even when an error message
    suggests one", as `name`'s does.
  - `CONTRIBUTING.md` says to delete a leftover `scripts/__pycache__/`,
    which the build's new guard refuses. A probe in a scratch copy showed
    the guard firing on one (evidence, AC 3 and AC 4).
- **The runs' folders are `<runs>/005-01/` (round 1) and `<runs>/005-01b/`
  (round 2)**, where AC 5 named only the first.
- **Two doc edits go beyond AC 7's list.** `PITCH.md` said every claim is
  "link-checked", which no longer describes the check. And CI's comment and
  `CONTRIBUTING.md` give the activation-test tools as a second reason for
  the Python 3.9 floor, beside the build script. Both follow from the spec's
  Decisions: Python stays for contributors only.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `skills/**`, `templates/**`, `hosts/claude/**`, `.claude-plugin/plugin.json` | `updated` | AC 1 to AC 4, round 2's tightening, then the reviews' fixes to `scout` in `0.1.0-pre.16` (deviation log). `--check` and `validate --strict` exit 0. |
| `scripts/build_host_packages.py` | `updated` | AC 4: no `HELPERS`, no `scripts/` copy, and a failure on a source `scripts/` folder, shown firing by a probe in a scratch copy. |
| `README.md` | `updated` | "What's inside" says coaster runs no code, and its permission sentence and what declining a site does follow AC 6. The layout block lists `evals/activation/`. |
| `PITCH.md` | `updated` | "every claim is sourced, dated and link-checked" no longer describes the check, which reads the load-bearing sources rather than loading every link. It now says so. |
| `docs/product-vision.md` | `updated` | The runtime line loses its helpers. |
| `docs/architecture.md` | `updated` | Tech stack, layout, external services, and "Checks use web tools" in place of "Helpers ask for Bash". The "helpers" module row and the "CLI output" contract row go. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | `no-op` | `CLAUDE.md`'s Active specs lists only the worked example, so closing spec 005 removes nothing. There is no `AGENTS.md`. |
| `docs/decisions/adr-0002-*.md`, `adr-0004-*.md`, `README.md`, `reviews/adr-0004-frame-critique.md` | `updated` | ADR-0004 and its frame-critique record were written when the spec was drafted, before the slice. In the slice: `adr.py supersede 0002 0004`, then `index`; `check-index` is clean. ADR-0002's Status line was put in canonical form first, with no words changed. |
| `docs/refinement-todo.md` | `updated` | The helpers' exposure is resolved by ADR-0004. "Grounding through a relayed fetch" is added, and its trigger met in round 2 (S-06), recorded as a known limit on Julien's call. "Nothing to install or run" gains a dated line. |
| `docs/releases/claude-code-first-release.md` | `updated` | The helpers' check line says the exposure is gone, from `0.1.0-pre.16`, and that `pre.16`'s `scout` rules from the reviews have not run yet. Scope 2's "with the helpers working from the plugin" stays: it records what spec 002 met. |
| `.github/workflows/ci.yml`, `CONTRIBUTING.md` | `updated` | The 3.9 floor's reason is the build script and the activation-test tools. `CONTRIBUTING.md` also says to delete a leftover `scripts/__pycache__/`, which the build's guard refuses. |
| `docs/inbox.md` | `updated` | Three items struck as done or moot. The 2026-12-04 item on fresh profiles stays, since its advice still applies, with a dated note that its example, the helpers' exposure, is gone and that AC 6 followed it. Added: `name`'s file tools; `scout`'s "all in one request", the check's cost and two optional nits from the craft re-check; `name`'s GitHub retry. |
| `docs/decisions/lightweight-decisions.md` | `no-op` | ADR-0004 lists four URLs and one quote a source, where `name` fetches five and `scout` asks for a quote per part. The ADR is immutable and its decision unchanged; `docs/architecture.md` and the deviation log carry the mechanics as shipped. |
| `docs/memory/**` | `updated` | Four learnings: the fetch tool reads math-markup numbers twice; a fetch prompt's "don't ask again" saves one site's rule; read-only Bash runs without a prompt in default mode; npm's current description is in `/latest`. The `python3` learning gains a line that coaster has no helpers since ADR-0004. No new term. |
| `docs/prospects/coaster/**` | `updated` | S-06's wrong figures struck and the right ones added (deviation log). `handoff.md`, `naming.md` and the dossier's "Link check, 2026-10-21" line describe the helpers as they were then, and stay. |
| `docs/dogfood/**` | `no-op` | Dated records of runs with the helpers. |
| `evals/activation/*/scaffold.sh` | `no-op` | Their dossiers still say "**Link check:**". They are spec 004's fixtures, as its runs used them, and the label does not bear on which skill a prompt picks. |
| `docs/specs/005-no-python-helpers/spec.md` | `updated` | A1 to A6 marked with what the runs showed; the Deferred table's grounding row gains the round-2 result. This is the spec's only slice, so it rolls up to DONE with it. |
| `evidence/slice-01-no-python.md`, `reviews/slice-01-*.md` | `updated` | Both rounds, Julien's three calls, AC 6, and the review verdicts. The frame-critique record is from the spec's drafting. |
| `docs/specs/README.md` | `updated` | Regenerated by `workflow.py status-board` at each transition. |
