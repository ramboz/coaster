# Slice 006-02: install and capture on Codex CLI

Runs on 2026-12-07 and 2026-12-08, on Codex CLI `0.174.0`, against commit
`419a1dd` (`feat(codex): build coaster's Codex package from the same
source`), pushed as the branch `006-02-codex-install`. The package version is
`0.2.0-pre.1`. After the reviews, the build gained three guards (AC 1 and
AC 3). They changed no package byte, so the runs below hold for the final
package.

The raw logs are kept outside the repository, under `<runs>/006-02/`. Other
paths below are written `<home>` for the user's home and `<scratch>` for the
session's scratch folder.

## AC 1: the build makes the Codex package

`python3 scripts/build_host_packages.py` writes:

- `hosts/codex/plugins/coaster/`: `.codex-plugin/plugin.json` (a byte copy of
  the root `.codex-plugin/plugin.json`, with `name`, `version`,
  `description`, `author`, `homepage`, `repository`, `interface.displayName`
  and `interface.category`), `README.md`, `LICENSE`, and five skills. There is
  no `challenge` and no `agents/` folder.
- `hosts/codex/.agents/plugins/marketplace.json`, local source
  `./plugins/coaster`.
- The root `.agents/plugins/marketplace.json`, local source
  `./hosts/codex/plugins/coaster`. Both marketplace files come from one
  definition and differ only in the path.

Each Codex skill is the rendered Claude skill, split at its `## Packaged:`
headings. The sentence that replaces the rendered skill's packaged-sections
line names the files and says to read each whole before acting, in a plural
form (`capture`, `scout`) or a singular one (`frame`, `name`, `handoff`).

| Skill | `SKILL.md` | Packaged files |
|---|---|---|
| capture | 93 | `dossier-template.md` 113, `evidence-rules.md` 78 |
| scout | 177 | `research-brief-template.md` 57, `evidence-rules.md` 78 |
| frame | 107 | `lenses.md` 88 |
| name | 99 | `naming-template.md` 42 |
| handoff | 67 | `handoff-template.md` 68 |

Lines per file. None is over 200.

- **Same text as the Claude skills.** For each of the five, `SKILL.md` with the
  replaced sentence put back, followed by its files joined as the Claude render
  joins them, equals the rendered Claude `SKILL.md` byte for byte. The build
  checks this on every run, so `--check` in CI does too. In a scratch copy, a
  build changed to drop each section's last line fails with `ERROR: codex
  capture: the split files do not rejoin to the Claude text`
  (`ac1-guards.log`). In the same copy, a dummy skill with no packaged files
  fails with an `ERROR:` line saying it has no `## Packaged:` section to
  split, not a traceback.
- **The line limit.** In a scratch copy of the repository, 100 lines appended
  to `templates/dossier.md` make both `--check` and the build exit 1 with
  `ERROR: codex capture/dossier-template.md: 213 lines, over 200`
  (`ac1-line-limit.log`).
- **The build's size.** `scripts/build_host_packages.py` is 268 lines,
  standard library only, and compiles on Python 3.9. ADR-0005 bounds it
  under 300 lines, so 006-03's Copilot package has 31 left.
- **Hats.** None in the Codex package, as ADR-0005 says.
- **Category and policy.** Both marketplace files give coaster the category
  `Productivity` and the `policy` block jig, servo and shaper use. Those
  three use `Engineering` in their Codex marketplace files and manifests
  (`ac1-sibling-categories.log`, read on GitHub 2026-12-08). Before the build
  used the values, a throwaway plugin in a local marketplace, with the
  category `Productivity` and the version `0.2.0-pre.1`, installed into an
  isolated Codex home on `0.174.0`, and `codex plugin list` showed it at that
  version (`ac1-category-probe.log`). AC 4's install from GitHub shows the
  same for coaster.

## AC 2: the drift guard

From `ac2-drift.log`:

| Change | `--check` |
|---|---|
| none, the baseline | exit 0, `OK: hosts/claude, hosts/codex and the root marketplace file are in sync with source.` |
| one byte appended to `hosts/codex/plugins/coaster/skills/capture/dossier-template.md` | exit 1, names that file |
| after rebuilding | exit 0 |
| one byte appended to the root `.agents/plugins/marketplace.json` | exit 1, names that file |
| after rebuilding | exit 0 |

## AC 3: one version across hosts

