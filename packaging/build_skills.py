#!/usr/bin/env python3
"""Build the Diamonds skills that a team installs into its own project.

The skills are generated from the engine's own files every time. Nothing
here is a second copy of a method: method, session and core files are
copied as they are, and each skill gets a short SKILL.md generated from
templates in packaging/templates/.

    python3 packaging/build_skills.py --out DIR   build the skills into DIR
    python3 packaging/build_skills.py --check     build into a temporary folder
                                                  and check the result

Uses only the Python standard library (3.8 or later).
"""

import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path
from string import Template

ENGINE = Path(__file__).resolve().parent.parent
TEMPLATES = Path(__file__).resolve().parent / "templates"

# Engine files and folders copied into the coach skill's references/ folder.
REFERENCES = [
    "core",
    "modes",
    "navigation",
    "selection",
    "foundation",
    "architecture",
    "design-principles.md",
    "sessions/README.md",
    "methods/README.md",
]

# Files that never go into a skill.
SKIP_NAMES = {".DS_Store", ".gitkeep"}
# Files above this size are left out (large images). The method's own
# text still points to them; they are available in the engine repo.
MAX_FILE_BYTES = 1_000_000

# Limits from the Agent Skills format, used by Copilot and Claude.
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024

SHARED_START = "<!-- shared-with-skills:start"
SHARED_END = "<!-- shared-with-skills:end -->"

# What each kind of file is for, shown in a method or session SKILL.md.
FILE_PURPOSE = {
    "method.md": "the core reference. Always read it first.",
    "mechanics.md": "how to run it with a group. Read it when facilitating or participating.",
    "mechanics-retrospective.md": "how to run it as a retrospective. Read it when facilitating one.",
    "teaching.md": "how to teach it. Read it when the person wants to learn the method.",
    "session.md": "the session itself: purpose, method sequence and arc.",
    "resources/": "templates, examples, tips and prompts. Read the ones the other files point to when you need them.",
}


class BuildError(Exception):
    pass


def version():
    return (ENGINE / "VERSION").read_text(encoding="utf-8").strip()


