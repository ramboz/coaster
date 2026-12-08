---
status: READY_FOR_REVIEW
kind: spike
dependencies: []
last_verified:
frame_review: true
claimed_by: claude/trusting-blackburn-a5b423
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

**Findings:** _Filled during IN_PROGRESS._

**Outcome:** _Set at DONE. Expected: `ADR-0005 created; spec 006-02
unblocked`, with the fallbacks scopes 2 and 3 need named._

**DoR:**
- Julien approves this spec.
- Julien agrees to the model runs, which use his Codex and Copilot accounts: a
  few short headless runs per CLI, and one short interactive run per CLI that
  he drives.
- Julien agrees to install a throwaway plugin into his own Codex and Copilot
  homes for the signed-in runs, and to remove it afterwards (spec A4).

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
- [ ] All ACs pass, or the time-box ran out and the open parts are recorded
      as assumptions in the decision record.
- [ ] No package byte changed, so no version bump.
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

**Anti-horizontal-phasing check:** this slice ships nothing a user installs.
It is the spike the release plan puts risk-first, and its user-facing result
is the decision on what each host's package holds, which 006-02 and 006-03
then ship.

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
