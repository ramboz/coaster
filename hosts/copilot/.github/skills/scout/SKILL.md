---
name: scout
description: >
  Gather field evidence for an idea in a prospect dossier, light-weight by
  design. Defers the research itself to any other installed skill whose
  description identifies it as handling deep, market, or competitor research,
  such as BMAD's Deep Recon; otherwise runs a quick pass with web search, or
  drafts a brief for Claude's Research mode or /deep-research. Then turns what
  comes back into the dossier's cited, dated evidence ledger: what exists, the
  gaps, what does not exist yet, demand, enabling technology, how comparable
  things make money, and how people adopt them. Use when the user says "scout
  this idea", "scout the field", "what's out there for this idea", "has this
  been done", or brings back a research report for the dossier. Do not use for
  engineering research on how to build it, for name collisions (use name), or
  for business plans and pricing.
---

# scout

Scout does not compete on research depth. It decides what to ask, lets a
richer research skill or tool do the asking when one is available, runs a
quick pass when none is, and turns what comes back into evidence the dossier
can trust. Readings come later, in `frame`.

## Lanes

Five lanes, each optional. Offer them and let the user pick.

| Prefix | Lane | Looks for | Feeds |
|---|---|---|---|
| `LND` | **Landscape** | Direct competitors, adjacent tools, open-source projects, substitutes including manual methods and "do nothing". End with the gaps in what exists and what does not exist yet. | Open |
| `DEM` | **Demand** | Who asks for this, complains, pays, or hires for it: forum threads, issue trackers, reviews of incumbents, job posts, search interest. Also lost causes: who tried, what happened, and why. | Wanted |
| `ENB` | **Timing & enablers** | What changed recently: platforms, APIs, regulation, prices, behaviour. Which enabling pieces exist, are emerging, or are missing, and their terms and platform risk. | Timely, Feasible |
| `MON` | **Money** | How comparable products and projects make money or sustain themselves: model types, not price planning. Note where the user's stated constraints rule a model out. | Monetizable |
| `RCH` | **Reach** | Who adopts and who decides, where they gather, which channels and marketplaces carry tools like this, and the switching costs people describe. | Adoptable |

Four rules shape every brief:

- **Search for the claimed difference.** If the hunch claims something is
  new, such as a posture, a surface, or a combination, the landscape brief
  asks for it explicitly, and for the searches behind any "nothing does this".
- **Name the closest rival per gap**, not only the best-known incumbent.
- **The user's own record is a sixth source.** Past projects, notes, and
  repositories the user points to. Scout reads those directly, tags them
  `OWN`, and cites them in general terms if the dossier may be shared.
- **An earlier dossier on the same idea is part of that record.** After a
  pivot, cite it as `OWN` and brief only the lanes the pivot changes. Say
  which lanes were carried over rather than re-scouted.

## 1. Draft

For each lane the user wants, write a brief from the `## Packaged: research brief template` section:
the idea in a paragraph taken from Intent, the lane's questions, the claimed
difference to search for, what counts as evidence, and the exact output
format. One brief can cover several lanes when the tool takes long prompts.
A quick pass uses the same questions to guide its searches. When the brief
goes to the user, give it as a block they can copy. In a repository, every file
scout writes, briefs included, goes in the dossier's own folder: a brief as
`scout/brief-<lanes>.md` next to the dossier.

## 2. Run

If the user asks for a particular option, such as the quick pass, take it.
Otherwise take the first option that applies.

1. **A richer research skill is installed.** If a skill in this session says
   it handles deep, market, or competitor research, such as BMAD's Deep Recon,
   a deep-research skill, or a research skill, hand it the brief. If Claude
   can call it, call it. If only the user can start it, give them the line to
   send. Then process what it returns.
2. **Otherwise, a quick pass, by default.** A few web searches per lane, at
   most ten entries per lane, counting every entry, absences included,
   labeled as a quick pass in the ledger. It runs in the session and needs no
   other tool.
3. **The deeper option, on request.** Offer the brief for the user's own
   research tool:
   - **claude.ai:** only the user can turn Research mode on, per chat, on paid
     plans. Give them the brief to paste into a new chat in the same Project.
   - **Claude Code's `/deep-research`:** only the user can start it. Give them
     the brief's one-line question, plus the brief's path.
   - **Any other deep-research tool** the user prefers.

**Say what it costs first.** Research mode runs on Opus and uses limits faster
than a normal chat; on a Pro plan one run can take most of a session, so offer
one lane per run. A deep-research run in Claude Code fans out its own agents.
Claude and Claude Code share one usage allowance.

