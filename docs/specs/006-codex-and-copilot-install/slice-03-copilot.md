---
status: REVIEWED
dependencies: [006-02]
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
   writes `hosts/copilot/` as ADR-0005 and the siblings lay it out:
   - `.plugin/plugin.json`, with the Claude manifest's `name`, `description`,
     `version` and `author`, plus `"skills": ".github/skills"` and
     `"agents": ".github/agents"`;
   - `README.md` and `LICENSE`;
   - the six rendered skills under `.github/skills/`, byte copies of the
     Claude ones;
   - the three hats as `.github/agents/<hat>.agent.md`, rendered from the same
     source as Claude's, with `tools: view, glob, grep, web_search,
     web_fetch` and no model line.

   The shared hat brief gains ADR-0005's line: reply in one final message
   that holds the whole section. The build also writes the repository-root
   `.github/plugin/marketplace.json` that jig, servo and shaper commit, whose
   plugin source is the plain path `./hosts/copilot`, not `git-subdir`. Each
   skill's frontmatter holds only `name` and `description`, its name has no
   colon, and its description is at most 1024 characters.
2. **The drift guard covers it.** `--check` compares the Copilot package and
   the root `.github/plugin/marketplace.json` too. Changing one byte of a
   generated Copilot file makes it exit non-zero, and rebuilding makes it exit
   0 again.
3. **One version across hosts.** The package is a new pre-release under the
   spec's version rule, and every host's manifest reads the same version.
   release-please's config bumps the Copilot manifest, and the release
   workflow's version check includes it.
4. **Install from GitHub.** In a fresh Copilot home, `copilot plugin
   marketplace add ramboz/coaster#<ref>` with the slice's pushed branch, then
   `copilot plugin install coaster@coaster`, succeed. The plugin Copilot
   installed is the Copilot package, not the Claude one, which the root
   `.claude-plugin/marketplace.json` also names `coaster`: its files are
   byte-identical to `hosts/copilot` at the pushed ref. Copilot clones the
   marketplace into a cache in the user's home, outside `COPILOT_HOME`, so the
   fresh home is not isolated from it; the evidence records the clone's path
   and the commit it holds. If Copilot installs the Claude package instead,
   the layout reopens (spec A1), and a repository-subdirectory install,
   `copilot plugin install ramboz/coaster:hosts/copilot`, which Copilot marks
   deprecated, is only a stopgap.
5. **The skills load.** From a separate empty folder, `copilot skill list
   --json` shows all six skills with paths in the installed Copilot package.
   `plugin list` alone does not count.
6. **`capture` writes a dossier.** A headless run in Julien's signed-in
   Copilot home, in an empty scratch folder, with a made-up idea, writes
   `docs/prospects/<slug>/dossier.md` with every heading of the dossier
   template. Its events log meets AC 7's first two conditions for `capture`,
   and shows no read of a plugin file. AC 7's own `capture` run covers the
   tail quote.
