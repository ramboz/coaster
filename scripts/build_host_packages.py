"""Build coaster's committed host packages: `hosts/claude`, `hosts/codex`, `hosts/copilot`.

Source is host-neutral Markdown: skills name packaged files by relative path.
The installed plugin cannot read those paths without a permission grant, so
each rendered SKILL.md carries the full text of its files under `## Packaged:`
headings. challenge's three hats are rendered as plugin agents (ADR-0003), each
carrying the same parts its skill does. The package ships no scripts
(ADR-0004), so a skill with a `scripts/` folder fails the build.

The Codex package (ADR-0005) carries five skills, without challenge and its
agents. Each is the same rendered text, split: `SKILL.md` keeps the part
above the first `## Packaged:` heading, and each packaged section becomes a
file beside it that the skill tells the model to read whole. The Copilot
package carries the Claude skills and hats as they are, the hats with
Copilot's tool names. The build also writes each host's marketplace files,
and `--check` rebuilds all of it into a scratch folder and compares it with
the committed files, naming each file that drifted.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGEN = "python3 scripts/build_host_packages.py"
SKIP = {"__pycache__", ".DS_Store"}

# file -> (heading title, fenced). Templates are fenced so their own code
# fences cannot break out; shared rules are pasted as text.
FILES = {
    "templates/dossier.md": ("dossier template", True),
    "templates/research-brief.md": ("research brief template", True),
    "templates/challenge-round.md": ("challenge round template", True),
    "templates/naming.md": ("naming template", True),
    "templates/handoff.md": ("handoff template", True),
    "skills/_shared/evidence.md": ("evidence rules", False),
    "skills/_shared/lenses.md": ("lenses", False),
    "skills/_shared/hats.md": ("hats", False),
}
# Which packaged files each skill carries.
SKILL_FILES = {
    "capture": ["templates/dossier.md", "skills/_shared/evidence.md"],
    "scout": ["templates/research-brief.md", "skills/_shared/evidence.md"],
    "frame": ["skills/_shared/lenses.md"],
    "challenge": ["skills/_shared/hats.md", "skills/_shared/evidence.md",
                  "templates/challenge-round.md"],
    "name": ["templates/naming.md"],
    "handoff": ["templates/handoff.md"],
}
CODEX_SKILLS = ["capture", "scout", "frame", "name", "handoff"]  # no challenge yet
MAX_LINES = 200
MARKET = ".agents/plugins/marketplace.json"
COPILOT_MARKET = ".github/plugin/marketplace.json"
HOSTS = ("claude", "codex", "copilot")
CLAUDE_TOOLS = "tools: Read, Grep, Glob, WebSearch, WebFetch\nmodel: inherit\n"
COPILOT_TOOLS = "tools: view, glob, grep, web_search, web_fetch\n"  # no model: the session's
HATS = {"skeptic": "Skeptic", "rival": "Rival", "customer": "Customer"}  # agent -> heading
FORBIDDEN = ("`templates/", "`../_shared/", "`evidence.md`", "`scripts/",
             "python3 scripts/", "allowed-tools")
INTRO = ("Each `## Packaged:` section below runs to the next `## Packaged:` heading "
         "or the end of this file.")


def _ref(rel: str) -> str:
    """How source names a packaged file."""
    return f"`{rel}`" if rel.startswith("templates/") else f"`../_shared/{Path(rel).name}`"


def _section(rel: str, root: Path) -> str:
    title, fenced = FILES[rel]
    body = (root / rel).read_text(encoding="utf-8").rstrip("\n")
    if fenced:
        runs = [len(w) for w in body.split() if set(w) == {"`"}]
        fence = "`" * max(4, max(runs, default=0) + 1)
        body = f"{fence}markdown\n{body}\n{fence}"
    return f"## Packaged: {title}\n\n{body}\n"


def render_skill(skill: str, root: Path) -> str:
    text = (root / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    for rel in SKILL_FILES[skill]:
        text = text.replace(_ref(rel), f"the `## Packaged: {FILES[rel][0]}` section")
    sections = "\n".join(_section(rel, root) for rel in SKILL_FILES[skill])
    text = text.rstrip("\n") + "\n\n" + INTRO + "\n\n" + sections
    for bad in FORBIDDEN:
        if bad in text:
            raise SystemExit(f"ERROR: {skill}: unmapped reference {bad}")
    return text


def _part(text: str, start: str) -> str:
    """From the `## ` heading that starts with `start` to the next `## ` heading."""
    lines = text.split("\n")
    i = next((n for n, line in enumerate(lines) if line.startswith(start)), None)
    if i is None:
        raise SystemExit(f"ERROR: hats.md: heading not found: {start!r}")
    j = next((n for n in range(i + 1, len(lines)) if lines[n].startswith("## ")), len(lines))
    return "\n".join(lines[i:j]).strip("\n")


def render_agent(agent: str, root: Path) -> str:
    """A hat agent: its brief, then the hats' rules, its own section, and the rest."""
    brief = (root / "skills" / "challenge" / "hat-agent.md").read_text(encoding="utf-8")
    hats = _section("skills/_shared/hats.md", root)
    text = brief.replace("{name}", agent).replace("{Hat}", HATS[agent]).rstrip("\n")
    parts = [hats.split("\n", 1)[0], _part(hats, "## Rules every hat follows"),
             _part(hats, f"## {HATS[agent]} ")]
    rest = "\n".join(_section(rel, root) for rel in SKILL_FILES["challenge"]
                     if rel != "skills/_shared/hats.md")
    text += "\n\n" + INTRO + "\n\n" + "\n\n".join(parts) + "\n\n" + rest
    for bad in FORBIDDEN + ("{name}", "{Hat}"):
        if bad in text:
            raise SystemExit(f"ERROR: agent {agent}: unmapped reference {bad}")
    return text