def front_matter(path):
    """Return the simple key: value pairs from a file's YAML header."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise BuildError(f"{rel(path)} has no front matter")
    end = text.find("\n---", 3)
    if end == -1:
        raise BuildError(f"{rel(path)} has an unclosed front matter block")
    fields = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            value = m.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1].replace('\\"', '"')
            fields[m.group(1)] = value
    return fields


def heading(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise BuildError(f"{rel(path)} has no top-level heading")


def rel(path):
    return path.relative_to(ENGINE).as_posix()


def yaml_string(value):
    return value.replace("\\", "\\\\").replace('"', '\\"')


def skill_description(raw, kind):
    """Turn an engine description into a skill description.

    Engine descriptions read "Core reference for X: what it is. Use when...".
    A skill description should say what the thing is and when to use it,
    so the "Core reference for" lead-in is dropped and Diamonds is named.
    """
    text = re.sub(r"^Core reference for\s+", "", raw).strip()
    return f"Diamonds {kind}. {text}"


def generated_notice(source):
    return (
        f"_Generated from `{source}` in the Diamonds engine, version {version()}. "
        "Don't edit this folder: it is replaced when Diamonds is updated._"
    )


def render(template_name, **values):
    template = Template((TEMPLATES / template_name).read_text(encoding="utf-8"))
    return template.substitute(version=version(), **values)


def copy_tree(src, dest, skipped):
    """Copy a file or folder, leaving out junk and oversized files."""
    if src.is_file():
        if src.name in SKIP_NAMES:
            return
        if src.stat().st_size > MAX_FILE_BYTES:
            skipped.append(rel(src))
            return
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        return
    for child in sorted(src.iterdir()):
        copy_tree(child, dest / child.name, skipped)


def file_guide(folder, names):
    lines = []
    for name in names:
        target = folder / name.rstrip("/")
        if target.exists():
            lines.append(f"- `{name}`: {FILE_PURPOSE[name]}")
    return "\n".join(lines)


def find_methods():
    methods = []
    for method_md in sorted((ENGINE / "methods").glob("*/*/*/method.md")):
        fields = front_matter(method_md)
        methods.append(
            {
                "folder": method_md.parent,
                "name": fields.get("name", ""),
                "description": fields.get("description", ""),
                "title": heading(method_md),
            }
        )
    return methods


def find_sessions():
    sessions = []
    for session_md in sorted((ENGINE / "sessions").glob("*/session.md")):
        fields = front_matter(session_md)
        sessions.append(
            {
                "folder": session_md.parent,
                "name": fields.get("name", ""),
                "description": fields.get("description", ""),
                "title": heading(session_md),
            }
        )
    return sessions


def shared_from_agents_md():
    text = (ENGINE / "AGENTS.md").read_text(encoding="utf-8")
    start = text.find(SHARED_START)
    end = text.find(SHARED_END)
    if start == -1 or end == -1 or end < start:
        raise BuildError(
            "AGENTS.md is missing the shared-with-skills markers. "
            "The coach skill copies the opening and order of work from between them."
        )
    return text[text.index("\n", start) + 1 : end].strip()


def write_skill_md(folder, content):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(content, encoding="utf-8")


def build(out):
    """Build every skill into `out`. Returns (skill names, skipped files)."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    skipped = []
    names = []

    methods = find_methods()
    sessions = find_sessions()

    # Method skills
    for m in methods:
        skill = "diamonds-" + m["name"]
        dest = out / skill
        for child in sorted(m["folder"].iterdir()):
            copy_tree(child, dest / child.name, skipped)
        write_skill_md(
            dest,
            render(
                "method.md",
                skill_name=skill,
                title=m["title"],
                description=yaml_string(skill_description(m["description"], "method")),
                source_path=rel(m["folder"]) + "/",
                generated_notice=generated_notice(rel(m["folder"]) + "/"),
                file_guide=file_guide(
                    dest,
                    ["method.md", "mechanics.md", "mechanics-retrospective.md", "teaching.md", "resources/"],
                ),
            ),
        )
        names.append(skill)

    # Session skills. Engine names already end in "-session".
    for s in sessions:
        skill = "diamonds-" + s["name"]
        dest = out / skill
        for child in sorted(s["folder"].iterdir()):
            copy_tree(child, dest / child.name, skipped)
        write_skill_md(
            dest,
            render(
                "session.md",
                skill_name=skill,
                title=s["title"] + " session",
                description=yaml_string(skill_description(s["description"], "session")),
                source_path=rel(s["folder"]) + "/",
                generated_notice=generated_notice(rel(s["folder"]) + "/"),
                file_guide=file_guide(dest, ["session.md", "resources/"]),
            ),
        )
        names.append(skill)

    # The coach
    coach = out / "diamonds"
    for ref in REFERENCES:
        copy_tree(ENGINE / ref, coach / "references" / ref, skipped)
    method_map = "\n".join(
        f"  - `{rel(m['folder'])}/` is `../diamonds-{m['name']}/`" for m in methods
    )
    session_map = "\n".join(
        f"  - `{rel(s['folder'])}/` is `../diamonds-{s['name']}/`" for s in sessions
    )
    write_skill_md(
        coach,
        render(
            "coach.md",
            generated_notice=generated_notice("AGENTS.md"),
            method_map=method_map,
            session_map=session_map,
            shared_from_agents_md=shared_from_agents_md(),
        ),
    )
    names.append("diamonds")

    # Session close
    write_skill_md(
        out / "diamonds-close-session",
        render("close-session.md", generated_notice=generated_notice("core/session-close.md")),
    )
    names.append("diamonds-close-session")

    # The installer travels with the coach, so a team can update in place.
    scripts = coach / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    shutil.copy2(Path(__file__).resolve().parent / "install.py", scripts / "update.py")

    return sorted(names), skipped


