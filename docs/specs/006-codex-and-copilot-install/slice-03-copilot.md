---
status: DONE
dependencies: [006-02]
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
- [x] Primer hygiene per spec 025-01 rule: this slice closes the spec, so
      check `CLAUDE.md` and compress or drop the spec's Active-specs entry.
      Done: `CLAUDE.md`'s Active specs list has no entry for spec 006, so
      nothing to compress.

**Anti-horizontal-phasing check:** after this slice, a Copilot CLI user can
install coaster from GitHub and start a dossier with `capture`, as Claude Code
and Codex users can.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

- **The frame critique changed the ACs before work started.** Round 1 found
  that a run log showing the `skill` result to its end did not prove the model
  received the whole skill, so AC 7 could not fail. AC 7 now checks what
  Copilot records as sent: the content in `skill.invoked` and its SHA-256 in
  `skill.context_delivered_ref`. It runs in a fresh home too, and treats the
  skill budget as unknown. AC 4 names its fallback and records the clone, and
  the spec's A1 and A2 gained dated notes. Round 2's notes changed the tail
  line AC 7 asks for and had each run record its skill count. Julien had
  approved the slice before the critique; the changes tighten its checks, so
  the slice went ahead on that approval.
- **No third source manifest.** The Copilot `.plugin/plugin.json` is derived
  from the Claude one: its `name`, `description`, `version` and `author`, with
  `skills` and `agents` added. Codex has its own root
  `.codex-plugin/plugin.json`, but Copilot's manifest holds only fields the
  Claude one already has, so a source file of its own would repeat them.
  release-please still sets its version, and the build's version guard reads
  the two source manifests.
- **The hat brief's new line changes the Claude package too.** AC 1 puts
  ADR-0005's line, "Give your whole section in one final message", in the
  shared `skills/challenge/hat-agent.md`, so the three Claude hats changed with
  the Copilot ones. `challenge` was not re-run on Claude Code: the line asks for
  what Claude Code's agents already return, one final message.
- **The build is 297 lines.** ADR-0005's C3 bounds it under 300. The Copilot
  render first took it to 306. A shorter docstring, shared constants, the
  manifests loaded once and one helper folded into another brought it to 296
  at `04ab49a`. The review fixes added one line. With 2 lines left, the next
  host feature meets ADR-0005's kill criterion first, so
  `docs/refinement-todo.md` now holds "The build's line bound", to decide
  before the next spec that changes the build.
- **A frontmatter guard beyond AC 1's words.** AC 1 states Copilot's limits;
  the build enforces them. It fails when a skill's frontmatter holds anything
  but `name` and a folded `description`, when the name has a colon, or when the
  description is over 1024 characters, which Copilot rejects: a personal skill
  in Julien's home over that length did not load (AC 8). coaster's
  descriptions are 517 to 858 characters.
- **Install syntax and cache.** Copilot pins a branch as `owner/repo#<ref>`. A
  probe at the frame, with a ref that does not exist, showed Copilot passing it
  to `git clone --branch` (`<runs>/006-03/frame-ref-probe.log`). The clone goes
  to a cache in the user's home, outside `COPILOT_HOME`, as the frame expected.
  Copilot read the root `.github/plugin/marketplace.json`, not the
  `.claude-plugin` one, and installed the Copilot package.
- **Copilot updated itself during the slice.** The installs, the fresh-home
  runs and the first run in Julien's home were on `1.0.123-1`; the other five
  runs in that home, AC 6's run and Julien's run were on `1.0.123-2`. The
  results matched across the two.
- **One model.** Every run used `gpt-6.1-sol`, which a managed setting on
  Julien's account imposes in place of the CLI's default. AC 7's result, and
  ADR-0005's C6, hold on that model; another model was not tried.
- **The skill budget, found.** It is shared across a home's skills and cuts
  their descriptions in the system prompt, not the skills it delivers. In
  Julien's home of 63 skills, `scout`, `frame`, `name` and `handoff` were listed
  by name only, so they may fire less often on their own there. Scope 2 runs
  those skills on Copilot and inherits this.
- **AC 7's checker, fixed after the compliance review.** Its first version
  looked for the budget warning in the `.err` file, where Copilot does not
  write it, so its summaries showed none. It now reads the stdout log and the
  system prompt, and was re-run on the same logs; the first summaries are
  kept. The evidence's conclusion did not change.
- **AC 8, the slash command.** Julien started `capture` with
  `/coaster:capture`, which Copilot offers for each plugin skill. The README's
  Copilot section now names it, after the craft review.
- **AC 8, permissions.** The session ran in Copilot's "Assisted Permissions"
  mode, which passed the dossier write without asking. A user in the default
  mode is expected to be asked first, as the headless runs needed an
  `--allow-tool` rule for it; that mode was not tried. The one prompt Julien
  saw, and the denied read in AC 6, were for a personal file that Julien's own
  `copilot-instructions.md` names. jig's hooks wrote `.claude/` and `.jig/`
  files into both run folders, and an MCP server from Julien's config wrote a
  log; none comes from coaster.