7. **Every skill arrives whole.** A short headless run per skill has the model
   load it with the `skill` tool, then quote the skill's last line that is
   not a code fence or a table rule, without another tool call. A skill counts as delivered whole when its run's events
   log shows all of these:
   - `skill.invoked` carries content equal to the installed `SKILL.md` after
     its frontmatter, and `skill.context_delivered_ref` carries that
     content's SHA-256 as its content id, as in 006-01's `capture` run;
   - no large-output or saved-file notice, and no later read of a saved tool
     output;
   - the line the model quotes is that line of the file.

   The six runs are made twice: in Julien's signed-in home, and in a fresh
   `COPILOT_HOME` with only coaster installed, as 006-01's fresh-home runs
   were. Each run records its skill count, its skill-budget warning or the
   lack of one, and whether Copilot names any coaster skill as redacted. The
   fresh home may still see skills from `<home>/.agents/skills`, outside
   `COPILOT_HOME`, which 006-01 did not test for Copilot. Copilot warns of a 15,000-character skill
   prompt budget; whether it is per skill or shared, and whether it cuts the
   listing or the delivered bodies, is unknown. `scout`, at 15,766
   characters, is over it either way (ADR-0005's C6).
8. **Julien's run.** Julien runs `capture` interactively on Copilot, and the
   evidence records what Julien saw, including any prompt, the settings it
   ran under, and the commit the marketplace clone held (spec A3 and A5).
9. **The docs say what runs on Copilot.** `README.md` gives the Copilot install
   commands, says that only `capture` has been run on Copilot, and says that
   `challenge`'s hats do not run there yet. `docs/architecture.md` adds the
   Copilot package and its marketplace file to the module boundaries.
   `CONTRIBUTING.md` names the three packages.
10. **Nothing private ships.** The term and path searches pass on the new
    package and everything else this slice commits, and no dossier for another
    idea is committed.

### Verification scenario

**Preconditions:** 006-02 DONE. Copilot CLI 1.0.122 or later, the version
recorded. A scratch folder outside the repository for each run. A snapshot of
Julien's Copilot `settings.json` and `config.json` before coaster is installed
there, since `copilot plugin uninstall` only disables a plugin (spec A4). The
undo also removes coaster's clone from Copilot's marketplace cache. Each
signed-in run records the clone's commit and the plugin version it loaded.

**Invocation:** `--check`; `copilot plugin marketplace add` and `copilot plugin
install` in a fresh Copilot home, then `copilot skill list --json` from a
separate folder; headless runs in Julien's home, by the command 006-01
recorded, for `capture` and for each skill's delivery. AC 8 is Julien's
interactive run.

**Preserved behavior:** The Claude and Codex packages change only where the
README, the hat brief or the version changes. The Claude package still passes
`claude plugin validate --strict`, and 006-02's Codex install from GitHub still
works.

**Code revision / dirty-change identity:** the commit holding the rebuilt
package, with its version. *Observed:* `04ab49a`, pushed as the branch
`006-03-copilot-install`, package `0.2.0-pre.2`, run on Copilot CLI
`1.0.123-1` (Julien's run: `1.0.123-2`).

| Step | AC | Expected | Observed | Outcome | Evidence |
|------|----|----------|----------|---------|----------|
| 1 | 1, 2, 3 | Package, manifest, hats and marketplace file as specified; `--check` catches a one-byte change; one version everywhere | Six skills as byte copies, three `.agent.md` hats differing only in the tools line, the derived manifest, the root `.github/plugin/marketplace.json` with `./hosts/copilot`; descriptions 517 to 858 characters; the frontmatter and tools guards fail when broken; `--check` exit 1 naming a changed skill, hat and marketplace file, exit 0 after a rebuild; `0.2.0-pre.2` in all five manifests (`0.2.0-pre.3` after the review fixes), release-please and the release check cover the Copilot one | pass | [evidence](evidence/slice-03-copilot.md) |
| 2 | 4, 5 | Installs from GitHub in a fresh home; the installed plugin is the Copilot package, byte-identical; the clone's path and commit recorded; `skill list` shows six skills with its paths | `copilot plugin marketplace add ramboz/coaster#006-03-copilot-install` and `copilot plugin install coaster@coaster` exit 0; the installed copy is the Copilot package, `diff -r` clean; the clone in Copilot's cache at `04ab49a`; `skill list` shows the six with paths in the installed package | pass | [evidence](evidence/slice-03-copilot.md) |
| 3 | 6, 7 | A dossier with every template heading; no plugin-file read; every skill delivered whole, as AC 7 defines it, in Julien's home and in a fresh one | Headless run in Julien's home: `capture` delivered whole, no plugin-file read, one denied read of a personal file the home's instructions name, dossier with all 24 headings; twelve delivery runs, all six skills whole in both homes; the budget warning in Julien's home cuts the listing, not the bodies | pass | [evidence](evidence/slice-03-copilot.md) |
| 4 | 8 | Julien's run recorded | `/coaster:capture`, five questions through `ask_user`, dossier with all 24 headings; one read prompt from Julien's own instructions; the write passed by assisted approval; settings recorded | pass | [evidence](evidence/slice-03-copilot.md) |
| 5 | 9, 10 | Docs updated; searches clean | README, architecture and CONTRIBUTING updated; path, term and idea searches clean on what the slice commits | pass | [evidence](evidence/slice-03-copilot.md) |

**DoD:**
- [x] All ACs pass, and `scripts/build_host_packages.py --check` exits 0.
- [x] The package change is a new pre-release, and the Claude package still
      passes `claude plugin validate --strict`.
- [x] The term and path searches pass on everything this slice commits.
- [x] Reviewed by `reviewer` subagent. Reviewer prompt built by
      `review.py`.
- [x] Implementation review passed.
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
