---
name: name
description: >
  Find a project name or internal codename. First ask what the name should
  carry: a metaphor family, a mythology, a brand feel, a language or
  etymology to build on, names to fit with or avoid. Then generate
  candidates, check each for collisions, and shortlist at least five with
  trade-offs. Use when the user says "name this", "find a codename", "what
  should we call it", "brainstorm names", or "is this name taken". Do not
  use for naming code identifiers or files, and do not present the result
  as trademark clearance.
---

# name

A name carries a story. Start from the story the user wants to tell.

## 1. The naming brief

Ask, all skippable, at most five at a time:

1. What does it do, in one line? Take this from the dossier if it exists.
2. What metaphor family or register: workshop tools, nautical, botany,
   astronomy, a mythology (which one), something else?
3. What brand feel: playful, serious, technical, warm, strange?
4. Any language, word root, or etymology to build on?
5. Constraints: length, sound, lowercase, how it reads as a command, a
   prefix, or a plugin id; names it must fit beside; names or meanings to
   avoid; where it must be free (package registries, GitHub, a domain); and
   how much collision is acceptable. A family may already tolerate some: a
   sibling may share its name with a famous project.

Write the answers into `naming.md` from the `## Packaged: naming template` section, next to the
dossier. In a repository, find the dossier first (`docs/prospects/*/dossier.md`)
and write `docs/prospects/<slug>/naming.md` in that same folder. If there is no
dossier, ask before starting a new folder. Record unanswered questions as
unstated rather than guessing.

## 2. Candidates

Generate ten to fifteen candidates across the registers the user chose. For
each, note the literal thing, the meaning it carries for this project, and a
one-line rationale.

## 3. Collision checks

For each candidate, record with the date:

- package registries: npm, PyPI, crates.io;
- GitHub: repositories and organizations with that exact name, especially in
  the same space;
- products in the same or adjacent space, by web search;
- notable unrelated uses and connotation risks, including other languages
  where known;
- how it reads as a command, a prefix, and a plugin id.

Check **products in the same space first**. A popular register can be
crowded where it matters: in the first run, eight of seventeen workshop-tool
candidates already named an AI agent or spec-driven tool. Drop or flag those
before spending time on registries.

For the names left, fetch these pages, with your own fetch tool or the agent
your host offers for fetching pages, all names in one request if it is an
agent:

- `https://registry.npmjs.org/<name>` and `https://registry.npmjs.org/<name>/latest`
- `https://pypi.org/pypi/<name>/json`
- `https://crates.io/api/v1/crates/<name>`
- `https://api.github.com/search/repositories?q=<name>+in:name&sort=stars&per_page=5`

A registry that answers 404 does not hold the name: record it as free there.
A package record means the name is taken: record its one-line description.
On npm, take the description from `/latest`: the full record lists every
version, and on a long one the current description lies past the part a
fetch reads in full. A record that says it was unpublished has no `/latest`;
record it as unpublished, with the date.
For GitHub, record `total_count` and the five repositories returned, the top
one first, marking any whose name is exactly the candidate. GitHub allows
about ten searches a minute without sign-in, so a name it refuses reads "not
checked (rate limit)".

If fetching is refused or fails, try no other command to the same end, such
as `curl`, `gh` or an inline script, even when an error message suggests one.
Do the lookups by web search instead and say so in `naming.md`. If that is not
allowed either, mark those columns "not checked", with the reason and the page
to open by hand. Never record a result that no tool returned.

## 4. Shortlist

Present **at least five** candidates, ranked, each with its strongest
argument and its main collision or risk. State plainly that this is not
trademark or legal clearance.

## 5. The pick

The user picks one, asks for another round with an adjusted brief, or
defers. Record the pick and its reasons under `## Decisions` in the dossier.

Each `## Packaged:` section below runs to the next `## Packaged:` heading or the end of this file.

## Packaged: naming template

````markdown
---
prospect: <slug>
date: YYYY-MM-DD
---

# Naming: <working title>

## Brief

- **What it does, in one line:**
- **Metaphor family or register:**
- **Brand feel:**
- **Language, root, or etymology to build on:**
- **Constraints:** length, sound, command / prefix / plugin id, names to fit
  beside, names or meanings to avoid, where it must be free.
- **Unstated:**

## Candidates

| Name | The literal thing | What it carries here | Rationale |
|---|---|---|---|

## Collision checks

_Checked YYYY-MM-DD. Not trademark or legal clearance._

| Name | npm | PyPI | crates.io | GitHub | Same-space products | Connotation and reading risks |
|---|---|---|---|---|---|---|

## Shortlist

_At least five, ranked, each with its strongest argument and its main risk._

1.

## Pick

_The user's pick and reasons, also recorded in the dossier's Decisions._
````
