#!/usr/bin/env python3
"""Install or update Diamonds in your own project.

Run it from the root of your project:

    python3 install.py                  for GitHub Copilot
    python3 install.py --tool claude    for Claude Code
    python3 install.py --tool both      for a team that uses both

It downloads Diamonds from GitHub, builds its skills, and puts them in your
project: in .github/skills/ for Copilot, or in .claude/skills/ for Claude
Code (Copilot reads that folder too, so "both" uses it). It also adds the
short text that makes Diamonds always on: a section in your AGENTS.md for
Copilot (created if you don't have one), and .claude/rules/diamonds.md for
Claude Code. Nothing else in your project is touched.

Once installed, update by running the copy of this script it leaves in the
skills folder, for example:

    python3 .github/skills/diamonds/scripts/update.py

Options:
    --tool TOOL          copilot (default), claude or both. Running it again with
                         another tool adds that tool and keeps the first
    --source PATH        build from a local copy of the Diamonds repo instead of downloading
    --repo OWNER/NAME    the Diamonds repo to download (default: whatcouldbe/diamonds)
    --ref REF            branch, tag or commit to download (default: main)
    --skills-dir DIR     where the skills go, relative to your project (default: .github/skills,
                         or .claude/skills when Claude Code is one of the tools)
    --no-agents-md       don't add the Diamonds section to AGENTS.md (removes it if there)
    --agents-md          add the section again after --no-agents-md
    --instructions-file  also write .github/instructions/diamonds.instructions.md
    --no-instructions-file  remove that file again
    --no-claude-rule     don't write .claude/rules/diamonds.md (removes it if there)
    --claude-rule        write it again after --no-claude-rule
    --project DIR        your project's root (default: the current folder)
    --force              replace folders named like Diamonds skills that this
                         installer didn't create

For a private copy of the Diamonds repo, set GH_TOKEN to a token that can
read it. The token is only sent to GitHub.

Uses only the Python standard library (3.8 or later).
"""

import argparse
import datetime
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

DEFAULT_REPO = "whatcouldbe/diamonds"
DEFAULT_REF = "main"
DEFAULT_SKILLS_DIR = ".github/skills"
CLAUDE_SKILLS_DIR = ".claude/skills"
MANIFEST = "installed.json"
INSTRUCTIONS_FILE = ".github/instructions/diamonds.instructions.md"
CLAUDE_RULE = ".claude/rules/diamonds.md"
CLAUDE_RULE_MARK = "<!-- Added by the Diamonds installer"
TOOLS = {"copilot": ["copilot"], "claude": ["claude"], "both": ["claude", "copilot"]}
TOOL_NAMES = {"copilot": "GitHub Copilot", "claude": "Claude Code"}
BLOCK_START = "<!-- diamonds:start (added by the Diamonds installer; the update script replaces everything between these markers) -->"
BLOCK_START_PREFIX = "<!-- diamonds:start"
BLOCK_END = "<!-- diamonds:end -->"

TRY_SAYING = """\
What Diamonds can do, and things to try in your AI chat:

  - Say "hi". Diamonds looks at your project, tells you what it sees, and asks
    what you're trying to accomplish, with a few choices that fit.
  - Ask where your project stands: "Where are we, and what should we validate next?"
  - Plan research: "Help me plan interviews with people who use this feature."
  - Make sense of notes: paste rough interview notes and ask what they mean.
  - Prioritize: "Help us prioritize the backlog for next sprint."
  - Test a prototype: "How do we test this with real users?"
  - Learn a method: "Teach me how affinity clustering works."
  - Wrap up: "Let's close the session." It records what changed.

Diamonds coaches by default: it asks one question at a time and checks
whether what you're about to build has been tested with real people."""


class InstallError(Exception):
    pass


def say(message=""):
    print(message)


# ----- where things are --------------------------------------------------


