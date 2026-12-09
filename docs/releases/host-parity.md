# Release Plan: coaster, host parity on Codex and Copilot CLI

## Status

`shipped`

`v0.2.0` first shipped the Codex and Copilot packages, and `v0.3.0` (`215170d`), released on 2026-12-08, added `challenge` on Copilot and the docs for three hosts. The pegboard lists coaster on Claude Code, Codex and Copilot CLI at `v0.3.0` ([ramboz/ai-pegboard#6](https://github.com/ramboz/ai-pegboard/pull/6)), and its smoke test installed coaster from GitHub through the pegboard on all three hosts. Julien marked the plan shipped that day. Against the release-check criteria:

- The checks and each host's validation pass, and all five manifests read `0.3.0`.
- `capture` ran from a GitHub install on Codex and on Copilot. `scout`, `frame`, `name` and `handoff` ship there without runs, by Julien's scope 2 call, and the README says so.
- The hats run as agents on Claude Code and Copilot. Codex has no `challenge` yet, and the README and the pegboard say so.
- The README says, per host, what has been run.
- The pegboard pins coaster's three hosts to `v0.3.0`'s tag and SHA, and the install through it works on each host.

Allowed statuses: `candidate`, `committed`, `shipping`, `shipped`, `dropped`.
Do not move a plan from `candidate` to `committed` without an explicit user
decision.

## Problem / Baseline

- Current baseline: coaster `v0.1.0` ships one package, `hosts/claude`, for Claude Code. jig, servo and shaper each ship three packages from one source, for Claude Code, Codex and Copilot CLI, and the ai-pegboard catalog lists all three hosts for each of them. coaster's catalog entry names only `hosts/claude` and has no pin. Codex CLI 0.133.0 and Copilot CLI 1.0.122 are installed on Julien's machine.
- Problem this release addresses: coaster cannot be installed on Codex or Copilot CLI. Listing it in the pegboard now would offer one host where its siblings offer three.
- Why now: Julien's call, 2026-12-07: "let's make sure we have hosts parity before we list in ai pegboard".

## Appetite

- Time or attention this release is worth: Three to five sessions (Julien, 2026-12-07).
- Fixed constraints: The packages stay Markdown with no code, as `v0.1.0` ships them ([ADR-0004](../decisions/adr-0004-checks-use-web-tools.md), README "What's inside"). Time is fixed, and scope gets cut to fit it.
- Variable scope: The hats' fallback is the first cut: on a host that cannot start the hats as agents, that host's `challenge` waits for a later release.

## Solution Outline

- Proposed shape: coaster's six skills, installable on Codex CLI and Copilot CLI from coaster's own repository, with challenge's three hats where each host can run them. Then coaster is pinned for all three hosts in the ai-pegboard catalog.
- Main user-facing path: On each host, add coaster's marketplace, install coaster, and take an idea from `capture` to `handoff`.
- Important non-goals: No new skills. No claude.ai chat path: Julien put it after host parity on 2026-12-07.

### Vertical Scopes (delivery order)

Ordered thinnest-demoable-path-first. Each scope must deliver end-to-end,
demoable value on its own (not "just the data model" / "just the parser").

1. Install and capture on Codex and Copilot CLI. coaster installs from its own repository on each CLI, and `capture` writes a dossier from its template.
2. The loop without the hats on each host. `scout` with its source check, `frame`, `name` with its lookups, and `handoff` run on Codex and Copilot CLI, using each host's web tools or a recorded fallback.
3. `challenge` on each host. The three hats run as independent agents where the host can start them from a plugin, and through a recorded fallback where it cannot.
4. Pegboard listing. coaster's catalog entry gains its Codex and Copilot packages and pins the release, and an install through the pegboard works on all three hosts. This is the first release's scope 4, moved here by Julien's call.

## Risks / Rabbit Holes

- Risk: Codex does not discover agents bundled in a plugin. jig needed a separate install helper for them (jig spec 059, slice 06). Copilot CLI runs plugin agents from `.github/agents`, with its own tool names.
  - Why it matters: challenge's independence rests on three separate agents, each with the hats' rules ([ADR-0003](../decisions/adr-0003-hats-as-plugin-agents.md)).
  - Retirement path: Probe each CLI before scope 3 is specced.
- Risk: The web tools differ by host. Copilot's `fetch` reads a known URL but does not search. No sibling has recorded what Codex offers for search or fetch, or how either host asks permission.
  - Why it matters: `scout`'s source check and `name`'s lookups fetch pages, and their text rules out `curl` and scripts.
  - Retirement path: Probe each CLI at the start, before scope 2 is specced.
- Risk: Some skill text is Claude-specific. `scout`'s description and its deeper option name Claude's Research mode and `/deep-research`. `challenge`'s grilling hand-off rests on Claude Code's rule that a skill called from another skill does not return control. `capture` mentions Claude Projects and artifacts.
  - Why it matters: On another host the text points at things that are not there.
  - Retirement path: Review each skill's text per host in scopes 2 and 3.
- Risk: The build is recorded as Claude-only and under 200 lines ([ADR-0001](../decisions/adr-0001-rendered-claude-package.md), [ADR-0003](../decisions/adr-0003-hats-as-plugin-agents.md), which makes exceeding it a kill criterion). shaper's three-host build is longer.
  - Why it matters: A three-host build does not fit what is recorded.
  - Retirement path: jig records a new decision before the build changes.
- Risk: Copilot CLI's loader rejects a skill name with `:`, a description over 1024 characters, and Claude's `git-subdir` marketplace source.
  - Why it matters: A package that installs can still load no skills.
  - Retirement path: coaster's longest description is 884 characters and no name has a colon. The build's checks hold that, and discovery is checked from a separate folder, since `plugin list` alone does not prove the skills loaded.
- Risk: Live runs on Codex and Copilot spend Julien's usage on those services.
  - Why it matters: A whole-loop run per host is long.
  - Retirement path: The bar is one whole-loop run per host (Julien, 2026-12-07).

## No-Gos

- This release will not:
  - ship code or helper scripts in any package;
  - add a skill;
  - run the claude.ai chat path, which follows this release (Julien, 2026-12-07).

## Cutline

### Include

| Item | Evidence | Rationale |
|---|---|---|
| Install and capture on Codex and Copilot CLI (scope 1) | Both CLIs installed, 2026-12-07; shaper's packages for both hosts | The thinnest demoable path on the new hosts |
| The loop without the hats (scope 2) | The first release ran it on Claude Code (spec 002) | Parity means the workflow, not only an install |
| `challenge` on each host (scope 3) | ADR-0003 | The hats are part of the loop |
| Pegboard listing (scope 4) | The catalog entry names only `hosts/claude` | The point of parity; moved from the first release |

### Defer

| Item | Evidence | Rationale |
|---|---|---|
| claude.ai chat path (R-02), UC-7, UC-8, R-09, R-10 | Never run; the first release made it the next release | It follows host parity (Julien, 2026-12-07) |
| R-01, R-03 and the community listing (R-06) | Deferred in the first release | Unchanged |

### Split

| Item | Evidence | Rationale |
|---|---|---|
| _TBD_ | _TBD_ | _TBD_ |

### Risk-First

| Item | Evidence | Rationale |
|---|---|---|
| Probe agents and web tools on each CLI | jig 059-06 on Codex agents; jig's Copilot `fetch` note | Its result decides whether scopes 2 and 3 need fallbacks |

## JIG Handoff

- Candidate JIG specs or slices: None.
- New JIG work to draft: A spec for scope 1, whose first step is the probe above. A new decision on the build, since ADR-0001 and ADR-0003 bound it as Claude-only.
- Patch-ready instructions, if any: None.
- Non-mutating notes:
  - Julien approved putting Codex and Copilot before chat on 2026-12-07. [docs/architecture.md](../architecture.md) and the vision's platform line now say so.
  - The pegboard's nightly `bump-catalog` run will pin coaster's Claude package to `v0.1.0` in its bot PR. Nothing is pinned until Julien merges that PR.
  - The pegboard's `bump_catalog.py` never adds a host, so coaster's Codex and Copilot lines are added to its `catalog.json` by hand in scope 4.
  - *2026-12-08, scope 1:* [spec 006](../specs/006-codex-and-copilot-install/spec.md) installed coaster from GitHub on Codex and Copilot CLI and ran `capture` on each.
  - *2026-12-08, scope 2:* Julien's call: "let's assume they will work fine since the 1st skill worked as well". `scout`, `frame`, `name` and `handoff` ship on Codex and Copilot without runs there, and the README says so per host. This relaxes the release-check bar of a `capture`-to-`handoff` run on each host.
  - *2026-12-08, `v0.2.0`:* release PR #5 merged as `616348b`, while spec 007 ran, so `v0.2.0` ships the Codex and Copilot packages with the scope 1 README and the release note's Claude-only install commands. Spec 007's docs and `challenge` wording come in the next release. This plan's status is left for Julien to move.
  - *2026-12-08, scope 3:* [spec 007](../specs/007-challenge-on-copilot/spec.md). On Copilot CLI, `challenge` starts the three hats as plugin agents with Copilot's `task` tool, each restricted to its read and web tools. On Codex the variable-scope cut applies: Codex cannot restrict an agent's tools, so its `challenge` waits for a later release, and the README says so.
  - *2026-12-08, scope 4:* `v0.3.0` released as `215170d`. [ramboz/ai-pegboard#6](https://github.com/ramboz/ai-pegboard/pull/6) added coaster's Codex and Copilot lines to the pegboard's `catalog.json` by hand and pinned all three hosts to `v0.3.0`, with a README line saying Codex has five of the six skills. After the merge, the pegboard's `smoke_hosts.py --install coaster --source ramboz/ai-pegboard` installed coaster on Claude Code, Codex and Copilot CLI.

### Architecture appetite

A leanness ceiling jig reads before drafting specs. Appetite / no-gos /
spike pointer only — shaper never names an ADR, module boundary, mechanism,
or design; jig decides those. This is the prospective half; jig's
leanness/YAGNI review lens is the retrospective complement, enforced at jig
review — not here.

- Investment posture (upper bound — "at most", never "at least"): _TBD (Julien). Proposed, carried from the first release: at most what the sibling packs spent on packaging, with no new dependencies._
- Over-investment no-gos (over-builds to refuse): _TBD (Julien). Proposed: no runtime dependencies for users of any host; no code in any package._
- Spike (architectural risk to retire early): Whether Codex and Copilot CLI can start challenge's hats from a plugin, and search the web and fetch pages, without coaster shipping code.

## Release-Check Criteria

- Before this release can ship:
  - `--check` passes for all three packages, each host's validation passes, and the version matches across hosts.
  - A fresh install from GitHub on Codex and on Copilot CLI takes an idea from `capture` to `handoff`, as the first release required on Claude Code (Julien's bar, 2026-12-07).
  - challenge's hats run independently on each host. Where a host cannot start them as agents, either its fallback is recorded, or, if the fallback was cut, the README says that host has no `challenge` yet.
  - The README says, per host, what has been run.
  - The pegboard catalog lists coaster's three hosts at the release's tag and SHA, and an install through the pegboard works on each host.
- Evidence to inspect: The validation output, the install log per host, a dossier per host, and the hats' transcripts per host.
- Known missing signals: No servo signals were found; release-check criteria remain advisory.

_Last shaped: 2026-12-07_
