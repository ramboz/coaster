---
status: IN_PROGRESS
skill:
use_cases: [UC-2, UC-6]
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on first use and link the term to docs/memory/glossary.md (or jig's lexicon). See docs/workflow.md "Self-defining vocabulary". -->

# Spec 005: No Python helpers

> Reserved on 2026-12-07 as a local provisional number with `workflow.py new
> --no-push`, as specs 002 and 004 were, so that pushing the reservation to
> the public `main` stays Julien's call. Serves the release check "The
> helpers' 'don't ask again' exposure is reviewed again" in the
> [Claude Code first release](../../releases/claude-code-first-release.md),
> by removing the exposure rather than reviewing it.

## Overview

coaster is Markdown skills, but `scout` and `name` each ship a
standard-library Python helper that runs in Claude Code only. `scout`'s
`link_check.py` requests every URL in the dossier, and `name`'s
`name_check.py` looks candidate names up on npm, PyPI, crates.io and GitHub.
[ADR-0002](../../decisions/adr-0002-helpers-ask-for-bash.md) has them ask for
Bash like any other command. Answering "don't ask again" to one saves
`Bash(python3 *)`, which lets any Python command run in the project without a
prompt. So the README and both skills warn against it, and the release plan
reviews the exposure again before `v0.1.0`.

On 2026-12-07 Julien asked why coaster needs Python at all, given a lean,
skill-only pack. Both skills already have a route without the helper, in chat
and in Claude Code when the helper is refused. This spec makes that route the
only one, in both hosts, and removes the helpers, so coaster ships no code
that users run. `name` keeps exact answers by fetching the registries' own
pages. `scout` checks the sources behind the dossier's load-bearing entries,
and what each says about its entry's claim, instead of requesting every URL.
[ADR-0004](../../decisions/adr-0004-checks-use-web-tools.md) records the
decision.

### Current state (verified 2026-12-07)

- The package ships two code files: `git ls-files hosts/claude` lists no file
  other than Markdown, JSON, `LICENSE`, `skills/name/scripts/name_check.py`
  and `skills/scout/scripts/link_check.py`.
- `link_check.py` (77 lines) scans every Markdown file under a dossier folder,
  requests each unique URL with HEAD and then GET, and prints the ones that
  are broken or refuse automated requests. Its docstring says a resolving link
  "is not proof that the page says what the entry claims".
- `name_check.py` (73 lines) fetches `registry.npmjs.org/<name>`,
  `pypi.org/pypi/<name>/json` and `crates.io/api/v1/crates/<name>`, and runs
  GitHub's repository search, `search/repositories?q=<name>+in:name`, through
  the `gh` CLI. Without `gh`, that column reads "not checked".
- The search `git grep -n -E 'link_check|name_check|python3 scripts/'` over
  the tree finds the helpers' source references in `skills/scout/SKILL.md`
  step 3, in `skills/name/SKILL.md`'s lookup paragraph, in
  `skills/_shared/evidence.md`'s link-check rule, which the build also renders
  into the three hat agents, and in the build's `HELPERS` map and path rewrite
  (`scripts/build_host_packages.py`, lines 46 to 48 and 79 to 85). The build
  also copies each skill's `scripts/` folder (lines 141 to 144), and
  `skills/challenge/hat-agent.md` tells the hats they "neither run a helper".
  The docs that mention the helpers are listed under the slice's AC 7.
- Both skills already have a route without the helper. `scout`: "In chat,
  open the sources behind the load-bearing claims", and in Claude Code the
  same when the helper is refused or fails and web tools are allowed. `name`:
  "In chat, use web search", with the same fallback. Load-bearing entries are
  those with an index line in the dossier's Evidence section (`scout` step 2).
- coaster's own dossier, `docs/prospects/coaster/`, cites 215 unique URLs on
  23 hosts across 13 Markdown files.
- **The probes, on Claude Code 2.1.337, 2026-12-07.** Headless, with
  `--setting-sources ""`, `--permission-mode default`, fetching allowed and
  Bash disallowed. The raw logs are in `<runs>/005-probes/`.
  - The main session, on Sonnet and on Opus, lists `WebSearch` but no
    `WebFetch` tool, and lists a built-in `web-fetch` agent. Told to use
    `WebFetch` only, Sonnet fetched nothing and said it had no such tool.
  - Told to fetch eight pages with `WebFetch` or, lacking it, by starting the
    `web-fetch` agent once with all eight, each model started the agent once.
    The routing was instructed, not chosen. The agent ran on Haiku in both
    runs, whatever the session model, and made one `WebFetch` call per page.
    The run cost $0.11 on Sonnet and $0.20 on Opus.
  - npm, PyPI and crates.io answered a made-up name with HTTP 404, reported as
    "The server returned HTTP 404 Not Found.", and a real one (`react`,
    `requests`, `serde`) with its package record and description. GitHub's
    search returned HTTP 200 for both, with `total_count: 0` for the made-up
    name. The 404 message also suggests "an authenticated tool (e.g. `gh` for
    GitHub ...) instead of WebFetch".
  - Long pages are cut: the agent gets the first 40,000 characters word for
    word, then a model-written summary of the rest.
    `registry.npmjs.org/react` was 7.2 million characters, and GitHub's
    50-result search for `serde` 267,388. In the Opus run the summary wrongly
    said that fields were missing which the word-for-word part held, and the
    agent caught it.
  - Dossier entries record figures as of their access date, such as "2
    stars ... accessed 2026-10-21" (`docs/prospects/coaster/scout/landscape.md`),
    which a later fetch will show changed.