def manifest_beside_this_script():
    """When run as <skills>/diamonds/scripts/update.py, return (project, manifest)."""
    here = Path(__file__).resolve().parent
    manifest_path = here.parent / MANIFEST
    if here.name != "scripts" or not manifest_path.exists():
        return None, None
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    skills_dir = Path(manifest.get("skills_dir", DEFAULT_SKILLS_DIR))
    project = here.parent.parent
    for _ in skills_dir.parts:
        project = project.parent
    return project, manifest


def normalize_repo(repo):
    repo = repo.strip().rstrip("/")
    for prefix in ("https://github.com/", "http://github.com/", "git@github.com:"):
        if repo.startswith(prefix):
            repo = repo[len(prefix):]
    if repo.endswith(".git"):
        repo = repo[:-4]
    if repo.count("/") != 1:
        raise InstallError(f"--repo should look like owner/name, not '{repo}'")
    return repo


# ----- getting the engine ------------------------------------------------


def fetch(repo, ref, token):
    if token:
        url = f"https://api.github.com/repos/{repo}/tarball/{ref}"
        headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    else:
        url = f"https://codeload.github.com/{repo}/tar.gz/{ref}"
        headers = {}
    headers["User-Agent"] = "diamonds-installer"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
        return response.read()


def download(repo, ref, into):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    say(f"Downloading Diamonds from {repo} ({ref})...")
    try:
        data = fetch(repo, ref, token)
    except Exception as first:  # noqa: BLE001 - report any network failure plainly
        if not token:
            raise InstallError(f"Couldn't download {repo} at {ref}: {first}. If the repo is private, set GH_TOKEN.")
        try:
            # The token may be expired or not cover this repo; a public repo needs none.
            data = fetch(repo, ref, None)
        except Exception:  # noqa: BLE001
            raise InstallError(f"Couldn't download {repo} at {ref}: {first}. Check that GH_TOKEN can read it.")

    into = Path(into).resolve()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        members = archive.getmembers()
        for member in members:
            target = (into / member.name).resolve()
            if into not in target.parents and target != into:
                raise InstallError("The download contains a path outside its folder. Stopping.")
            if member.issym() or member.islnk() or member.isdev():
                raise InstallError("The download contains a link or device file. Stopping.")
        archive.extractall(into, members=members)
    tops = [p for p in into.iterdir() if p.is_dir()]
    if len(tops) != 1:
        raise InstallError("The download didn't have the expected layout.")
    return tops[0]