def marketplace(path: str) -> str:
    """The Codex marketplace file; the root and hosts/codex copies differ only in `path`."""
    data = {"name": "coaster", "interface": {"displayName": "coaster"},
            "plugins": [{"name": "coaster", "source": {"source": "local", "path": path},
                         "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                         "category": "Productivity"}]}
    return json.dumps(data, indent=2) + "\n"


def split_skill(skill: str, text: str) -> dict[str, str]:
    """Codex files for a rendered skill: SKILL.md plus one file per packaged section."""
    lines = text.split("\n")
    if lines.count(INTRO) != 1:
        raise SystemExit(f"ERROR: {skill}/SKILL.md: intro line found {lines.count(INTRO)} times, not once")
    starts = [n for n, line in enumerate(lines) if line.startswith("## Packaged: ")]
    if not starts:
        raise SystemExit(f"ERROR: codex {skill}: no `## Packaged:` section to split")
    ends = starts[1:] + [len(lines)]
    files = {}
    for a, b in zip(starts, ends):
        name = lines[a][len("## Packaged: "):].strip().lower().replace(" ", "-") + ".md"
        files[name] = "\n".join(lines[a:b]).rstrip("\n") + "\n"
    names = [f"`{n}`" for n in files]
    if len(names) > 1:
        note = f"This skill's `## Packaged:` sections are in files beside this one: {', '.join(names[:-1])} and {names[-1]}. Read each of them, whole, before you act."
    else:
        note = f"This skill's `## Packaged:` section is in a file beside this one: {names[0]}. Read it, whole, before you act."
    head = "\n".join(lines[:starts[0]]).replace(INTRO, note).rstrip("\n") + "\n"
    if head.replace(note, INTRO) + "\n" + "\n".join(files.values()) != text:
        raise SystemExit(f"ERROR: codex {skill}: the split files do not rejoin to the Claude text")
    files = {"SKILL.md": head, **files}
    for name, body in files.items():
        if body.count("\n") > MAX_LINES:
            raise SystemExit(f"ERROR: codex {skill}/{name}: {body.count(chr(10))} lines, over {MAX_LINES}")
    return files


def render_claude(root: Path, out: Path) -> None:
    for skill in SKILL_FILES:
        if (root / "skills" / skill / "scripts").exists():
            raise SystemExit(f"ERROR: {skill}: has a scripts/ folder; the package ships no code (ADR-0004)")
    (out / ".claude-plugin").mkdir(parents=True)
    shutil.copy(root / ".claude-plugin" / "plugin.json", out / ".claude-plugin")
    for name in ("README.md", "LICENSE"):
        if (root / name).is_file():
            shutil.copy(root / name, out / name)
    (out / "agents").mkdir()
    for agent in HATS:
        (out / "agents" / f"{agent}.md").write_text(render_agent(agent, root), encoding="utf-8")
    for skill in SKILL_FILES:
        dst = out / "skills" / skill
        dst.mkdir(parents=True)
        (dst / "SKILL.md").write_text(render_skill(skill, root), encoding="utf-8")


def render_codex(root: Path, out: Path) -> None:
    pkg = out / "plugins" / "coaster"
    (out / ".agents" / "plugins").mkdir(parents=True)
    (out / MARKET).write_text(marketplace("./plugins/coaster"), encoding="utf-8")
    (pkg / ".codex-plugin").mkdir(parents=True)
    shutil.copy(root / ".codex-plugin" / "plugin.json", pkg / ".codex-plugin")
    for name in ("README.md", "LICENSE"):
        if (root / name).is_file():
            shutil.copy(root / name, pkg / name)
    for skill in CODEX_SKILLS:
        dst = pkg / "skills" / skill
        dst.mkdir(parents=True)
        for name, body in split_skill(skill, render_skill(skill, root)).items():
            (dst / name).write_text(body, encoding="utf-8")


def render_copilot(claude: Path, out: Path) -> None:
    """Copilot: the rendered Claude skills under `.github/`, its hats with Copilot's tools."""
    shutil.copytree(claude / "skills", out / ".github" / "skills")
    (out / ".github" / "agents").mkdir()
    for name in {"README.md", "LICENSE"} & {p.name for p in claude.iterdir()}:  # by name, as Codex's
        shutil.copy(claude / name, out / name)
    for agent in HATS:
        text = (claude / "agents" / f"{agent}.md").read_text(encoding="utf-8")
        if text.count(CLAUDE_TOOLS) != 1:
            raise SystemExit(f"ERROR: copilot {agent}: its tools and model lines are not Claude's")
        (out / ".github/agents" / f"{agent}.agent.md").write_text(text.replace(CLAUDE_TOOLS, COPILOT_TOOLS), encoding="utf-8")
    for skill in SKILL_FILES:  # Copilot's limits: only these keys, no colon, 1024 characters
        head = (claude / "skills" / skill / "SKILL.md").read_text(encoding="utf-8").split("---\n")[1].split("\n")
        desc = " ".join(line.strip() for line in head if line[:1] == " ")
        if [x for x in head if x[:1] not in ("", " ")] != [f"name: {skill}", "description: >"] or ":" in skill or len(desc) > 1024:
            raise SystemExit(f"ERROR: copilot {skill}: frontmatter must be a colon-free name and a description of at most 1024 characters (its description has {len(desc)})")
    data = json.loads((claude / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    data = {k: data[k] for k in ("name", "description", "version", "author")} | {"skills": ".github/skills", "agents": ".github/agents"}
    (out / ".plugin").mkdir()
    (out / ".plugin" / "plugin.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def render(root: Path, scratch: Path) -> None:
    """Render every output into `scratch`: one folder per host, and root/ for the root files."""
    found = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
    if found != set(SKILL_FILES):
        raise SystemExit(f"ERROR: skills and map differ: {sorted(found ^ set(SKILL_FILES))}")
    meta = {m: json.loads((root / m / "plugin.json").read_text(encoding="utf-8")) for m in (".claude-plugin", ".codex-plugin")}
    if len({m["version"] for m in meta.values()}) != 1:
        raise SystemExit(f"ERROR: plugin.json versions differ, bump them together: { {m: v['version'] for m, v in meta.items()} }")
    render_claude(root, scratch / "claude")
    render_codex(root, scratch / "codex")
    render_copilot(scratch / "claude", scratch / "copilot")
    claude = meta[".claude-plugin"]
    copilot = {"name": "coaster", "owner": claude["author"], "plugins": [
        {"name": "coaster", "source": "./hosts/copilot", "description": claude["description"]}]}
    for rel, body in ((MARKET, marketplace("./hosts/codex/plugins/coaster")),
                      (COPILOT_MARKET, json.dumps(copilot, indent=2, ensure_ascii=False) + "\n")):
        (scratch / "root" / rel).parent.mkdir(parents=True)
        (scratch / "root" / rel).write_text(body, encoding="utf-8")


def build(root: Path) -> None:
    """Render into a scratch folder, and replace the outputs only when all succeeded."""
    tmp = Path(tempfile.mkdtemp(prefix="coaster-build-"))
    try:
        render(root, tmp)
        for host in HOSTS:
            out = root / "hosts" / host
            if out.exists():
                shutil.rmtree(out)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(tmp / host), str(out))
        for rel in (MARKET, COPILOT_MARKET):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(tmp / "root" / rel), str(root / rel))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _files(root: Path) -> dict[str, bytes]:
    if not root.is_dir():
        return {}
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*"))
            if p.is_file() and not any(part in SKIP or part.endswith(".pyc")
                                       for part in p.relative_to(root).parts)}


def check(root: Path) -> int:
    scratch = Path(tempfile.mkdtemp(prefix="coaster-drift-"))
    drift = []
    try:
        render(root, scratch)
        for host in HOSTS:
            want, have = _files(scratch / host), _files(root / "hosts" / host)
            drift += [f"hosts/{host}/{r}" for r in sorted(set(want) | set(have))
                      if want.get(r) != have.get(r)]
        drift += [rel for rel, body in _files(scratch / "root").items()
                  if not (root / rel).is_file() or (root / rel).read_bytes() != body]
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    if not drift:
        print("OK: the host packages and the root marketplace files are in sync with source.")
        return 0
    print("ERROR: the host packages are stale relative to source.")
    for rel in drift:
        print(f"  - {rel}")
    print(f"Regenerate and commit:\n    {REGEN}")
    return 1


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="build or check the packages under hosts/")
    parser.add_argument("--check", action="store_true",
                        help="rebuild in a scratch folder and diff against the committed packages")
    ns = parser.parse_args(argv[1:])
    if ns.check:
        return check(ROOT)
    build(ROOT)
    print(f"OK: built the Claude, Codex and Copilot packages under {ROOT / 'hosts'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
