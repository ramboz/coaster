---
status: DONE
dependencies: [006-01]
last_verified: 2026-12-08
frame_review: true
arch_review: true
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on
     first use and link the term to docs/memory/glossary.md (or jig's lexicon).
     See docs/workflow.md "Self-defining vocabulary". -->

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 006-02 — install and capture on Codex CLI

**Goal:** A Codex CLI user adds coaster's marketplace from GitHub, installs
coaster, and `capture` writes a correct dossier in an empty folder. The build
makes the Codex package from the same source as the Claude one, and the README
says what has been run on Codex.

**DoR:**
- 006-01 is DONE, and Julien has accepted the decision record it drafted on
  how the build makes three packages.
- Julien agrees to the model runs on their Codex account, to installing coaster
  into their Codex home for them, and to pushing a branch so the install can come
  from GitHub.

**Acceptance Criteria:**

1. **The build makes the Codex package.** `scripts/build_host_packages.py`
   writes coaster's Codex package to `hosts/codex/plugins/coaster/` and its
   marketplace file to `hosts/codex/.agents/plugins/marketplace.json`, as the
   decision record lays them out. It also writes the root
   `.agents/plugins/marketplace.json`, the remote-install pointer jig and servo
   commit, whose local source is `./hosts/codex/plugins/coaster`. The package
   holds `.codex-plugin/plugin.json`, with
   `name`, `version`, `description`, `interface.displayName` and
   `interface.category`, and the skills as the record lays them out for
   Codex: five, without `challenge`, each split into a short `SKILL.md` and
   the packaged files it names, with the same text as the Claude ones. The
   hat agents are handled as the record says.
2. **The drift guard covers it.** `--check` compares the Codex package and
   both Codex marketplace files too.
   Changing one byte of a generated Codex file makes it exit non-zero, and
   rebuilding makes it exit 0 again.
3. **One version across hosts.** The package is a new pre-release under the
   spec's version rule, and every host's manifest reads the same version.
   release-please's config bumps the Codex manifest, and the release workflow's
   version check includes it.
4. **Install from GitHub.** In a fresh Codex home, `codex plugin marketplace
   add` with coaster's repository at the slice's pushed ref, then `codex
   plugin add`, succeed, and `codex plugin list` shows coaster. The copy Codex
   cached is the Codex package, not the Claude one, which the root
   `.claude-plugin/marketplace.json` also names `coaster`. It holds
   `.codex-plugin/plugin.json` at the slice's pre-release version and the
   five split skills, has no `challenge`, and every file in it is
   byte-identical to the built package.
5. **The skills load.** From a separate empty folder, `codex debug
   prompt-input` lists the five skills as `coaster:<skill>`, with paths in the
   plugin cache, as 006-01 found for Codex.
6. **`capture` writes a dossier.** A headless run in Julien's signed-in Codex
   home, in an empty scratch folder, with a made-up idea, writes
   `docs/prospects/<slug>/dossier.md` with every heading of the dossier
   template. Its log shows reads only in `capture`'s own folder, which Codex's
   model reads with shell commands to load the skill (006-01), and those reads
   reach the last line of `SKILL.md` and of each packaged file it names. A
   failed read elsewhere, such as the try at `<home>/.agents/skills` that
   006-01 saw, is recorded in the evidence and does not fail this AC.
7. **Julien's run.** Julien runs `capture` interactively on Codex, and the
   evidence records what Julien saw, including any prompt (spec A3).
8. **The docs say what runs on Codex.** `README.md` gives the Codex install
   commands, says that only `capture` has been run on Codex, and says that
   the Codex package has no `challenge` yet.
   `docs/architecture.md` adds the Codex package and its two marketplace
   files to the module boundaries. `CONTRIBUTING.md` says the build writes more than one
   package.
9. **Nothing private ships.** The term and path searches pass on the new
   package and everything else this slice commits, and no dossier for another
   idea is committed.

### Verification scenario

**Preconditions:** The decision record accepted. Codex CLI 0.133.0 or later,
the version recorded. A scratch folder outside the repository for each run.

**Invocation:** `--check`; `codex plugin marketplace add` and `codex plugin
add` in a fresh Codex home, then the skill listing 006-01 found; a headless
`capture` run in Julien's home, by the command 006-01 recorded. AC 7 is
Julien's interactive run.

**Preserved behavior:** The Claude package changes only where the README or
the version changes, and `claude plugin validate --strict` still passes on it.

**Code revision / dirty-change identity:** the commit holding the rebuilt
package, with its version. *Observed:* `419a1dd`, pushed as the branch
`006-02-codex-install`, package `0.2.0-pre.1`, run on Codex CLI `0.174.0`.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1, 2, 3 | Package and manifest as the record says; `--check` catches a one-byte change; one version everywhere | Five split skills, no `challenge`, no file over 200 lines, text equal to the Claude render; both Codex marketplace files; `--check` exit 1 naming a changed Codex skill file and the root pointer, exit 0 after a rebuild; a file over 200 lines fails the build; `0.2.0-pre.1` in all four manifests, release-please and the release check cover the Codex ones | pass | [evidence](evidence/slice-02-codex.md) |
| 2 | 4, 5 | Installs from GitHub in a fresh home; the cache holds the Codex package, byte-identical; five skills listed from a separate folder | `codex plugin marketplace add ramboz/coaster --ref 006-02-codex-install` and `codex plugin add coaster@coaster` exit 0 in a fresh home; Codex read the root `.agents/plugins/marketplace.json`; the cache is `0.2.0-pre.1`, 15 files, no `challenge`, `diff -r` clean; `codex debug prompt-input` lists the five `coaster:` skills under the cache's skill root | pass | [evidence](evidence/slice-02-codex.md) |
| 3 | 6 | A dossier with every template heading; reads only in `capture`'s folder, each file to its end | Headless run in Julien's home: reads only `SKILL.md`, `dossier-template.md` and `evidence-rules.md` in the cache, each whole; no failed read; dossier with all 24 template headings | pass | [evidence](evidence/slice-02-codex.md) |
| 4 | 7 | Julien's run recorded | Julien's interactive run: no trust, command or write prompt, with the home's sandbox, rule and skill approvals off; the same reads; dossier with all 24 headings; jig's hook-approval messages, not coaster's | pass | [evidence](evidence/slice-02-codex.md) |
| 5 | 8, 9 | Docs updated; searches clean | README, architecture and CONTRIBUTING updated; path, term and idea searches clean on what the slice commits | pass | [evidence](evidence/slice-02-codex.md) |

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
- [x] Primer hygiene per spec 025-01 rule: the spec is still in flight after
      this slice, so the Active-specs entry stays.

**Anti-horizontal-phasing check:** after this slice, a Codex CLI user can
install coaster from GitHub and start a dossier with `capture`.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

- **The frame critique changed the ACs before work started.** Round 1 found
  that Codex installs from GitHub through a root
  `.agents/plugins/marketplace.json`, as jig and servo commit, and that the
  root `.claude-plugin/marketplace.json`, a legacy path for Codex, also names a
  plugin `coaster`. AC 1 gained the root pointer, AC 2 both Codex marketplace
  files, AC 4 the cache check, and AC 8 both marketplace files. The spec's
  Current state and A1 gained dated notes. Julien had approved the slice
  before the critique; the changes tighten its checks and follow the
  siblings' layout, so the slice went ahead on that approval.
- **The build writes a file outside `hosts/`.** The root
  `.agents/plugins/marketplace.json` is generated with the package's own
  marketplace file, from one definition, so `--check` guards it.
- **A root source manifest.** `.codex-plugin/plugin.json` is new at the root,
  as `.claude-plugin/plugin.json` is for Claude, and the package holds a byte
  copy. It carries `author`, `homepage` and `repository` beyond AC 1's fields.
- **The category is `Productivity`,** where jig, servo and shaper use
  `Engineering` (their Codex marketplace files and manifests on GitHub, read
  2026-12-08, `<runs>/006-02/ac1-sibling-categories.log`). coaster is for
  ideas before a project exists. Before the build used them, a throwaway
  plugin in an isolated Codex home installed with that category and the
  version `0.2.0-pre.1` (`<runs>/006-02/ac1-category-probe.log`, which
  describes the probe's commands and re-runs its listing later in the probe's
  own home), and AC 4's install from GitHub shows Codex accepting both for coaster. The marketplace
  entries' `policy` block is the siblings' own.
- **One sentence, two forms.** The sentence that replaces the
  packaged-sections line is singular for a skill with one packaged file.
- **Docs beyond AC 8.**
  - `docs/architecture.md` gained a section for ADR-0005, and Codex rows in
    the layout, tech stack and contract surfaces.
  - `CONTRIBUTING.md`'s Versions section said nobody edits the version by hand
    after `v0.1.0`, which spec 006's version rule (Julien, 2026-12-07)
    overturned. It now gives the `0.2.0-pre.N` rule.
  - `README.md` changed in more places than AC 8 names, and it is copied into
    both packages, so `hosts/claude/README.md` changed too.
- **AC 5 reads paths through a table.** Codex `0.174.0` writes each skill's
  path as `r2/<skill>/SKILL.md`, with a "Skill roots" table that sets `r2` to
  the cache's `skills` folder.
- **AC 6, a listing.** The headless run also listed the empty run folder with
  `rg --files` before writing. It read no file there, so it is counted as the
  dossier's destination, not a read elsewhere.
- **AC 7.** Julien's session ran on 2026-12-08, in a tab opened the evening
  before. It showed jig's hook-approval messages each turn, and an MCP server
  from Julien's config wrote a log and an empty folder into the run folder.
  Neither comes from coaster. Julien did not try `$` or `/skills`, which the AC
  does not ask for.
- **Left in Julien's Codex home.** coaster stays installed from the branch
  `006-02-codex-install`, with `config.toml` backed up from before. Moving it
  to `main`, and deleting the branch, wait on Julien.
- **Guards added after the reviews (`9d2f1fa`).** The build now fails when the
  two source manifests' versions differ, and when a Codex skill's files do not
  rejoin to the Claude text, which replaces the one-off text check. A skill
  with nothing to split fails with an `ERROR:` line. A check that the Codex
  manifest holds AC 1's fields was not added, to keep line headroom: the build
  is 268 lines, and ADR-0005 bounds it under 300, so 006-03 has 31 left.
- **Review residuals left as they are.** A source manifest that is not valid
  JSON fails the build with a Python traceback, not an `ERROR:` line (craft,
  round 2). Nothing checks the Codex package beyond `--check`'s byte
  comparison, since Codex has no `plugin validate`; AC 4's install is the only
  check that Codex accepts it.
- **Tested only with a ref.** The installs used `--ref 006-02-codex-install`.
  The README's commands have no ref, so they install from `main` once the
  branch merges, and its "Codex CLI support is on `main`" holds from then.
  Codex choosing the root `.agents` marketplace over the root `.claude-plugin`
  one is shown on `0.174.0` only. `hosts/codex/.agents/plugins/marketplace.json`
  is built and drift-checked, but nothing installed from it.
- **Left for the release.** The release workflow's install note gives only
  Claude Code's commands. The release that ships the new hosts adds theirs;
  `docs/inbox.md` tracks it.
- **Version.** The two Claude `plugin.json` files went from `0.1.0` to
  `0.2.0-pre.1`, and the two Codex ones are new at `0.2.0-pre.1`. The later
  commits changed no package byte.
- **Spec 006 notes.** A1, A2, A3 and A5 gained dated outcome notes, as 006-01
  added its own, with ADR-0005's C1, C3 and C5 results. A dated note on the
  accepted record was possible too; the results went into the spec instead,
  beside 006-01's.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | Updated | Codex install commands, a Codex line under "Where it works", where Codex finds a skill's templates, `hosts/codex` in the layout, and "Not done yet" now names Copilot and the rest of the loop on Codex. Copied into both packages. |
| `docs/specs/README.md` | Regenerated | `workflow.py status-board` at each transition. |
| `docs/product-vision.md` | Updated | The deployment-shape line named only `hosts/claude`; it now says one generated package per host. |
| `docs/architecture.md` | Updated | A section for ADR-0005; `.codex-plugin/`, `.agents/plugins/` and `hosts/codex/` in the layout; the tech stack, module boundaries, coupling paragraph and contract surfaces cover the Codex package and its two marketplace files. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | No change | `CLAUDE.md` names no package or host. There is no `AGENTS.md`. |
| `docs/inbox.md` | Updated | One item for the release workflow's install note. Its two notes about `README.md` being copied into the package are already done. |
| `docs/refinement-todo.md` | No change | No decision was deferred. "Module boundaries" stays open: the Codex package adds no contract between skills. "Codex's `challenge` route" stays open for scope 3. |
| `docs/memory/**` | Updated | Two learnings in `learnings.md`: Codex installs a repository's `.agents` marketplace ahead of the legacy `.claude-plugin` one, and `0.174.0` lists skill paths through a roots table. |
| `docs/decisions/README.md` / ADR index | No change | No new decision record. `adr.py check-index` is clean. |
| `CONTRIBUTING.md` | Updated | The build writes more than one package, `--check` covers them and the root Codex marketplace file, release-please sets every `plugin.json`, and the Versions section gives the `0.2.0-pre.N` rule and the build's version guard. |
| `.github/` | Updated | release-please and the release check cover the Codex manifests. CI needs no change: `--check` covers Codex. |
| `.github/workflows/release.yml` install note | Deferred | It gives only Claude Code's install commands. Trigger: the release that ships the Codex and Copilot packages adds theirs. Tracked in `docs/inbox.md` (2026-12-08). |
| `docs/specs/006-codex-and-copilot-install/spec.md` | Updated | The frame critique's dated notes under Current state and A1; dated 006-02 outcome notes under A1, A2, A3 and A5, with ADR-0005's C1, C3 and C5 results. |
| `docs/decisions/adr-0005-three-host-packages.md` | No change | Its checks C1, C3 and C5 name 006-02. Accepted records are append-only (`docs/conventions.md`), so a dated note was possible; the results went into spec 006's A1 and A2 notes, beside 006-01's, and into the evidence instead. |
| `docs/releases/host-parity.md` | No change | Scope 1 is still in progress, with 006-03 left. |
