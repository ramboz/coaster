---
status: Proposed
dependencies: [adr-0001]
last_verified: 2026-12-07
frame_review: true
---

# ADR-0004: Checks use web tools, not Python helpers

## Status

Proposed (2026-12-07)

## Context

coaster's two checks that need the network, `scout`'s link check and `name`'s registry lookup, run as Python helpers in Claude Code, and this ADR decides whether they should. Under [ADR-0002](adr-0002-helpers-ask-for-bash.md), `scout`'s `link_check.py` and `name`'s `name_check.py` ask for Bash like any other command. Answering "don't ask again" to one saves `Bash(python3 *)`, which lets any Python command run in the project without a prompt. So the README and both skills warn users before each run, though `name` ran its helper without the warning on `0.1.0-pre.8` and `0.1.0-pre.10`. The release plan reviews the exposure again before `v0.1.0`. On 2026-12-07 Julien asked why coaster runs Python at all, since it is meant to be skill-based and lean, and its chat path already does both checks without a helper.

Probes on Claude Code 2.1.337, recorded in [spec 005's Current state](../specs/005-no-python-helpers/spec.md#current-state-verified-2026-12-07), set the terms:

- The main session, on Sonnet and on Opus, has `WebSearch` but no `WebFetch` tool, and lists a built-in `web-fetch` agent. Told to fetch eight pages with `WebFetch` or, lacking it, through that agent in one request, each model used the agent once. The agent ran on Haiku in both runs and made one `WebFetch` call per page. So in this version the session model never reads a fetched page itself: it reads the agent's report.
- A long page reaches the agent cut: its first 40,000 characters word for word, then a model-written summary of the rest. In the Opus run, that summary wrongly said that fields were missing which the word-for-word part held.
- npm, PyPI and crates.io answer a name they do not hold with HTTP 404, which the fetch reports as "The server returned HTTP 404 Not Found." A name they hold returns its package record, description included. GitHub's repository search returns HTTP 200 either way, with `total_count: 0` when nothing matches. Its 50-result page for `serde` was 267,388 characters, far past the part read word for word.
- Both skills already have a route without the helper. In chat, `scout` opens the sources behind the load-bearing claims and `name` uses web search, and in Claude Code they do the same when the helper is refused.
- coaster's own dossier cites 215 unique URLs on 23 hosts. Its entries record figures as of their access date, such as star and install counts, which change afterwards.

## Decision Options Considered

### Option A: Keep the helpers under ADR-0002
- **Pros:** `scout` checks that every URL in the dossier loads. `name` reads the registries' own answers. Nothing changes before `v0.1.0`, apart from the planned review of the exposure.
- **Cons:** The exposure stays, and its only guard is a warning that has been skipped. Each skill keeps two routes, one for chat and one for Claude Code. The build keeps special handling for the helpers. "Nothing else to install or run" needs its caveat about optional helpers.

### Option B: Executable helpers run by their own path (ADR-0002's option D)
- **Pros:** A rule saved by "don't ask again" would name coaster's script rather than an interpreter.
- **Cons:** Users' machines still run coaster's code. Whether the execute bit survives the build, git and the plugin install is unchecked. Each skill keeps two routes, and the build keeps its special handling.

### Option C: Web tools only
`name` fetches the registries' pages. `scout` checks the sources behind the dossier's load-bearing entries, the entries indexed in its Evidence section. For each, the fetch returns the page's own words on the claim, and the session model judges them.
- **Pros:** coaster ships no code that users run. Each skill has one route for both hosts. `scout`'s check looks at what the page says, where `link_check.py` could only show that it loads. The build loses its helper handling. The release check's item on the exposure closes.
- **Cons:**
  - A dead link in an entry that is not indexed goes unchecked.
  - In Claude Code 2.1.337 the page is read by an agent on Haiku, which sees only the first 40,000 characters of a long page word for word. So the check can say only what that part of the page shows (A4).
  - Each fetch costs tokens and time.
  - GitHub's unauthenticated search is rate-limited (A2).
  - In default permission mode, the first fetch to each site may prompt, for the sites of the indexed sources as well as the registries (A1).

### Option D: Option C, plus a coaster agent that fetches every URL
- **Pros:** Keeps a check that every link loads.
- **Cons:** For coaster's own dossier that is 215 fetches a run and, in default permission mode, perhaps a prompt for each of 23 sites (A1). It adds a fourth coaster agent to package and to keep out of other work, as ADR-0003's hats are.

## Recommended Decision

Option C, chosen by Julien on 2026-12-07, in asking for spec 005 to replace both helpers this way.

- **`name`.** For each name left after the same-space check, it fetches `registry.npmjs.org/<name>`, `pypi.org/pypi/<name>/json`, `crates.io/api/v1/crates/<name>` and `api.github.com/search/repositories?q=<name>+in:name&sort=stars&per_page=5`. A registry's 404 means the name is free there, and a package record means it is taken. The GitHub column gives `total_count` and the top five repositories by stars, marking any whose name matches exactly. That replaces the helper's count of exact-name matches among fifty results, which no longer fit the part of a page read word for word. Where the host fetches through an agent, all names go in one request.
- **`scout`.** It opens the source of each entry indexed in the dossier's Evidence section, in one request where the host fetches through an agent. That request asks, for each source:
  - whether the page loaded;
  - the passage that bears on the entry's claim, quoted word for word from the part of the page read in full;
  - whether the page was cut.

  Where the fetch offers to read on past the cut, it reads on, up to two more reads, before giving up on a source. The session model then judges each quote against its entry, and gives each source one result:
  - **confirmed:** the quote says the claim, qualifiers included;
  - **changed since `<access date>`:** the quote shows a figure the page presents as a running count, such as stars, installs or downloads, at a different value. Both figures are recorded;
  - **not confirmed:** the page was read in full and nothing in it says the claim, or the quote contradicts it. A fixed fact that differs, such as a date, a version or a name, is not confirmed, not changed;
  - **not checked:** the page was still cut after reading on, and the part read says nothing on the claim;
  - **broken** or **refused:** for a failed load, as `link_check.py` reported.

  The Evidence section records the counts and lists every source that is not confirmed, with its result and quote. It also says that entries which are not indexed were not checked. An entry whose source is not confirmed goes back to `unverified`, with the quote kept, because a `grounded` entry is one whose source says it, and the tag is what `frame` and the hats count. Every other result leaves the tag as it is: a changed count was true on its access date.
- **No shell command.** As under ADR-0002, a refused or failed check is never worked around with another command, such as `curl`, `gh` or an inline script. The skill uses web search where it can, and otherwise records the check as not run, with the reason and the pages to open by hand. It never records a result that no tool returned.
- **The package ships no scripts.** The build no longer copies a `scripts/` folder, and fails if a source skill has one.

This supersedes ADR-0002 once spec 005 removes the last helper.

## Consequences

**Becomes easier:**
- Trusting the plugin: it runs no code on the user's machine, and the permission a fetch asks for is narrower than `Bash(python3 *)` (A1).
- Keeping the chat path and Claude Code in step: each check has one text for both hosts.
- The build: no helper paths to rewrite, and no scripts to copy.

**Becomes harder:**
- Catching a dead link in an entry no reading rests on: no check sees it.
- Cost: each check spends tokens on fetched pages, where the helpers spent none.
- Checking more than about ten names on GitHub at once (A2).
- In default permission mode, a check may prompt once for each new site (A1).

## Assumptions

- **A1.** In default permission mode, Claude Code asks before the first fetch to each site, including a fetch the `web-fetch` agent makes, and "don't ask again" saves a rule for that site only. Untested on 2.1.337. The probes ran headless with fetching allowed, so no prompt showed. Spec 005 checks this in an interactive run.
- **A2.** GitHub limits unauthenticated search to 10 requests a minute. `name` generates ten to fifteen candidates, so a lookup of every candidate can pass that limit. A name the limit refuses reads "not checked", with the reason.
- **A3.** A real dossier's indexed entries are few enough for one fetch request. Spec 005's run records how many there were and what the check cost.
- **A4.** The passages the fetch agent returns as quotes are the page's own words, and it finds the passage on a claim when one is in the part it read in full. Spec 005 plants faults at the level of a qualifier and a figure, and checks every result by hand against the page.

## Kill criteria

- A run shows the fetch route cannot tell a taken name from a free one on two or more registries. `name` would then fall back to web search for them, and that loss of exactness is weighed again.
- A real dossier's load-bearing check is cut short or skipped because of its size or cost, or more than a quarter of its sources end "not checked" (A3).
- Spec 005's runs show a quote that is not on its page, a planted fault given the wrong result, or a source "not confirmed" whose full text says the claim (A4). Julien then decides whether `scout`'s check stands as designed, names the host's fetch agent, or goes back to checking only that each link loads.

## Open questions

- **Whether a "not confirmed" result changes the tag.** Recommended above, because otherwise nothing acts on it: `frame` counts `grounded` tags and does not read the check's list. The alternative is to keep tags as they are and add a rule to `frame` on citing and counting such entries. Julien's call before acceptance.
- Whether chat can fetch the registries' pages is left to R-02's chat-path run, which runs both checks in chat.