- `0.2.0-pre.1` in `.claude-plugin/plugin.json`,
  `hosts/claude/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and
  `hosts/codex/plugins/coaster/.codex-plugin/plugin.json`. The only change in
  `hosts/claude` is that version line and the README.
- `.github/release-please-config.json` lists the two Codex manifests under
  `extra-files`. `.github/.release-please-manifest.json` stays at `0.1.0`,
  release-please's own record.
- `.github/workflows/release.yml` checks all four files against the release
  version.
- The build fails when the two source manifests' versions differ, so a missed
  bump fails CI before a release. In a scratch copy, `.codex-plugin/plugin.json`
  at `0.2.0-pre.2` with the Claude manifest at `0.2.0-pre.1` fails with
  `ERROR: plugin.json versions differ, bump them together` and both versions
  (`ac1-guards.log`).
- `claude plugin validate --strict hosts/claude` and
  `claude plugin validate --strict .claude-plugin/marketplace.json` pass.
- Codex took the pre-release version as given and cached the install under
  `0.2.0-pre.1` (AC 4).

## AC 4: install from GitHub in a fresh home

`CODEX_HOME` pointed at an empty scratch folder, with no sign-in
(`ac4-install.log`):

```text
codex plugin marketplace add ramboz/coaster --ref 006-02-codex-install
  Added marketplace `coaster` from https://github.com/ramboz/coaster.git#006-02-codex-install.
codex plugin add coaster@coaster
  Installed plugin root: <scratch>/r13/home/plugins/cache/coaster/coaster/0.2.0-pre.1
codex plugin list
  Marketplace `coaster`
  <scratch>/r13/home/.tmp/marketplaces/coaster/.agents/plugins/marketplace.json
  coaster@coaster  installed, enabled  0.2.0-pre.1  <...>/marketplaces/coaster/hosts/codex/plugins/coaster
```

All three exited 0. Codex read the root `.agents/plugins/marketplace.json`,
not the root `.claude-plugin/marketplace.json`, and installed from
`hosts/codex/plugins/coaster` at the branch.

The cached copy (`ac4-cache.log`):

- 15 files: `.codex-plugin/plugin.json`, `LICENSE`, `README.md`, and the five
  skills' `SKILL.md` and packaged files. No `challenge`.
- Its manifest says `0.2.0-pre.1`.
- `diff -r` against the built `hosts/codex/plugins/coaster` reports no
  difference. The log also holds each file's SHA-256.

## AC 5: the skills load

From a second empty folder, `codex debug prompt-input` in the same fresh home
(`ac5-prompt-input.json`) lists `coaster:capture`, `coaster:frame`,
`coaster:handoff`, `coaster:name` and `coaster:scout`, each with its
description, and no `coaster:challenge`.

`0.174.0` writes skill paths through a table, where 006-01 saw `0.133.0`
write them in full. Each coaster entry ends `(file: r2/<skill>/SKILL.md)`, and
the prompt's "Skill roots" table sets `r2` to
`<scratch>/r13/home/plugins/cache/coaster/coaster/0.2.0-pre.1/skills`. The
table also lists `r0` = `<home>/.agents/skills`, outside the isolated home, as
006-01 found.

## AC 6: `capture` writes a dossier, headless

coaster was installed into Julien's signed-in Codex home from the branch, with
the same two commands (`ac6-install-home.log`). The config gained only the
marketplace entry, with `source_type = "git"`, the repository URL and
`ref = "006-02-codex-install"`, and `[plugins."coaster@coaster"] enabled =
true` (`ac6-config.diff`). The cache was byte-identical to the build.

The run, from an empty scratch folder (`ac6-command.txt`, prompt in
`ac6-prompt.txt`):

```text
codex exec --skip-git-repo-check -C <scratch>/r13/run-capture --json \
  -m gpt-5.6-luna -c model_reasoning_effort="low" --sandbox workspace-write \
  "<prompt>" < /dev/null
