---
status: DRAFT
dependencies: [006-02]
last_verified:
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

## Slice 006-03 — install and capture on Copilot CLI

**Goal:** A Copilot CLI user adds coaster's marketplace from GitHub, installs
coaster, and `capture` writes a correct dossier in an empty folder. The build
makes the Copilot package from the same source, and the README says what has
been run on Copilot.

**DoR:**
- 006-02 is DONE, so the build already writes more than one package.
- Julien agrees to the model runs on their Copilot account, to installing coaster
  into their Copilot home for them, and to pushing a branch so the install can
  come from GitHub.

**Acceptance Criteria:**

1. **The build makes the Copilot package.** `scripts/build_host_packages.py`
   writes `hosts/copilot/` with `.plugin/plugin.json` declaring its skills
   folder, the six rendered skills in that folder, and a repository-root
   `.github/plugin/marketplace.json` whose source is a plain path, not
   `git-subdir`. Each skill's frontmatter holds only fields Copilot accepts,
   its name has no colon, and its description is at most 1024 characters. The
   hat agents are handled as the decision record says.
2. **The drift guard covers it.** `--check` compares the Copilot package too,
   and a one-byte change to a generated Copilot file makes it exit non-zero.
3. **One version across hosts.** The package is a new pre-release, every
   host's manifest reads the same version, release-please's config bumps the
   Copilot manifest, and the release workflow's version check includes it.
4. **Install from GitHub.** In a fresh Copilot home, `copilot plugin
   marketplace add` with coaster's repository at the slice's pushed ref, then
   `copilot plugin install coaster@coaster`, succeed, and the installed skill
   files are byte-identical to the built ones.
5. **The skills load.** From a separate empty folder, `copilot skill list`
   shows all six skills with plugin paths. `plugin list` alone does not count.
6. **`capture` writes a dossier.** A headless run in Julien's signed-in
   Copilot home, in an empty scratch folder, with a made-up idea, writes
   `docs/prospects/<slug>/dossier.md` with every heading of the dossier
   template. Its log shows no read of a plugin file, and the `skill` tool
   delivered `capture`'s whole `SKILL.md`, as in 006-01.
7. **Julien's run.** Julien runs `capture` interactively on Copilot, and the
   evidence records what Julien saw, including any prompt (spec A3).
8. **The docs say what runs on Copilot.** `README.md` gives the Copilot install
   commands and says that only `capture` has been run on Copilot.
   `docs/architecture.md` adds the Copilot package and its marketplace file to
   the module boundaries.
9. **Nothing private ships.** The term and path searches pass on the new
   package and everything else this slice commits, and no dossier for another
   idea is committed.

### Verification scenario

**Preconditions:** 006-02 DONE. Copilot CLI 1.0.122 or later, the version
recorded. A scratch folder outside the repository for each run.

**Invocation:** `--check`; `copilot plugin marketplace add` and `copilot plugin
install` in a fresh Copilot home, then `copilot skill list --json` from a
separate folder; a headless `capture` run in Julien's home, by the command
006-01 recorded. AC 7 is Julien's interactive run.

**Preserved behavior:** The Claude and Codex packages change only where the
README or the version changes. The Claude package still passes `claude plugin
validate --strict`, and 006-02's Codex install still works.

**Code revision / dirty-change identity:** the commit holding the rebuilt
package, with its version.

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1, 2, 3 | Package, manifest and marketplace file as specified; `--check` catches a one-byte change; one version everywhere | _not run_ | _not-run_ | |
| 2 | 4, 5 | Installs from GitHub in a fresh home; `skill list` shows six skills with plugin paths | _not run_ | _not-run_ | |
| 3 | 6 | A dossier with every template heading; no plugin-file read | _not run_ | _not-run_ | |
| 4 | 7 | Julien's run recorded | _not run_ | _not-run_ | |
| 5 | 8, 9 | Docs updated; searches clean | _not run_ | _not-run_ | |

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
- [ ] Primer hygiene per spec 025-01 rule: this slice closes the spec, so
      check `CLAUDE.md` and compress or drop the spec's Active-specs entry.

**Anti-horizontal-phasing check:** after this slice, a Copilot CLI user can
install coaster from GitHub and start a dossier with `capture`, as Claude Code
and Codex users can.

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