def render_snippet(skills_dir):
    return Template((TEMPLATES / "agents-snippet.md").read_text(encoding="utf-8")).substitute(
        skills_dir=skills_dir
    ).strip()


def render_instructions(skills_dir):
    return Template((TEMPLATES / "instructions.md").read_text(encoding="utf-8")).substitute(
        snippet=render_snippet(skills_dir)
    )


def render_claude_rule(skills_dir):
    return Template((TEMPLATES / "claude-rule.md").read_text(encoding="utf-8")).substitute(
        snippet=render_snippet(skills_dir)
    )


def check(out, names):
    """Check the built skills. Returns a list of problems."""
    problems = []
    seen = set()
    for name in names:
        skill_md = Path(out) / name / "SKILL.md"
        if not skill_md.exists():
            problems.append(f"{name}: no SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        if "${" in text:
            problems.append(f"{name}: SKILL.md has an unfilled template value")
        fields = {}
        end = text.find("\n---", 3)
        for line in text[3:end].splitlines():
            m = re.match(r"^([a-z-]+):\s*\"?(.*?)\"?$", line)
            if m:
                fields[m.group(1)] = m.group(2)
        skill_name = fields.get("name", "")
        description = fields.get("description", "")
        if skill_name != name:
            problems.append(f"{name}: name in SKILL.md is '{skill_name}', expected the folder name")
        if not NAME_RE.match(skill_name) or len(skill_name) > MAX_NAME:
            problems.append(f"{name}: name must be lowercase letters, digits and single hyphens, at most {MAX_NAME} characters")
        if skill_name in seen:
            problems.append(f"{name}: duplicate skill name")
        seen.add(skill_name)
        if len(description) < 40:
            problems.append(f"{name}: empty or too-short description")
        if len(description) > MAX_DESCRIPTION:
            problems.append(f"{name}: description is longer than {MAX_DESCRIPTION} characters")
        if "Core reference for" in description:
            problems.append(f"{name}: description still reads as a reference blurb")

    # Every engine path the coach names must exist in this install.
    coach = Path(out) / "diamonds"
    for ref in REFERENCES:
        if not (coach / "references" / ref).exists():
            problems.append(f"diamonds: references/{ref} is missing")
    for f in ["agent-core.md", "session-start.md", "project-record.md", "session-close.md"]:
        if not (coach / "references" / "core" / f).exists():
            problems.append(f"diamonds: references/core/{f} is missing")
    if not (coach / "scripts" / "update.py").exists():
        problems.append("diamonds: scripts/update.py is missing")

    # Every built-method path that core, modes, navigation or selection
    # files point to must be installed somewhere.
    for path in re.findall(r"`(methods/[a-z-]+/[a-z-]+/[a-z-]+)/", "\n".join(
        p.read_text(encoding="utf-8") for p in coach.rglob("*.md")
    )):
        name = path.rsplit("/", 1)[1]
        if (ENGINE / path / "method.md").exists() and not (Path(out) / f"diamonds-{name}").exists():
            problems.append(f"{path} is a built method but has no skill")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", help="folder to build the skills into")
    group.add_argument("--check", action="store_true", help="build into a temporary folder and check the result")
    args = parser.parse_args(argv)

    try:
        if args.check:
            with tempfile.TemporaryDirectory() as tmp:
                names, skipped = build(tmp)
                problems = check(tmp, names)
                render_snippet(".github/skills")
                render_instructions(".github/skills")
                render_claude_rule(".claude/skills")
        else:
            names, skipped = build(args.out)
            problems = check(args.out, names)
    except BuildError as e:
        print(f"Build failed: {e}", file=sys.stderr)
        return 1

    print(f"Built {len(names)} skills from Diamonds {version()}.")
    for path in skipped:
        print(f"  Left out (over {MAX_FILE_BYTES // 1_000_000} MB): {path}")
    if problems:
        print("Problems:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        return 1
    print("Checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