def load_builder(engine):
    builder_path = Path(engine) / "packaging" / "build_skills.py"
    if not builder_path.exists():
        raise InstallError(f"{engine} doesn't look like the Diamonds repo (no packaging/build_skills.py).")
    spec = importlib.util.spec_from_file_location("diamonds_build_skills", builder_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ----- writing into the project ------------------------------------------


def read_keep_newlines(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def write_keep_newlines(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def find_block(text):
    """Return (start, end) of the Diamonds section, None if absent. Raises if broken."""
    start = text.find(BLOCK_START_PREFIX)
    end = text.find(BLOCK_END)
    if start == -1 and end == -1:
        return None
    if start == -1 or end == -1 or end < start:
        raise InstallError(
            "AGENTS.md has a broken Diamonds section (only one of its two marker comments, "
            "or the end before the start). Fix or remove it, then run this again."
        )
    return start, end + len(BLOCK_END)


def update_agents_md(project, snippet):
    path = project / "AGENTS.md"
    if not path.exists():
        write_keep_newlines(path, f"{BLOCK_START}\n{snippet}\n{BLOCK_END}\n")
        return "created AGENTS.md with the Diamonds section"
    text = read_keep_newlines(path)
    nl = "\r\n" if "\r\n" in text else "\n"
    block = f"{BLOCK_START}\n{snippet}\n{BLOCK_END}".replace("\n", nl)
    span = find_block(text)
    if span:
        new = text[: span[0]] + block + text[span[1]:]
        if new == text:
            return "AGENTS.md Diamonds section already up to date"
        write_keep_newlines(path, new)
        return "updated the Diamonds section in AGENTS.md"
    if text.endswith(nl + nl) or not text:
        sep = ""
    elif text.endswith(nl):
        sep = nl
    else:
        sep = nl + nl
    write_keep_newlines(path, text + sep + block + nl)
    return "added the Diamonds section to the end of your AGENTS.md"


def remove_agents_md_block(project):
    path = project / "AGENTS.md"
    if not path.exists():
        return None
    text = read_keep_newlines(path)
    span = find_block(text)
    if not span:
        return None
    before, after = text[: span[0]], text[span[1]:]
    write_keep_newlines(path, before.rstrip("\r\n") + (after if after.strip() else ("\r\n" if "\r\n" in text else "\n")))
    return "removed the Diamonds section from AGENTS.md"


def find_manifest(project, skills_dir):
    """Find an earlier install in this project, whichever tool it was for."""
    for folder in (skills_dir, DEFAULT_SKILLS_DIR, CLAUDE_SKILLS_DIR):
        if folder:
            candidate = project / folder / "diamonds" / MANIFEST
            if candidate.exists():
                return json.loads(candidate.read_text(encoding="utf-8"))
    return None


def git_ignored(project, paths):
    """Return the paths git would leave out of a commit. Empty if git can't say."""
    ignored = []
    for path in paths:
        try:
            result = subprocess.run(
                ["git", "check-ignore", "-q", path], cwd=str(project),
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        except OSError:
            return []
        if result.returncode == 0:
            ignored.append(path)
    return ignored


def has_engine_wiring(project):
    """True if this project was wired to a cloned engine, the earlier Claude Code setup."""
    if (project / ".claude" / "bootstrap-diamonds-engine.sh").exists():
        return True
    claude_md = project / "CLAUDE.md"
    return claude_md.exists() and "## Diamonds Engine" in claude_md.read_text(encoding="utf-8", errors="replace")


def remove_if_empty(folder):
    try:
        folder.rmdir()
    except OSError:
        pass


def install(args):
    beside_project, old_manifest = manifest_beside_this_script()

    if args.project:
        project = Path(args.project).resolve()
    elif beside_project is not None:
        project = beside_project.resolve()
    else:
        project = Path.cwd().resolve()
    if not project.is_dir():
        raise InstallError(f"{project} is not a folder.")

    if old_manifest is None:
        old_manifest = find_manifest(project, args.skills_dir)
    old = old_manifest or {}

    # Installs made before --tool existed were all for Copilot. A new tool is
    # added to the ones already served, so nobody on the team loses Diamonds.
    old_tools = old.get("tools", ["copilot"]) if old else []
    asked = TOOLS[args.tool] if args.tool else ([] if old else TOOLS["copilot"])
    tools = sorted(set(old_tools) | set(asked))
    claude_added = "claude" in tools and "claude" not in old_tools
    copilot_added = "copilot" in tools and "copilot" not in old_tools

    repo = normalize_repo(args.repo or old.get("repo") or DEFAULT_REPO)
    ref = args.ref or old.get("ref") or DEFAULT_REF
    if args.skills_dir:
        skills_dir = args.skills_dir
    elif claude_added:
        skills_dir = CLAUDE_SKILLS_DIR
    else:
        skills_dir = old.get("skills_dir") or DEFAULT_SKILLS_DIR
    skills_dir = skills_dir.strip("/")
    agents_md = args.agents_md if args.agents_md is not None else (copilot_added or old.get("agents_md", False))
    claude_rule = args.claude_rule if args.claude_rule is not None else (claude_added or old.get("claude_rule", False))
    instructions = (
        args.instructions_file if args.instructions_file is not None else old.get("instructions_file", False)
    )

    # Check the files we'd change before writing anything, so a problem stops the whole install.
    if (project / "AGENTS.md").exists():
        find_block(read_keep_newlines(project / "AGENTS.md"))
    rule_path = project / CLAUDE_RULE
    rule_is_ours = rule_path.exists() and CLAUDE_RULE_MARK in rule_path.read_text(encoding="utf-8", errors="replace")
    if claude_rule and rule_path.exists() and not rule_is_ours and not args.force:
        raise InstallError(
            f"{CLAUDE_RULE} already exists and wasn't written by Diamonds. "
            "Move it, or run again with --force to replace it."
        )

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if args.source:
            engine = Path(args.source).resolve()
            source_label = "a local copy"
        else:
            engine = download(repo, ref, tmp / "download")
            source_label = f"{repo} ({ref})"

        builder = load_builder(engine)
        if engine == project or engine in project.parents:
            raise InstallError(
                "That folder is the Diamonds engine itself. Run this from your own project's folder."
            )

        if claude_rule and not hasattr(builder, "render_claude_rule"):
            raise InstallError(f"Diamonds at {ref} is from before Claude Code installs. Use a later --ref.")

        built = tmp / "built"
        names, skipped = builder.build(built)
        problems = builder.check(built, names)
        if problems:
            raise InstallError("The Diamonds build has problems:\n  " + "\n  ".join(problems))
        new_version = builder.version()

        skills_root = project / skills_dir
        owned = set(old.get("skills", []))
        moving = bool(old) and old.get("skills_dir") != skills_dir
        clashes = [n for n in names if (skills_root / n).exists() and (moving or n not in owned)]
        if clashes and not args.force:
            raise InstallError(
                "These folders already exist and weren't installed by Diamonds: "
                + ", ".join(f"{skills_dir}/{n}" for n in clashes)
                + ". Move them, or run again with --force to replace them."
            )

        skills_root.mkdir(parents=True, exist_ok=True)
        old_skills_dir = old.get("skills_dir")
        old_root = project / old_skills_dir if old_skills_dir else skills_root
        for root, to_remove in ((old_root, owned), (skills_root, owned | set(names))):
            for name in sorted(to_remove):
                if not name.startswith("diamonds"):
                    continue  # never remove anything that isn't a Diamonds skill
                target = root / name
                if target.exists():
                    shutil.rmtree(target)
            if root != skills_root:
                remove_if_empty(root)
        for name in names:
            shutil.copytree(built / name, skills_root / name)

        manifest = {
            "diamonds_version": new_version,
            "repo": repo,
            "ref": ref,
            "skills_dir": skills_dir,
            "skills": names,
            "tools": tools,
            "agents_md": agents_md,
            "instructions_file": instructions,
            "claude_rule": claude_rule,
            "installed_on": datetime.date.today().isoformat(),
        }
        (skills_root / "diamonds" / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        notes = []
        if agents_md:
            notes.append(update_agents_md(project, builder.render_snippet(skills_dir)))
        else:
            removed = remove_agents_md_block(project)
            if removed:
                notes.append(removed)
        instructions_path = project / INSTRUCTIONS_FILE
        if instructions:
            instructions_path.parent.mkdir(parents=True, exist_ok=True)
            instructions_path.write_text(builder.render_instructions(skills_dir), encoding="utf-8")
            notes.append(f"wrote {INSTRUCTIONS_FILE}")
        elif old.get("instructions_file") and instructions_path.exists():
            instructions_path.unlink()
            remove_if_empty(instructions_path.parent)
            notes.append(f"removed {INSTRUCTIONS_FILE}")
        if claude_rule:
            rule_path.parent.mkdir(parents=True, exist_ok=True)
            rule_path.write_text(builder.render_claude_rule(skills_dir), encoding="utf-8")
            notes.append(f"wrote {CLAUDE_RULE}")
        elif rule_is_ours:
            rule_path.unlink()
            remove_if_empty(rule_path.parent)
            notes.append(f"removed {CLAUDE_RULE}")

    old_version = old.get("diamonds_version")
    say()
    if old_version and old_version != new_version:
        say(f"Updated Diamonds from {old_version} to {new_version}, from {source_label}.")
    elif old_version:
        say(f"Reinstalled Diamonds {new_version} from {source_label}.")
    else:
        say(f"Installed Diamonds {new_version} from {source_label}.")
    say(f"  Set up for {' and '.join(TOOL_NAMES[t] for t in tools)}")
    say(f"  {len(names)} skills in {skills_dir}/")
    for note in notes:
        say(f"  {note[0].upper()}{note[1:]}")
    for path in skipped:
        say(f"  Left out a large file: {path} (it is in the Diamonds repo)")
    if "copilot" in tools and not agents_md and not instructions:
        say()
        say("GitHub Copilot has no AGENTS.md section or instructions file, so it loads")
        say("Diamonds only when a request happens to match a skill.")
    if "claude" in tools and not claude_rule:
        say()
        say(f"Claude Code has no {CLAUDE_RULE}, so it loads Diamonds only when")
        say("a request happens to match a skill.")
    if "claude" in tools and has_engine_wiring(project):
        say()
        say("This project also has the earlier Claude Code setup, which loads Diamonds from")
        say("a separate copy of its repo. Remove it so Diamonds isn't loaded twice: the Diamonds")
        say("parts of CLAUDE.md, the Diamonds hooks in .claude/settings.json, and")
        say(".claude/bootstrap-diamonds-engine.sh. Keep diamonds-vault/: it's your project record.")
    written = [f"{skills_dir}/diamonds/SKILL.md"]
    if claude_rule:
        written.append(CLAUDE_RULE)
    if agents_md:
        written.append("AGENTS.md")
    ignored = git_ignored(project, written)
    if ignored:
        say()
        say("Your .gitignore leaves out: " + ", ".join(ignored) + ".")
        say("Change it, or your team won't get Diamonds when you commit.")
    say()
    say("Next: commit these changes so your whole team gets Diamonds, then")
    if tools == ["claude"]:
        say("start a new Claude Code session in this project.")
    elif tools == ["copilot"]:
        say("open a new chat in your AI tool (in VS Code, Copilot Chat in Agent mode).")
    else:
        say("start a new Claude Code session, or a new Copilot Chat in Agent mode.")
    if not old_version:
        say()
        say(TRY_SAYING)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Install or update Diamonds in your own project. Run it from your project's root.",
    )
    parser.add_argument("--source", metavar="PATH", help="build from a local copy of the Diamonds repo instead of downloading")
    parser.add_argument("--repo", metavar="OWNER/NAME", help=f"the Diamonds repo to download (default: {DEFAULT_REPO})")
    parser.add_argument("--ref", help=f"branch, tag or commit to download (default: {DEFAULT_REF})")
    parser.add_argument("--tool", choices=sorted(TOOLS), help="the AI tool your team uses (default: copilot). Run again with another tool to add it")
    parser.add_argument("--skills-dir", metavar="DIR", help=f"where the skills go, relative to your project (default: {DEFAULT_SKILLS_DIR}, or {CLAUDE_SKILLS_DIR} when Claude Code is one of the tools)")
    parser.add_argument("--agents-md", dest="agents_md", action="store_true", default=None, help="add the Diamonds section to AGENTS.md (the default)")
    parser.add_argument("--no-agents-md", dest="agents_md", action="store_false", help="don't add the Diamonds section to AGENTS.md, and remove it if it's there")
    parser.add_argument("--instructions-file", dest="instructions_file", action="store_true", default=None, help=f"also write {INSTRUCTIONS_FILE}")
    parser.add_argument("--no-instructions-file", dest="instructions_file", action="store_false", help=f"remove {INSTRUCTIONS_FILE} if this installer wrote it")
    parser.add_argument("--claude-rule", dest="claude_rule", action="store_true", default=None, help=f"write {CLAUDE_RULE} (the default for Claude Code)")
    parser.add_argument("--no-claude-rule", dest="claude_rule", action="store_false", help=f"don't write {CLAUDE_RULE}, and remove it if this installer wrote it")
    parser.add_argument("--project", metavar="DIR", help="your project's root (default: the current folder)")
    parser.add_argument("--force", action="store_true", help="replace folders named like Diamonds skills that this installer didn't create")
    args = parser.parse_args(argv)
    try:
        return install(args)
    except InstallError as e:
        print(f"Diamonds wasn't installed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
