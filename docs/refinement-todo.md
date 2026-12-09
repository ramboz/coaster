> Status: Draft (elicited)
>
> Decisions the initial setup explicitly deferred. Each item has a resolution trigger.
> Resolve by writing an ADR and linking it here.

# Refinement Todo: coaster

## Architecture

### ~~Decision: Tech stack~~ — RESOLVED 2026-11-09
~~**Deferred:** Markdown skills and standard-library Python helpers are recorded as locked in [architecture.md](architecture.md#tech-stack), but no ADR records them yet. Packaging is still open.~~
**Resolution trigger:** First spec that touches packaging. Record decision via an ADR.
**Resolved by:** [ADR-0001: Render a self-contained Claude package from neutral source](decisions/adr-0001-rendered-claude-package.md).

### Decision: Module boundaries
**Deferred:** Concerns are named in [architecture.md](architecture.md#module-boundaries). Spec 001 recorded the plugin manifest and the source-versus-package boundary there. Skills still couple through the dossier and relative paths, with no formal contracts between them.
**Resolution trigger:** First spec that introduces a contract between skills.

### Decision: Skill file access in claude.ai
**Deferred:** Whether a skill in a claude.ai plugin can read `skills/_shared/` and the root `templates/`, or each skill must carry its own copies. In Claude Code, [ADR-0001](decisions/adr-0001-rendered-claude-package.md) builds the text into each skill. Whether those self-contained skills also suit chat is untested.
**Resolution trigger:** R-02's chat-path run.

### Decision: Marketplace source form in claude.ai
**Deferred:** Whether `git-subdir` marketplace sources, which the pegboard's generated manifests use, install in claude.ai.
**Resolution trigger:** R-02's install step.

### Decision: grilling in chat
**Deferred:** Whether grilling's batched questions and sub-agent work in chat.
**Resolution trigger:** The first test of the grilling hand-off in a claude.ai Project.

### Decision: One brief for both research tools
**Deferred:** How to make a brief fit both a structured research brief and a one-line `/deep-research` question.
**Resolution trigger:** R-08's check of which skills a CLI-only session has.

### Decision: Research report into the dossier
**Deferred:** How a claude.ai Research report gets into the dossier without a manual download and upload.
**Resolution trigger:** R-02's chat-path run.

### Decision: Chat Project to repository
**Deferred:** How a chat Project's dossier reaches a repository in one step.
**Resolution trigger:** R-02's chat-path run.

### Decision: Activation on natural phrasing in chat
**Deferred:** How to make `capture` fire on natural phrasing without hooks in chat.
**Resolution trigger:** R-04's activation test, then R-02's chat-path run.
**Claude Code's result, 2026-12-04:** R-04's activation test ran with coaster alone, each run a new session. Each of prompts 1 to 8 picked its coaster skill first in 16 of 16 runs, on Sonnet and Opus. No run picked no skill: 0 of 128. There was no rerun, so no count is in-sample ([slice 004-01](specs/004-activation-test/slice-01-activation-runs.md)). The entry stays open for R-02's chat-path run.

### ~~Decision: The helpers' "don't ask again" exposure~~ — RESOLVED 2026-12-07
~~**Deferred:** Answering "don't ask again" to a helper prompt saves `Bash(python3 *)`, which allows any Python command in the project. [ADR-0002](decisions/adr-0002-helpers-ask-for-bash.md) keeps jig's command form and warns users in the README and in `scout` and `name`. The in-session warning is not reliable: `name` ran its helper without it on `0.1.0-pre.8`, and again at both helper calls on `0.1.0-pre.10`, after the warning moved before the command. Option D, executable helpers run by their own path, is the fallback. It would remove only coaster's share of the exposure, because the model's own inline `python3 -` edits, seen in several of 002-01's runs, would also run unprompted under that rule.~~
**Resolution trigger:** An issue report of users accepting the broad rule, or the scope-4 release check before `v0.1.0`, whichever comes first.
**Resolved by:** [ADR-0004: Checks use web tools, not Python helpers](decisions/adr-0004-checks-use-web-tools.md).

### Decision: Grounding through a relayed fetch
**Deferred:** In Claude Code 2.1.337 the main session has no fetch tool of its own, so `scout`'s step 1 opens sources through the `web-fetch` agent, on Haiku, as the source check does. A `grounded` entry then rests on that agent's report, not on the page itself. Step 1 was not changed ([spec 005](specs/005-no-python-helpers/spec.md), Non-goals).
**Resolution trigger:** The host gives the session a fetch tool of its own, or a check run shows a quote that is not on its page.
**Trigger met, 2026-12-07:** in spec 005's second round of check runs, Opus confirmed coaster's own `S-06` on "11 to 77 skills (median 22)". The paper says "1 to 7 skills (median 2)". Claude Code's fetch tool reads each math-markup number on arXiv's HTML pages twice, and the agent quoted the tool's text faithfully. `S-06` was grounded through the same tool on 2026-10-21 and was wrong from the start; it is now corrected. In the first round, the agent also cut one quote before its qualifier (`ENB-10`) and picked the wrong passage for another (`LND-14`), which the check now guards against with one quote per part of a claim ([slice 005-01](specs/005-no-python-helpers/slice-01-no-python.md)). Julien kept the check as it stands ("Accept and record"): no wording in a skill can see past the tool. So the entry stays open, as a known limit: a figure in math markup may be misread. The first trigger stands, and so does the second for any quote this limit does not explain.
**On Codex and Copilot CLI, 2026-12-07:** slice 006-01 found that both hosts give the session model a fetch tool of its own, with no relaying agent. Codex quoted the `S-06` sentence's numbers correctly, as `$1$ to $7$ skills (median $2$ …`, in TeX delimiters. Copilot's default fetch doubled them, as `11 to 77 skills (median 22, mean 2.72.7)`, and the model got them right only by fetching again with `raw: true` ([evidence](specs/006-codex-and-copilot-install/evidence/slice-01-probe-hosts.md#ac-5-a-page-with-math-markup)). The limit stays for Claude Code and for Copilot's default fetch. Scope 2 of the host-parity release decides how `scout` treats quotes on each host.

### Decision: Codex's `challenge` route
**Deferred:** Codex loads no agent from a plugin, and an agent the user installs is restricted only by `sandbox_mode`, which let 006-01's probe agent run shell commands. So [ADR-0005](decisions/adr-0005-three-host-packages.md) leaves `challenge` out of the Codex package. It can return with the paste-in prompts as its route there, under the host-parity release's variable-scope rule, or wait for a later release.
**Resolution trigger:** Codex gains a tool list for agents or loads plugins' agents, or Julien picks the paste-in prompts as Codex's route.
**Scope 3, 2026-12-08:** [spec 007](specs/007-challenge-on-copilot/spec.md) took the variable-scope cut for Codex: its `challenge` waits for a later release, and the README says so. That met the entry's earlier trigger, "Scope 3 of the host-parity release is specified", which the trigger above replaces. When `challenge` returns on Codex, the release workflow's install note, which says Codex has no `challenge` yet, changes with it.

### ~~Decision: Copilot hats in parallel~~ — RESOLVED 2026-12-08
~~**Deferred:** 006-01 started one Copilot plugin agent, synchronously, with `task`. Whether `challenge` can start the three hats at once on Copilot, as on Claude Code, is untested (ADR-0005's open questions).~~
**Resolution trigger:** Scope 3's first `challenge` run on Copilot.
**Resolved by:** [spec 007](specs/007-challenge-on-copilot/spec.md). In every `challenge` run on Copilot, on `gpt-6.1-sol` and on `claude-sonnet-5.5`, the model started the three hats with `task` in one turn, and they ran at the same time.

### Decision: What Copilot's "always" URL answer saves
**Deferred:** 006-01's interactive run did not capture which answer Julien gave to Copilot's URL prompt, and no grant was found on disk afterwards. ADR-0005 carries it as assumption C7.
**Resolution trigger:** Scope 2's first interactive `scout` run on Copilot, which fetches many sites.
**Scope 2, 2026-12-08:** Julien assumed scope 2 rather than run it on Copilot, so this trigger may not come in this release. An interactive `challenge` run whose hats fetch a page can show the prompt too.

### Decision: The build's line bound
**Deferred:** [ADR-0005](decisions/adr-0005-three-host-packages.md) bounds `scripts/build_host_packages.py` under 300 lines and makes outgrowing it a kill criterion. After 006-03's Copilot package it is 297 lines, fitted by folding one helper into another, so the next host feature, such as Codex's `challenge` returning, meets the bound first. Copilot's hats needed no build change (spec 007). Raising the bound, or splitting the build, is a new decision record that supersedes ADR-0005's line.
**Resolution trigger:** The next spec that changes the build, before its implementation starts.

## Product

### Decision: Whether income matters
**Deferred:** Asked by `capture`, not answered. The Monetizable reading stays branched until it is.
**Resolution trigger:** One answer from Julien (R-07).

### Decision: Which alternatives to beat
**Deferred:** Spec Kit was named as something not to depend on, and nothing more was inferred.
**Resolution trigger:** Julien names one, or the side-by-side against the Deep Recon toolbox and the-researcher runs.

### ~~Decision: Six skills or three~~ — RESOLVED 2026-12-04
~~**Deferred:** The picked shape is six skills. The three-skill variant is held.~~
**Resolution trigger:** R-04's activation test.
**Resolved by:** [slice 004-02](specs/004-activation-test/slice-02-six-or-three.md). Julien kept six skills on 2026-12-04. In R-04's activation test, with coaster alone, no coaster skill took another's prompt in any of the 128 runs of prompts 1 to 8. None of the six descriptions was missing or cut short from the listing ([slice 004-01](specs/004-activation-test/slice-01-activation-runs.md)).

### Decision: Descriptions next to installed competitors
**Deferred:** R-04's activation test ([spec 004](specs/004-activation-test/spec.md)) runs coaster alone, by Julien's choice on 2026-12-04. Whether coaster's descriptions lose prompts to Deep Recon, Forge Idea or grilling when those are installed is untested. Julien trusts the deferral design, as it works in jig, and accepts a richer skill picked directly. Also untested: a coaster hat started as the subagent of another installed skill, such as grilling's.
**Resolution trigger:** An issue report of coaster losing a prompt to one of them, or the next release's shaping.
**After R-04, 2026-12-04:** no description changed, so no competitor phrase from `V-02` was written into one ([slice 004-02](specs/004-activation-test/slice-02-six-or-three.md)).

### Decision: How the encouraging default reads
**Deferred:** Whether the encouraging default reads as the failure others design against.
**Resolution trigger:** R-05, asking the pitch's validator.

### Decision: What Free-plan users get
**Deferred:** What Free-plan users get, given that plugins in chat and Research are for paid plans.
**Resolution trigger:** R-10's check of a single-skill ZIP upload on Free.

### ~~Decision: "Nothing to install or run" as the lead claim~~ — RESOLVED 2026-11-11
~~**Deferred:** Whether the claim holds while the pack ships two optional Python helpers. Round 1's rival names a pack with no scripts as the line BMAD cannot match (`V-13`).~~
**Resolution trigger:** First packaging spec, or the next change to the positioning.
**Resolved:** spec 001 changed the line to "one plugin and nothing else to install or run", and the README calls the two helpers optional. Julien did not choose between the wordings offered, so this is the recommended default, and his go-ahead to publish covers it.
**Since ADR-0004, 2026-12-07:** the package ships no code at all, so the claim no longer leans on the helpers being optional.

## Conventions

### Decision: Code style and linting
**Deferred:** No signal from the initial pitch.
**Resolution trigger:** First spec that produces non-trivial code, or first time inconsistency causes friction.

### Decision: Testing framework
**Deferred:** No signal from the initial pitch.
**Resolution trigger:** First spec that requires tests beyond ad-hoc verification.
**Activation test, 2026-12-04:** [spec 004](specs/004-activation-test/spec.md) chose `claude plugin eval` for R-04's activation test only. Its ten cases sit in `evals/activation/` at the repository root, outside the package. They run from a disposable copy of `hosts/claude` under `--ablation none`, and are graded by `tool_used` on `Skill` and `Agent`. The Markdown skills get no other tests (release plan no-go), so the entry stays open for any other kind of test.

## Operations

### ~~Decision: CI/CD setup~~ — RESOLVED 2026-11-11
~~**Deferred:** No CI yet. Spec 001 crosses a deploy boundary without it, and the privacy search, `--check` and the pre-release bump run by hand until then.~~
**Resolution trigger:** Scope 4 of the Claude Code first release, before the `v0.1.0` tag.
**Resolved by:** [spec 003](specs/003-commits-and-releases/spec.md). CI runs `--check`, plugin validation, the path search and a check of the subjects that land on `main`; release-please owns releases from `v0.1.0`. The publication term search, and the pre-release bump until `v0.1.0`, stay by hand.