## 3. Process

When the report comes back, pasted, attached, or as a file. If the tool also
left structured notes, such as per-question findings with their sources,
extract from those: a narrative report loses qualifiers. If a richer skill
returns its own claims ledger, such as Deep Recon's, map each claim into an
entry with the lane's prefix. Leave the report, notes, and ledger untouched
as the long-form record.

1. **Extract** one entry per claim, with the lane's prefix and the next free
   number. A claim is `grounded` only once its source has been opened and says
   it, qualifiers included. Until then it is `unverified`. An absence without
   its searches is `unverified` too, and something not searched at all is a
   gap to note in step 4, not an entry.
2. **File the entries.** In chat, under a heading per lane inside the one
   dossier artifact. In a repository, in `scout/<lane>.md`, plus one index line
   per load-bearing entry in the dossier's Evidence section. Create and edit
   files, the dossier included, with the file tools, which make the `scout/`
   folder as needed, not with a shell command or an inline script. Never copy
   or renumber entries.
3. **Check the sources**, once the entries are filed, so the check sees them.
   Research tools invent or misattribute part of their citations, so this step
   is never skipped. Check the source of every entry the Evidence section
   indexes. Entries that are not indexed are not checked. Read a source that
   is a local file, such as one in the user's own record, with the file tools
   at the path the entry gives; if it is not there, it is broken.

   Fetch the sources with your own fetch tool or the agent your host offers
   for fetching pages, all in one request if it is an agent. First split each
   entry's claim into its parts: who or what, when, how many, and each
   qualifier, such as "only", "all", "most" or "without". For each source, ask
   whether the page loaded, whether it was cut, and, for each part, a short
   quote word for word from the part of the page read in full, never from a
   summary, or "nothing found". One short quote per part keeps a qualifier
   from falling off the end of a long one. Where the fetch offers to read on
   past a cut, read on, up to two more reads.

   A part that comes back "nothing found" is not settled yet. Ask once more,
   for those parts alone, naming the words to look for. Then judge the quotes
   against the entry yourself. Where several entries cite one source, judge
   each entry on its own; the source is confirmed only if every one of them
   is. Give each source one result:

   - **confirmed:** the quotes say every part of the claim, qualifiers
     included;
   - **changed since `<access date>`:** the quote shows a figure the page
     presents as a running count, such as stars, installs or downloads, at a
     new value. Record both figures;
   - **not confirmed:** a quote contradicts a part of the claim, or a part
     still has nothing found after the second ask on a page read in full. A
     fixed fact that differs is not confirmed: a date, a version, a name, or
     a state that has since changed, such as an issue now closed;
   - **not checked:** the page was still cut, and a part still has nothing
     found in the part read;
   - **broken** or **refused:** the page did not load, or the site or the
     user refused the fetch.

   Record the check in the Evidence section, under **Source check:** the
   date, how many sources were opened, the count for each result, each source
   that was not confirmed with its result and quote, and that entries which
   are not indexed were not checked. Send each entry judged not confirmed
   back to `unverified`, in its lane or round file and its index line, keeping
   the quote. Leave every other tag as it is, including that of an entry
   judged confirmed on a source another entry failed: a count that changed was
   true on its access date.

   If fetching is refused or fails altogether, try no other command to the
   same end, such as `curl`, `gh` or an inline script, even when an error
   message suggests one. A web search shows only snippets, which cannot
   confirm a claim, so do not search instead: record the source check as "not
   run", with the reason and the pages to open by hand. Never record a result
   that no tool returned.
4. **Note the gaps in the report**: lanes it skipped, sources it could not
   read, questions it did not answer. Frame needs to know what was not looked
   at.

Every entry follows the `## Packaged: evidence rules` section. Record evidence against the
hunch with the same care as evidence for it, and keep readings out of the
ledger.

## Output

- lanes drafted, run and processed, and the tool that ran them;
- entries added, and the three that surprised you most;
- notable absences with their searches;
- the source-check result;
- set `status: scouted` and `last_scouted`;
- suggest `frame` next.

Each `## Packaged:` section below runs to the next `## Packaged:` heading or the end of this file.

## Packaged: research brief template

````markdown
# Research brief: <idea>, <lane or lanes>

_Paste this into Claude's Research mode, Claude Code's `/deep-research`, or
another deep-research tool. Bring the full report back to `scout`._

## One line

<A single question built from the objective, for tools that take only one
line, such as Claude Code's `/deep-research`.>

## Objective

<What the dossier needs from this research, and which lenses it feeds.>

## The idea