```

The prompt gave a made-up idea, a shared booking board for a housing co-op's
cargo bike, with an answer to each of `capture`'s questions, and asked for the
dossier without questions. It exited 0. Every command in the log
(`ac6-capture.jsonl`, `ac6-summary.txt`):

| # | Command | Reads |
|---|---|---|
| 1 | `sed -n '1,240p' <home>/.codex/plugins/cache/coaster/coaster/0.2.0-pre.1/skills/capture/SKILL.md` | the whole 93-line file |
| 2 | `sed -n '1,260p' …/capture/dossier-template.md && sed -n '1,220p' …/capture/evidence-rules.md` | both files whole, 113 and 78 lines |
| 3 | `pwd; rg --files -g 'docs/**' -g 'AGENTS.md' \| sed -n '1,80p'` | a listing of the empty run folder |
| 4 | `mkdir -p docs/prospects/cargo-bike-booking-board` | none |
| 5 | a file change adding `docs/prospects/cargo-bike-booking-board/dossier.md` | none |

- Reads only in `capture`'s folder in the plugin cache, each to its last line.
  Command 3 lists the run folder, where the dossier goes, and reads no file.
- No failed read. 006-01's try at `<home>/.agents/skills/capture/SKILL.md` did
  not happen here.
- The dossier has all 24 of the template's headings (a copy is
  `ac6-dossier.md`).
- The model's closing message suggests `scout`, then says "A challenge round
  is available later if you ask for it", which the Codex package does not
  hold. ADR-0005 records this under Consequences, and the README says the
  Codex package has no `challenge` yet.

The home's settings, for spec A5: stderr warned that the thread is configured
to ask a human for approval, which `codex exec` rejects. No approval was
requested. The log also holds two notices that the home's
`[features].multi_agent` setting is deprecated, and stderr has warnings that
an MCP server from the home's config needs a sign-in. None comes from coaster.

## AC 7: Julien's interactive run

Julien ran `codex` in an empty folder, `<runs>/006-02/ac7`, on 2026-12-08, in
the signed-in home with coaster installed from the branch. The session log is
copied as `ac7-session.jsonl`. Settings from its turn context: `gpt-5.6-luna`
at low effort, sandbox `workspace-write` with network access off, and an
approval policy with sandbox, rule and skill approvals off and permission
requests and MCP elicitations on.

What Julien typed and saw:

1. "what coaster skills do you see?" The model listed the five skills, with no
   `challenge`.
2. "ok, run the capture". The model said it was using `coaster:capture`, asked
   for the idea, and offered `capture`'s four optional questions: who has the
   problem, what Julien wants out of it, known constraints, and anything
   similar.
3. Julien answered with a one-line made-up idea, then the other three answers.
4. The model wrote `docs/prospects/<slug>/dossier.md`, summarised what it had
   recorded and what was unstated, and suggested `scout`, then a challenge
   round on request.

- **Prompts.** No folder-trust prompt, no command approval and no write
  approval, with the home's sandbox, rule and skill approvals off, so a new
  user's home may prompt where this one did not (spec A5). The commands were the same as in AC 6: `SKILL.md`,
  `dossier-template.md` and `evidence-rules.md` from the plugin cache with
  the same 240-, 260- and 220-line windows, a listing of the run folder,
  `mkdir`, and a patch adding the dossier.
- **The dossier** has all 24 of the template's headings.
- **Hook messages.** Every turn showed "Hook failed — plugin contents changed;
  hook approval required". The home's hook trust records are all for
  `jig@jig` and for a local checkout's `.codex/hooks.json`. jig's cached plugin
  folder was rewritten when the session started, so its approved hashes no
  longer matched. coaster ships no hooks, and its install changed no hook
  record.
- **Files from the home's config.** An MCP server from the home's config wrote
  a log file and an empty `~/Desktop` folder into the run folder at session
  start. Neither comes from coaster.
- Julien asked for the skill in plain words and did not try a `$` mention or
  `/skills`.

A later turn in the same session asked how to re-approve hooks. It is about
jig's hooks, not part of this run.

## AC 8 and AC 9

- `README.md` gives the Codex install commands, says only `capture` has been
  run on Codex and that the Codex package has no `challenge` yet, and lists
  `hosts/codex` in the layout. `docs/architecture.md` adds ADR-0005's section,
  `hosts/codex`, `.codex-plugin/` and the two Codex marketplace files to the
  layout, module boundaries and contract surfaces. `CONTRIBUTING.md` says the
  build writes more than one package, and gives the `0.2.0-pre.N` rule.
- The term and path searches ran on the two commits before the branch push,
  and again on every commit and file the slice lands, the review records and
  this file included. The path, term and idea searches found nothing. The name
  search found only public repository links, the license line and
  `ramboz/<name>` in the spec.
  No dossier is committed; both run dossiers stay under `<runs>` and
  `<scratch>`.

## What stays in Julien's Codex home

- coaster, installed from the branch `006-02-codex-install`. The config is
  backed up from before the install.