## Decisions

- **Remove both helpers (Julien, 2026-12-07).** coaster ships no code that
  users run. ADR-0004 records the decision and supersedes ADR-0002 once the
  helpers are gone.
- **`name` fetches the registries' pages.** The same three registry pages the
  helper read, and GitHub's search through its public API instead of `gh`,
  five results by stars, so the page fits the part read word for word. A
  registry's 404 means the name is free there. The GitHub column gives
  `total_count` and the top five, marking exact-name matches, in place of the
  helper's count among fifty. Where the host fetches through an agent, all
  names go in one request.
- **`scout` checks the load-bearing entries only, in both hosts.** It opens
  the source of each entry indexed in the dossier's Evidence section. The
  fetch returns, for each, the passage on the claim, quoted word for word
  from the part read in full, and whether the page was cut, reading on past
  the cut where the fetch offers to. The session model judges each quote, and
  gives one of ADR-0004's results: confirmed, changed since the access date,
  not confirmed, not checked, broken or refused.
  Entries that are not indexed are not checked, and the record says so. A
  coaster agent that fetches every URL was considered and set aside
  (ADR-0004, option D).
- **Only "not confirmed" changes a tag (Julien, 2026-12-07, "Approve as
  drafted").** An entry whose source, read in full, does not say its claim goes
  back to `unverified`, with the quote kept. A `grounded` entry is one whose
  source says it, and the tag is what `frame` and the hats count: `frame` does
  not read the check's list. Every other result leaves the tag. A running
  count that changed since the entry's access date was true on that date. A
  fixed fact that differs, such as a date or a version, is not confirmed. The
  alternative is to keep every tag and add a rule to `frame` on citing such
  entries, which Julien did not choose.
- **No other command to the same end.** As now, a refused or failed fetch is
  never worked around with `curl`, `gh`, an inline script or any other
  command. The skill uses web search where it can, and otherwise records the
  check as not run, with the reason and the pages to open by hand. It never
  records a result that no tool returned.
- **Host-neutral text.** The skills say to fetch with the host's fetch tool,
  or through the agent the host offers for fetching pages. They do not name
  `web-fetch`, which other versions or setups may not have.
- **Python stays for contributors only.** The build script, the
  activation-test tools in `evals/activation/tools/`, and CI's byte-compile
  check stay. None of them is in the package.

## Non-goals

- The model's own shell edits, such as the inline `python3 -` and `sed -i`
  edits that `frame` and `handoff` attempted in 002-01's runs (inbox). They
  are not coaster's commands. Without a helper to answer, though, coaster no
  longer leads anyone to save `Bash(python3 *)`.
- The chat path (R-02). The new text serves both hosts, but only Claude Code
  is run.
- Keeping the helpers as tools for contributors.
- How `scout` opens sources while extracting entries (its step 1). In Claude
  Code 2.1.337 that goes through the same fetch route. This spec changes only
  the check after the entries are filed.
- Trademark or legal clearance, as before.

## Assumptions

- **A1.** In default permission mode, Claude Code asks before the first fetch
  to each site, including a fetch the `web-fetch` agent makes, and "don't ask
  again" saves a rule for that site only. The probes ran headless with
  fetching allowed, so no prompt showed. The slice's AC 6 checks it. _Held
  in 005-01: Julien's run asked once for each of the four sites, "Yes, and
  don't ask again for <site>" saved `WebFetch(domain:<site>)` in the
  project's local settings, and the permission mode stayed `default`._
- **A2.** GitHub limits unauthenticated search to 10 requests a minute.
  `name` generates ten to fifteen candidates, so a lookup of all of them can
  pass that limit. A name the limit refuses reads "not checked", with the
  reason. _Held in 005-01: in round 2 the limit took eight of Sonnet's
  fifteen names, each marked "not checked (rate limit)"._
- **A3.** A real dossier's indexed entries are few enough to check in one
  fetch request. The slice's run records how many there were and what the
  check cost. _Did not hold in 005-01: the indexed entries cite about 70
  sources, and each `scout` run split them across two to nine `web-fetch`
  agents. The check cost $1.96 to $3.51 a run._
- **A4.** In headless runs where Bash is offered but not granted, a skill's
  attempt at a shell command shows in the log as a denied call, as spec 002's
  probes saw for Bash, WebSearch and WebFetch (ADR-0002's Context). So a log
  with no Bash call means the run did not try one. This holds only if Bash is
  in the run's tool list: the probes here passed `--disallowedTools Bash`,
  which removes it, so the slice's runs do not. _Partly held in 005-01:
  refused calls showed as denials, but Claude Code 2.1.337 ran read-only
  commands (`ls`, `find`, `cat`, `sed -n`) without asking in default mode,
  so a run can call Bash without a grant. No Bash call fetched a page or ran
  code; `name` on Sonnet tried to run a Python script it had written, and
  was refused (005-01's deviation log)._
- **A5.** The passages the fetch agent returns as quotes are the page's own
  words, and it finds the passage on a claim when one is in the part it read
  in full (ADR-0004's A4). The slice plants faults at the level of a
  qualifier and a figure, and checks every result by hand against the page.
  _Did not hold in 005-01: the host's fetch tool reads each math-markup
  number twice, so S-06's quote, "11 to 77", is not on its page, which says
  "1 to 7". In round 1 the agent also cut a quote before its qualifier
  (ENB-10) and picked the wrong passage (LND-14). Julien kept the check as
  it stands on 2026-12-07, and the limit is recorded under "Grounding
  through a relayed fetch"._
- **A6.** Given text that does not name `web-fetch`, the session model finds
  the host's fetch route by itself, as it found the agent in the second probe
  only when told. The slice's runs are the first test. If a run does not
  fetch, the text names the host's fetch agent as an example, and the record
  says so. _Held in 005-01: all eight runs found `web-fetch` on their own._

## Decomposition

**SPIDR axis: none; one slice.** SPIDR is jig's split of work by Spike,
Path, Interface, Data or Rules. A Path split, one slice for `name` and one
for `scout`, was considered. Each half would ship and review the same build
and documentation changes, and the README, the architecture and ADR-0002
would be half true between them. So the two paths that run Python leave
together. A spike is not needed: the probes above settled how each registry
shows a missing name, and what a fetch returns for a long page. Whether the
model finds the fetch route unprompted (A6) and how faithful the quotes are
(A5) are tested by the slice's own runs, before the docs are updated.

## Slices

- [005-01 — coaster without Python](slice-01-no-python.md)

## Deferred decisions this spec reaches

| Entry in `docs/refinement-todo.md` | What happens |
|---|---|
| The helpers' "don't ask again" exposure | Resolved by ADR-0004: no helper is left to ask. |
| Grounding through a relayed fetch | Added by the slice: in Claude Code 2.1.337, `scout`'s step 1 opens sources through the same agent, so a `grounded` entry rests on its report. Not changed here (Non-goals). The slice's second round met its trigger (S-06); Julien kept the check, and the entry records the limit. |
| Testing framework | No change. The slice's runs are ad hoc, as 002-01's were. |