- **Docs beyond AC 9.** `README.md` also changed its status line, its "Where it
  works" list, a sentence on where each host finds a skill's templates, its
  layout and "Not done yet". `docs/architecture.md` gained Copilot rows in the
  layout, tech stack, ADR-0005 section, coupling paragraph and contract
  surfaces, and its ADR-0003 section now calls the hat brief the hats' shared
  brief. `CONTRIBUTING.md` names the 1024-character limit the build enforces.
  `README.md` is copied into all three packages.
- **Review fixes after the runs.** The three reviews found stale lines in
  `README.md`, `docs/architecture.md` and `CONTRIBUTING.md`, and the build now
  copies `README.md` and `LICENSE` by name and keeps only the manifest's four
  keys. `README.md` changed, so the packages moved from the tested
  `0.2.0-pre.2` to `0.2.0-pre.3`, which differs from it only in `README.md` and
  the version. The guards were run again on the changed build.
- **Version.** All five manifests went from `0.2.0-pre.1` to `0.2.0-pre.2` for
  the runs, the Copilot one new, then to `0.2.0-pre.3` for the review fixes.
- **Review residuals left as they are.** The frontmatter guard's three
  conditions share one line and one message, for the line bound. That
  release-please rewrites the derived Copilot manifest byte for byte as the
  build writes it is assumed, as for the other package copies; the first
  release PR's `--check` confirms it.
- **Tested only with a ref.** The installs used `#006-03-copilot-install`. The
  README's commands have no ref, so they install from `main` once the branch
  merges.
- **Left in Julien's Copilot home.** coaster stays installed from the branch,
  at `0.2.0-pre.2`, with Copilot's clone of it in the cache. `settings.json`
  and `config.json` are snapshotted from before the install, outside the
  repository. Moving the install to `main`, or removing it and restoring the
  snapshot, and deleting the branch wait on Julien.
- **Spec 006 notes.** A1 to A5 gained dated 006-03 notes, with ADR-0005's C1
  and C6 results. C2, a Copilot hat in an installed package, is scope 3's. The
  results went into the spec and the evidence, as 006-02's did, not into the
  accepted record.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | Updated | Copilot install commands and `/coaster:capture`, a Copilot line under "Where it works", the status line, where Copilot finds a skill's templates, `hosts/copilot` in the layout, the hats sentence, and "Not done yet" now names the rest of the loop on Copilot. Copied into all three packages. |
| `docs/specs/README.md` | Regenerated | `workflow.py status-board` at each transition. |
| `docs/product-vision.md` | Updated | The deployment-shape line now names `hosts/copilot` with `hosts/claude` and `hosts/codex`. |
| `docs/architecture.md` | Updated | `.github/plugin/` and `hosts/copilot/` in the layout; the tech stack, ADR-0005 section, module boundaries, coupling paragraph and contract surfaces cover the Copilot package, its derived manifest and its marketplace file; the hat brief is the hats' shared brief. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | No change | `CLAUDE.md` names no package or host, and its Active specs list has no entry for spec 006. There is no `AGENTS.md`. |
| `docs/inbox.md` | Updated | The release workflow's install-note item now names Copilot's commands too. |
| `docs/refinement-todo.md` | Updated | New: "The build's line bound", to decide before the next spec that changes the build. "Copilot hats in parallel" and "What Copilot's always URL answer saves" stay open for scopes 3 and 2. "Module boundaries" stays open: the Copilot package adds no contract between skills. |
| `docs/memory/**` | Updated | Three learnings in `learnings.md`: Copilot pins a marketplace branch with `#` and clones it outside `COPILOT_HOME`; a Copilot skill's delivery is checked in the session's events, and the skill budget cuts the listing, not the bodies; Copilot skips a skill whose description is over 1024 characters. |
| `docs/decisions/README.md` / ADR index | No change | No new decision record. `adr.py check-index` is clean. |
| `CONTRIBUTING.md` | Updated | The build writes three packages, `--check` covers both root marketplace files, the build fails on a description over 1024 characters, the release step and Versions section name the derived Copilot manifest. |
| `.github/` | Updated | The generated root `.github/plugin/marketplace.json` is new; release-please and the release check cover the Copilot manifest. CI needs no change: `--check` covers Copilot. |
| `.github/workflows/release.yml` install note | Deferred | It gives only Claude Code's install commands. Trigger: the release that ships the Codex and Copilot packages adds theirs. Tracked in `docs/inbox.md` (2026-12-08). |
| `docs/specs/006-codex-and-copilot-install/spec.md` | Updated | Dated 006-03 notes under A1 to A5, with ADR-0005's C1 and C6 results. |
| `docs/decisions/adr-0005-three-host-packages.md` | No change | C1 and C6 hold for Copilot and C3 at 297 lines; the results went into spec 006's notes and the evidence, as 006-02's did. C2 stays with scope 3. Accepted records are append-only; a change to the line bound would supersede it (`docs/refinement-todo.md`). |
| Slice sources: `scripts/build_host_packages.py`, `skills/challenge/hat-agent.md`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` | Updated | The slice's own change, recorded in the deviation log: the Copilot render and guards, the hat brief's line, and the version. The generated `hosts/` files follow from them and from `README.md`. |
| `docs/releases/host-parity.md` | No change | Scope 1 is complete with this slice. The plan records scope, not progress, and its status stays `candidate` until Julien decides. |