<One paragraph from the dossier's Intent, in the user's words where
possible.>

## What to find out

1. <The lane's questions, one per line.>

## Suggested sources

- <Types of source to prioritize: product pages, repositories, docs, threads,
  registries.>

## Search specifically for

- <The claimed difference, for example: "an idea-triage tool that is
  encouraging by default, with challenge only on request".>
- The closest existing tool for each gap you find.

## Constraints and what counts as evidence

- <Any bounds: dates, regions, surfaces.>

- Primary sources first: the product's own pages, the repository, the thread
  itself, the filing.
- Evidence against the idea, with the same care as evidence for it.
- Nothing from memory alone. Every claim needs a source retrieved in this run.

## Output format

One claim per line, each with:

- the claim, in one sentence;
- the source title and link;
- the publication date, if known.

For every "nothing does X", list the searches you ran and where. End with what
you could not read or verify.
````

## Packaged: evidence rules

# Evidence hygiene

> Shared by every skill. These are the only hard rules in the pack, and none
> of them slows the user down: they keep enthusiasm and evidence in separate
> columns, and they make sure nothing the user decides is lost.

## Three voices, kept apart

A dossier holds three kinds of text. Never blend them.

| Voice | Section | Rule |
|---|---|---|
| **Intent** | `## Intent` | The user's own words. Quote, never paraphrase. Markdown structure is the only edit allowed. |
| **Evidence** | `## Evidence` | Facts about the world, each with a provenance tag, and a source and date where the tag needs one. |
| **Readings** | `## Readings`, `## Shape options` | Judgment. Labeled as such, and it cites the evidence it rests on by ID. |

A thing the user states as fact about the world ("nobody does this", "X has
a million users") goes to Evidence tagged `reported`, not into Intent.

## Ledger entry format

```markdown
- **LND-07** [grounded] One-sentence claim in your own words. — [Source title](https://example.com/page), accessed 2026-10-21.
```

IDs carry the source's prefix so nothing is ever renumbered:

| Prefix | Source |
|---|---|
| `E` | entries written straight into the dossier, such as `reported` facts at capture |
| `LND`, `DEM`, `ENB`, `MON`, `RCH` | the five scout lanes: landscape, demand, timing & enablers, money, reach |
| `OWN` | the user's own record: their past projects, notes, repositories |
| `S`, `V`, `C` | challenge hats: skeptic, rival, customer |
| `F` | field notes from conversations with real people |

The full entries live in the lane and round files. The dossier's Evidence
section is an **index** of the entries the readings rest on, one line each,
grouped by lane, with a link to every lane file.

Provenance tags:

| Tag | Meaning | Needs |
|---|---|---|
| `grounded` | You opened the source and it says this. | link + access date |
| `field` | A real person said it in a conversation or a reply. | who (role, not name, if the dossier may be shared) + date |
| `reported` | The user says so; not yet checked. | date |
| `unverified` | Seen second-hand (a search snippet, a summary) but not opened. | link + date |
| `absence` | A claim that something does **not** exist. | what was searched, where, and the date |

Rules:

- **IDs are append-only.** Never renumber or reuse an ID. Each source takes
  the next free number under its own prefix.
- **Contradictions are struck, not deleted.** `~~E-04 …~~ contradicted by
  E-19` keeps the history readable.
- **Absence is evidence too, and the most fragile kind.** "Nothing does X"
  needs the searches behind it. Treat it as a claim to re-check, not a fact.
- **Balance.** Record evidence that cuts against the hunch with the same care
  as evidence for it, and without commentary. Commentary belongs in Readings.
- **Reports from research tools are leads until opened.** A claim imported
  from Research mode, `/deep-research`, or any other tool is `unverified`
  until its source is opened and says it.
- **Check the sources before reading the evidence.** `scout` opens the
  source of each entry the Evidence section indexes, and judges word-for-word
  quotes from it against each part of its entry's claim, qualifiers
  included. An entry whose source does not say it goes back to `unverified`.
  A page that loads, or a summary of it, proves nothing more.
- **Quote sparingly.** Paraphrase sources. A direct quote stays under fifteen
  words, in quotation marks, with attribution.
- **Freshness.** Set `last_scouted` in the dossier's frontmatter. When a
  reading rests on evidence older than about six months in a fast-moving
  field, say so in the reading and suggest a re-scout. It is a nudge, never
  a gate.
- **Local-only material.** Private repositories, customer names, and raw
  transcripts stay out of a dossier that may be shared. Refer to them in
  general terms ("a real customer site") and keep the raw file gitignored.
