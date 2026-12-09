# coaster

**coaster** (noun): the card under your cup where an idea gets its first
honest sketch, before anyone builds anything.

> A light-weight front door for the
> [ai-pegboard](https://github.com/ramboz/ai-pegboard): the whole
> idea-to-handoff workflow in plain Markdown, one plugin and nothing else to
> install or run, deferring to richer skills when you have them.

For the stretch before a project exists: capture a hunch, scout the field,
read the evidence through six lenses, optionally pressure-test it, decide,
name it, and hand it off to [jig](https://github.com/ramboz/jig) and
[shaper](https://github.com/ramboz/shaper). Like jig, it provides the floor
and lets you bring your own depth: scout hands research to an installed
research skill such as BMAD's Deep Recon, and the challenge to an installed
grilling skill, when you have them. See
[PITCH.md](https://github.com/ramboz/coaster/blob/main/PITCH.md) for the
one-page description.

## Install in Claude Code

```bash
claude plugin marketplace add ramboz/coaster
claude plugin install coaster@coaster
```

Then start a dossier with `/coaster:capture` followed by your idea.

## Install in Codex CLI

```bash
codex plugin marketplace add ramboz/coaster
codex plugin add coaster@coaster
```

Then ask Codex to use coaster's `capture` skill on your idea. The Codex
package has five skills: `challenge` waits for a later release.

## Install in Copilot CLI

```bash
copilot plugin marketplace add ramboz/coaster
copilot plugin install coaster@coaster
```

Then start a dossier with `/coaster:capture`, or ask Copilot to use coaster's
`capture` skill on your idea. All six skills are there, and `challenge` runs
its three hats as Copilot agents.

**Status:** released for Claude Code since `v0.1.0`, and for Codex CLI and
Copilot CLI since `v0.2.0`. On Codex, `challenge` waits for a later release,
and `scout`, `frame`, `name` and `handoff` have not been run on Codex or
Copilot yet. coaster has run twice on its own idea: the
[field-research dossier](https://github.com/ramboz/coaster/blob/main/docs/prospects/field-research/dossier.md),
now superseded, then the
[coaster dossier](https://github.com/ramboz/coaster/blob/main/docs/prospects/coaster/dossier.md),
after the slimming. What each run taught is in
[docs/dogfood/](https://github.com/ramboz/coaster/tree/main/docs/dogfood). Its
[handoff](https://github.com/ramboz/coaster/blob/main/docs/prospects/coaster/handoff.md)
to jig and shaper is written, and the first release was built from it.

## Where it works

- **Claude Code:** where the whole loop has been run. Install it as above. An installed
  research or grilling skill is used when scout or challenge needs depth.
- **Codex CLI:** installs as above. The Codex package holds five skills,
  without `challenge`: Codex cannot yet run a plugin's agent with only the
  hats' tools, so the challenge round that `capture` and `frame` mention waits
  for a later release. `capture` has been run there; the other four are the
  same text as on the other hosts, and have not been run on Codex yet.
- **Copilot CLI:** installs as above, with all six skills and the three hats.
  `capture` and `challenge` have been run there; `scout`, `frame`, `name` and
  `handoff` are the same text as on the other hosts, and have not been run on
  Copilot yet.
- **claude.ai:** untested. Paid plans can install plugins from a GitHub
  marketplace under Customize > Plugins, but no part of the chat path has been
  run yet. That includes the paste-in challenge prompts and moving a dossier
  from a Project into a repository.

## What's inside

Markdown skills and templates, and no code: the plugin runs nothing on your
machine. In Claude Code and Copilot CLI, each installed skill carries the
templates and shared rules it needs, so it reads none of its own files at
runtime. On Codex they sit in short files beside each skill, which Codex reads
when it loads the skill. Two checks use your host's web tools. scout opens the sources behind the dossier's load-bearing entries and
checks that each says what its entry claims, and name looks candidate names up
on npm, PyPI, crates.io and GitHub. coaster grants itself no permissions. In
Claude Code's default permission mode, the first fetch from each site asks
first: four sites for name, and each source's site for scout, so one scout
check can ask many times. "Yes, and don't ask again" allows fetches from that
one site in this project, and nothing else. If you decline a site, name looks
that column up by web search when it can, and otherwise marks it not checked;
scout marks that site's sources refused, and records its check as not run if
it can fetch nothing.

In Claude Code and Copilot CLI, challenge's three hats run as coaster's own
agents, `coaster:skeptic`, `coaster:rival` and `coaster:customer`. Each
carries the hats' rules and can read and search the web, but cannot write
files or run commands. Only challenge starts them.

No hooks, no connectors, and no research engine of its own: research goes to
a richer installed skill, a quick pass, or your own research tool, and scout
checks what comes back.

## Repository layout

This is the source repository on GitHub. The installed plugin holds only the
built skills and, in Claude Code and Copilot CLI, challenge's three hat agents.
To change coaster, see [CONTRIBUTING.md](https://github.com/ramboz/coaster/blob/main/CONTRIBUTING.md).

```text
skills/
  _shared/           evidence rules, the six lenses, the three hats
  capture/           start a dossier from a hunch, in the user's words
  scout/             defers research to a richer skill, or runs a quick pass; turns results into cited evidence
  frame/             six lenses, shape options, where it stands, the user's decision
  challenge/         opt-in; defers to an installed grilling skill, or runs three independent hats
  name/              naming brief, candidates, collisions, a shortlist of five or more
  handoff/           kickoff brief and vision seeds for jig and shaper
templates/           dossier, research brief, challenge round, naming, handoff
scripts/             builds the Claude Code, Codex and Copilot packages from the folders above
hosts/claude/        the generated Claude Code package
hosts/codex/         the generated Codex package and its marketplace
hosts/copilot/       the generated Copilot CLI package
docs/prospects/      one dossier folder per idea (a "prospect dossier")
docs/dogfood/        what each run on its own idea taught
evals/activation/    the activation test's cases and run tools, outside the package
```

## If you try it in a Claude Project

This is untested. Skills fire on their own only part of the time, and natural
phrasing fires least, so add one line to the Project's instructions:

```text
When I describe a new project idea or ask whether something is worth building, use the capture skill, then offer scout.
```

## Not done yet

- The chat path, end to end.
- The dossier's first tests: BMAD's toolbox with no setup, and the grilling
  hand-off with and without the hats' rules.
- On Codex, runs of scout, frame, name and handoff, and `challenge`.
- On Copilot, runs of scout, frame, name and handoff.
