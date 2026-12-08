---
status: IN_PROGRESS
dependencies: [006-01]
last_verified:
frame_review: true
arch_review: true
claimed_by: claude/trusting-blackburn-a5b423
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
| 4 | 7 | Julien's run recorded | Julien's interactive run: no trust, command or write prompt; the same reads; dossier with all 24 headings; jig's hook-approval messages, not coaster's | pass | [evidence](evidence/slice-02-codex.md) |
| 5 | 8, 9 | Docs updated; searches clean | README, architecture and CONTRIBUTING updated; path, term and idea searches clean on what the slice commits | pass | [evidence](evidence/slice-02-codex.md) |

**DoD:**
- [ ] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [ ] The package change is a new pre-release, and the Claude package still
      passes `claude plugin validate --strict`.
- [ ] The term and path searches pass on everything this slice commits.
- [ ] Reviewed by `reviewer` subagent. Reviewer prompt built by
      `review.py`.
- [ ] Implementation review passed.
- [ ] Deviation log produced under this slice heading.
- [ ] Reconciliation sweep produced under this slice heading.
- [ ] Reconciliation review passed.
- [ ] `docs/refinement-todo.md` updated if any decisions were
      deferred during the slice.

### Close-out (post-DONE)

These items can only be ticked AFTER the final `RECONCILED → DONE`
transition. Slice-land's `check_dod` (slice 009-01) excludes them
from the count.

- [ ] `docs/specs/README.md` regenerated by `workflow.py status-board`.
      Notes column receives any load-bearing per-slice invariant
      (it's preserved across regen).
- [ ] Primer hygiene per spec 025-01 rule: the spec is still in flight after
      this slice, so the Active-specs entry stays.

**Anti-horizontal-phasing check:** after this slice, a Codex CLI user can
install coaster from GitHub and start a dossier with `capture`.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

_Filled at reconciliation._

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | _TBD_ | _Filled at reconciliation._ |
| `docs/specs/README.md` | _TBD_ | _Filled at reconciliation._ |
| `docs/product-vision.md` | _TBD_ | _Filled at reconciliation._ |
| `docs/architecture.md` | _TBD_ | _Filled at reconciliation._ |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | _TBD_ | _Filled at reconciliation._ |
| `docs/inbox.md` | _TBD_ | _Filled at reconciliation._ |
| `docs/refinement-todo.md` | _TBD_ | _Filled at reconciliation._ |
| `docs/memory/**` | _TBD_ | _Filled at reconciliation._ |
| `docs/decisions/README.md` / ADR index | _TBD_ | _Filled at reconciliation._ |
