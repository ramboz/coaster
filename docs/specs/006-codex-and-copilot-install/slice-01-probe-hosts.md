---
status: DONE
owner_review: false
kind: spike
dependencies: []
last_verified: 2026-12-07
frame_review: true
---

<!-- jig self-defining vocabulary (soft, forward-only): expand each acronym on
     first use and link the term to docs/memory/glossary.md (or jig's lexicon).
     See docs/workflow.md "Self-defining vocabulary". -->

<!-- jig grounding (spec 064-02 / ADR-0020): ground factual claims about
     runnable surfaces by probe first (run it / read source) or a citation,
     else mark them as assumptions in the spec's `## Assumptions` section —
     never assert an unverified claim as fact. -->

## Slice 006-01 — probe agents and web tools on both CLIs

**Goal:** Learn, on Codex CLI and Copilot CLI, whether a plugin's skill can
search the web and fetch a page with no code in the plugin, and what
restriction each host can give challenge's hats, and what the user sees when
either happens. The answers go into a decision record on how the build makes
three packages, and into what scopes 2 and 3 can expect.

**Question:** On Codex CLI 0.133.0 and Copilot CLI 1.0.122, can a plugin's
skill search the web and fetch a page with built-in tools, what does the user
see on the first fetch from a site, and which way of running a hat meets
ADR-0003's kill criteria on each host?

**Time-box:** Half a session, model runs included. If it runs out, the slice
records what is known, and the open parts become assumptions in the decision
record.

**Findings:** Details and tags are in the
[evidence](evidence/slice-01-probe-hosts.md). Codex ran `0.133.0`, then
`0.174.0` once signed in. Copilot ran `1.0.122-0`, then `1.0.123-1`.

- **Discovery.** Both CLIs install a plugin from a local marketplace into
  an empty home, with no sign-in, and list its skill:
  - Codex copies the plugin into its cache and names the skill
    `coaster-probe:coaster-probe`.
  - Copilot reads the plugin in place.
- **Skill use.** A user calls the skill by name on both hosts.
  - Codex's model reads the `SKILL.md` with a shell command, because there
    is no skill tool. It opened each file with a 240- or 260-line read, or
    with `cat` in two of the probe skill's runs. A rendered `capture` of 286 lines
    lost the end of its evidence rules that way, even with a line asking for
    a whole read. Split into a short `SKILL.md` and two files it names, each
    under the window, the same text was read whole.
  - Copilot's `skill` tool delivers the whole file, the rendered `capture`
    included.
- **Search and fetch.** Both hosts search and fetch with built-in tools and
  no shell command.
  - Codex used one web tool with `search`, `open_page` and `find_in_page`, and
    asked nothing before an interactive fetch.
  - Copilot's `web_fetch` is denied headless unless the site is given with
    `--allow-url`, even with `allow_all_urls` in config. Interactively, an
    assisted-approval judge let the user's own fetch through and sent the
    hat's fetch to Julien.
  - What an "always" answer saves was not observed. ADR-0005 carries it as
    an assumption.
- **Math markup.** Codex quoted arXiv's "1 to 7 skills (median 2)" correctly,
  with TeX `$…$` around the numbers. Copilot's default fetch doubled them,
  as Claude Code's does, and the model got them right only by fetching again
  with `raw: true`.
- **Hats on Copilot.** A plugin agent started from the skill with `task`
  met the kill criteria checked:
  - it called only tools on its `tools:` list, and, asked for a shell
    command and a write, said it had no tool for either;
  - it read nothing in the plugin's folder;
  - it ran on the session's model, with its file's body as its system
    prompt.

  The skill receives only the agent's last message. An agent file naming a
  tool Copilot does not offer, such as `fetch`, raises no error, and the
  log's list of the agent's tools echoes the file. Only a call shows that the
  agent has a tool.
- **Hats on Codex.** Codex does not start a plugin's agent. A user-installed
  agent starts, but `sandbox_mode = "read-only"` let it run `ls` and `cat`
  and read the plugin's `SKILL.md`. Its write was refused. No way to run a
  hat inside Codex meets ADR-0003's criteria. The paste-in prompts are the
  only way seen that keeps a hat off the shell.
- **Julien's homes.** Copilot's is back to its snapshot. In Codex the probe
  is gone. The changes Julien made in Codex's terminal UI (TUI) during the
  spike stay:
  - the default model;
  - a trusted scratch folder, removed afterwards at Julien's request;
  - trust for two of jig's hooks.

**Outcome:** ADR-0005 created; spec 006-02 unblocked. Julien accepted
ADR-0005 on 2026-12-07. Scopes 2 and 3 need these fallbacks:

- Codex's skills are split into a short `SKILL.md` and the packaged files it
  names, and Codex run checks allow reads in the skill's own folder.
- The Codex package leaves `challenge` out. It waits for a later release,
  unless scope 3 adds it back with the paste-in prompts as its route there.
- Headless Copilot runs that fetch pass `--allow-url` for each site, and a
  fresh home needs a write grant for `capture`.
- On Copilot, `scout` needs a raw fetch to quote a page with math markup.

**DoR:**
- ✅ Julien approved this slice on 2026-12-07 ("Approve, start 006-01"),
  after its frame critique passed.
- ✅ The same answer covers the model runs on their Codex and Copilot accounts:
  a few short headless runs per CLI, and one short interactive run per CLI
  that Julien drives.
- ✅ It also covers installing a throwaway plugin into their own Codex and
  Copilot homes for the signed-in runs, removed afterwards (spec A4).

**Acceptance Criteria:**

1. **Discovery in a fresh home.** A throwaway plugin in the scratchpad,
   outside the repository, holds one skill and one agent, in each host's
   agent format (jig's `.toml` files for Codex, an `.agent.md` for
   Copilot). Each CLI installs it from a local marketplace into an
   isolated home, with no sign-in, and the skill is listed from an empty
   folder. The evidence records the commands and the files each CLI writes.
2. **What the signed-in runs ran under.** Before any signed-in run, the
   evidence lists what in Julien's homes could change a finding: installed
   plugins and marketplaces, Codex's agents folder and config, Copilot's URL
   grants and trusted folders. Every finding below is tagged "host lacks it",
   "not observable headless" or "depends on config".
3. **Skill use.** For each CLI, a headless signed-in run uses the skill, and
   the evidence records how a user calls it by name.
4. **Search and fetch.** For each CLI, a headless run shows whether the skill
   can search the web, and fetch a given page, with built-in tools and no
   shell command. In Julien's interactive run, the first fetch from a site
   shows what the user is asked, and the evidence records what an "always"
   answer saves, and where.
5. **A page with math markup.** Each CLI fetches the arXiv page behind
   coaster's `S-06` entry, and the evidence records whether the numbers come
   back doubled, as they do through Claude Code's fetch
   (`docs/refinement-todo.md`, "Grounding through a relayed fetch").
6. **A way to run the hats, per host.** For each CLI, the evidence ranks the
   ways a hat could run against ADR-0003's kill criteria and the no-code
   no-go: an agent bundled in the plugin; a built-in subagent given the hat's
   rules in its prompt; an agent the user installs apart from the plugin; the
   skill writing an agent file into the user's home; and `challenge`'s
   paste-in prompts. It records what restriction each way gives, whether a
   tool list or a sandbox mode, and whether a hat could still run a shell
   command or write. On Copilot, Julien's interactive run has the skill start
   the bundled agent, as `challenge` would, and the agent tries a tool
   outside its list. The evidence records whether the skill gets the agent's
   reply back, and what the run shows of the agent's system prompt and model,
   which ADR-0003's kill criteria check. On Codex, the docs say plugins bundle
   no agents (spec, Current state). Julien's interactive run tries to start
   the plugin's agent, next to a control agent placed in the home's own
   agents folder for the run, which the same run does start. A Codex result
   seen only without sign-in is tagged "not observable headless".
7. **Julien's homes are back as they were.** The throwaway marketplace and
   plugin are removed with each CLI's own commands, and a before-and-after
   listing of each CLI's config files shows nothing else changed, or names
   what remains.
8. **The outcome is written up.** The Findings and Outcome blocks are filled.
   A decision record on how the build makes three packages, including what
   each host gets for the hats, is drafted as `Proposed` for Julien, with this
   slice's evidence as its grounding. A finding tagged "not observable
   headless" with no interactive result stays open there, and is not treated
   as "host lacks it". The evidence file is
   `evidence/slice-01-probe-hosts.md`.

**DoD:**
- [x] All ACs pass, or the time-box ran out and the open parts are recorded
      as assumptions in the decision record.
- [x] No package byte changed, so no version bump.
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

**Anti-horizontal-phasing check:** this slice ships nothing a user installs.
It is the spike the release plan puts risk-first, and its user-facing result
is the decision on what each host's package holds, which 006-02 and 006-03
then ship.

### Deviation log (after reconciliation)

The original spec is preserved above. Implementation notes:

- **The CLIs updated mid-spike.** The Question names Codex `0.133.0` and
  Copilot `1.0.122`. The runs used:
  - Codex `0.133.0` for discovery, then `0.174.0` for every signed-in run;
  - Copilot `1.0.122-0` for discovery, `who` and `search`, then `1.0.123-1`.

  The evidence pins each finding to its version.
- **Models.**
  - Codex runs passed `gpt-5.6-luna` at low effort, because Julien's
    account refused the configured default.
  - Every Copilot run used the model an account policy set, `gpt-6.1-sol`.
- **The probe agent file changed.** The first Copilot agent listed `fetch`,
  the tool name jig maps `WebSearch` to. The first headless hat run used that
  file, and the agent had no web search tool. The file was changed to
  `web_search, web_fetch`, with a fifth step, for the later runs. The evidence
  reports both.
- **AC 2, the tags.** A working result that a setting listed in AC 2 could
  explain carries `[depends on config]`, as Codex's and Copilot's search do.
  Some working results carry no tag: AC 1's discovery, Codex's fetch,
  Copilot's `skill` tool, and most of the Copilot hat bullets. No listed
  setting was seen to bear on them, so none of the three tags fits. The
  Copilot MCP server and hooks counts were taken after AC 7's removal, since
  the probe touched neither.
- **AC 4, the "always" answer.** Not observed. The answer Julien gave was not
  captured at the time, and nothing was saved on disk. The slice's time-box
  had run out, so ADR-0005 carries it as assumption C7, as the time-box
  clause allows.
- **AC 4, the interactive Copilot run.** It used a fresh, signed-in home,
  where the account's policy set the permission mode, not Julien's own home.
- **AC 6, the interactive Codex try.** Julien's interactive Codex run did not
  start the agents. The signed-in headless runs had already shown the control
  agent starting and the plugin's agent missing, so the interactive run
  checked the first-fetch prompt instead.
- **AC 6, a tool list on Codex.** No tool-list key was tried. ADR-0005 carries
  it as assumption C4.
- **AC 6, a tool outside the Copilot hat's list.** Asked to run `ls` and to
  create a file, the hat said it had no tool for either, and made no call. No
  refused call was seen, so the restriction is inferred from that answer and
  from a log with no other call. ADR-0005's kill criterion on a call outside
  the list guards it in later runs.
- **More runs, beyond the ACs and past the time-box.** After ADR-0005's frame
  critique, four runs checked whether a rendered skill reaches each host's
  model whole:
  - three `capture` runs on Codex, from a scratch folder's skills directory,
    so Julien's home was not changed;
  - one delivery check on Copilot, in the fresh home, where both of
    `capture`'s writes were refused for want of a write grant. The skill's
    delivery, not the dossier, was what it checked.

  They led ADR-0005 to split Codex's skills into files of under 200 lines.
  Leaving `challenge` out of the Codex package came from the frame
  critique's other finding: `challenge` has no route for its hats on Codex.
- **AC 7, Copilot.** `copilot plugin uninstall` only disabled the local
  plugin. `settings.json` was restored from the snapshot, after a check that
  the probe's entry was the only difference.
- **AC 7, Codex.** Changes Julien made in Codex's terminal UI during the
  spike stay, and are named in the evidence:
  - the default model;
  - a trusted scratch folder, removed afterwards at Julien's request;
  - trust for two of jig's hooks.
- **Downstream edits.** This slice changed specs it does not own:
  - slice 006-02's AC 1, AC 5, AC 6 and AC 8, and its verification
    table, to match ADR-0005's Codex layout;
  - slice 006-03's AC 6, to check the delivered skill;
  - a dated note under spec assumption A2;
  - pronouns for Julien in both slices' DoR and AC 7;
  - spec 006's assumptions A3 and A4 and its Current state, with dated
    notes on what 006-01 saw.

  This slice's own DoR was reworded when Julien approved it: one approval
  now covers the slice, the model runs and the throwaway plugin.
- **No package byte changed,** so there is no version bump.

### Reconciliation sweep

| Artifact | Disposition | Rationale |
|----------|-------------|-----------|
| `README.md` | no-op | Nothing a user installs changed. 006-02 and 006-03 add the Codex and Copilot install. |
| `docs/specs/README.md` | updated | Regenerated by `workflow.py status-board`. |
| `docs/product-vision.md` | no-op | The vision already puts Codex and Copilot CLI after Claude Code. |
| `docs/architecture.md` | no-op | The Codex and Copilot packages enter the module boundaries when 006-02 and 006-03 build them. |
| Primer surfaces: `CLAUDE.md` / `AGENTS.md` / scaffold templates | no-op | Spec 006 stays in flight, and the primer lists no per-slice state. |
| `docs/inbox.md` | no-op | No new parked idea. The open items went to refinement-todo. |
| `docs/refinement-todo.md` | updated | The `S-06` note now says what each host returned. New entries: Codex's `challenge` route, Copilot hats in parallel, and what Copilot's "always" URL answer saves, each with a resolution trigger. |
| `docs/memory/**` | updated | Five learnings: Codex reads only the start of a long skill; Copilot's default fetch doubles math-markup numbers too; a Copilot agent's tool names are not checked; `codex exec` waits on stdin; Copilot's plugin uninstall only disables a local plugin. |
| `docs/decisions/README.md` / ADR index | updated | ADR-0005 added, and regenerated after Julien accepted it; `adr.py check-index` is clean. |
| `docs/decisions/adr-0005-three-host-packages.md`, `reviews/adr-0005-frame-critique.md` | updated | The decision record this spike drafts, revised after both frame-critique rounds, and its passing frame-critique record. Julien accepted it on 2026-12-07, after the slice's reviews passed. |
| `docs/decisions/adr-0001-rendered-claude-package.md`, `adr-0003-hats-as-plugin-agents.md` | updated | On ADR-0005's acceptance: the build's 200-line, Claude-only bound struck and dated in both, ADR-0003's last kill criterion read against 300 lines, a dated note that Codex skills read their own files at runtime, and an "Amended by" line in each Status. |
| `evidence/slice-01-probe-hosts.md`, `reviews/slice-01-*.md` | updated | The spike's evidence, and the compliance and craft verdicts. The frame-critique record is from the spec's drafting. |
| `docs/specs/006-codex-and-copilot-install/spec.md`, `slice-02-codex.md`, `slice-03-copilot.md` | updated | Dated notes under A2, A3, A4 and Current state; 006-02's and 006-03's ACs follow ADR-0005 (deviation log, "Downstream edits"). |
