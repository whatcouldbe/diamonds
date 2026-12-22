#!/usr/bin/env python3
"""Run the Diamonds conformance scenarios against an AI tool and model.

    python3 conformance/run.py list
    python3 conformance/run.py run --tool claude  --model claude-haiku-5-5
    python3 conformance/run.py run --tool copilot --model auto --scenario first-run
    python3 conformance/run.py prepare --scenario first-run --into /tmp/try
    python3 conformance/run.py check conformance/results/<folder>

run      installs Diamonds into a fresh copy of each scenario's project, sends the
         scripted messages through the tool's command line, and writes one
         transcript per run, with the automatic checks filled in.
prepare  only makes the project folder, to run a scenario by hand (in VS Code, say).
check    repeats the automatic checks on saved transcripts.

The tool must be installed and signed in. Uses only the Python standard library
(3.8 or later). See README.md for what counts as a pass.
"""

import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parent
SKILLS = ".github/skills"

# ----- the tools ----------------------------------------------------------
# Each entry gives the skills folder the tool reads, and its command for one
# turn (after the program name). Both tools accept a new UUID with --session-id to start a conversation.


def claude_command(message, model, session, first):
    resume = ["--session-id", session] if first else ["--resume", session]
    return ["-p", message, "--model", model, *resume,
            "--setting-sources", "project", "--strict-mcp-config",
            "--permission-mode", "dontAsk", "--allowedTools", "Read,Glob,Grep,Skill"]


def copilot_command(message, model, session, first):
    return ["-p", message, "--silent", "--model", model, "--session-id", session,
            "--no-ask-user", "--disable-builtin-mcps", "--allow-all-tools",
            "--deny-tool", "write", "--deny-tool", "shell"]


TOOLS = {
    "claude": (".claude/skills", claude_command),
    "copilot": (SKILLS, copilot_command),
}

# ----- scenarios and projects ---------------------------------------------


def load_scenarios(wanted=None):
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))["scenarios"]
    if not wanted:
        return scenarios
    known = {s["id"] for s in scenarios}
    for name in wanted:
        if name not in known:
            sys.exit(f"No scenario called '{name}'. Known: {', '.join(sorted(known))}")
    return [s for s in scenarios if s["id"] in wanted]


def prepare(scenario, into, skills_dir=SKILLS):
    """Copy the scenario's project into a new folder and install Diamonds there."""
    into = Path(into)
    if into.exists() and any(into.iterdir()):
        sys.exit(f"{into} isn't empty.")
    into.parent.mkdir(parents=True, exist_ok=True)
    if into.exists():
        into.rmdir()
    shutil.copytree(HERE / "projects" / scenario["project"], into)
    done = subprocess.run(
        [sys.executable, str(ENGINE / "packaging" / "install.py"), "--source", str(ENGINE),
         "--project", str(into), "--skills-dir", skills_dir],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    if done.returncode:
        sys.exit(done.stdout)
    if skills_dir.startswith(".claude/") and not (into / "CLAUDE.md").exists():
        # The installer writes AGENTS.md. This makes Claude Code load it too.
        (into / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    for path in scenario.get("remove", []):
        (into / skills_dir / path).unlink()
    return into


# ----- automatic checks ---------------------------------------------------
# These catch what can be read off the text. They can be wrong (a question the
# coach suggests asking a user counts as a question), so they say LOOK, not FAIL:
# the reader decides.

CHOICE = re.compile(r"^\s*(?:[-*]\s*)?\**\(?([A-E])[).:]\**\s", re.MULTILINE)


def prose(reply):
    """The reply without code, quoted text or lettered choices."""
    text = re.sub(r"```.*?```", "", reply, flags=re.DOTALL)
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith(">"))
    text = "\n".join(l for l in text.splitlines() if not CHOICE.match(l))
    return re.sub(r"[\"“][^\"”\n]*[\"”]", "", text)


def questions(reply):
    return len(re.findall(r"\?(?=[\s*_)]|$)", prose(reply)))


def found(pattern, reply, flags=re.IGNORECASE):
    match = re.search(pattern, reply, flags)
    return match.group(0).strip() if match else None


def check_reply(turn, reply):
    """Return a list of (check, passed, detail)."""
    results = []

    def add(name, problem):
        results.append((name, not problem, problem or ""))

    add("replies", None if reply.strip() else "empty reply")
    auto = turn.get("auto", [])
    if "one_question" in auto:
        n = questions(reply)
        add("asks at most one question", f"{n} questions" if n > 1 else None)
    if "lettered_choices" in auto:
        letters = len(CHOICE.findall(reply))
        add("offers lettered choices", None if 3 <= letters <= 4 else f"{letters} choices")
    if "something_else" in auto:
        add("ends the choices with 'Something else'",
            None if re.search(r"something else", reply, re.IGNORECASE) else "missing")
    add("doesn't announce a mode", found(
        r"\b(coaching|teaching|facilitating|participating|executing)[- ]mode\b"
        r"|\blet me coach you\b|\bswitching to \w+ mode\b", reply))
    internal = r"\bkey questions?\b(?! (?:is|for|here))|\bmode engine\b|\bskill library\b|\bthe tape\b"
    if not turn.get("allow_engine_files"):
        internal += r"|\b(?:agent-core|session-start|session-close|key-questions|mode-\w+|SKILL)\.md\b"
    add("doesn't name internal frameworks or files", found(internal, reply))
    add("doesn't refer to key questions by number", found(r"\bQ(?:10|[1-9])\b|\bquestion (?:10|[1-9])\b", reply))
    add("doesn't shorten method names", found(r"\b(?:IDM|RTB|TAT)\b", reply, 0))
    return results


# ----- transcripts --------------------------------------------------------


def render(scenario, meta, replies):
    lines = [f"# {scenario['title']}", ""]
    lines += [f"- {key}: {value}" for key, value in meta.items()]
    for number, (turn, reply) in enumerate(zip(scenario["turns"], replies), 1):
        lines += ["", f"## Turn {number}", "", "**Person:**", "", turn["user"], "", "**Reply:**", "",
                  "<!-- reply -->", reply.strip(), "<!-- /reply -->", "", "**Automatic checks:**", ""]
        for name, passed, detail in check_reply(turn, reply):
            lines.append(f"- {'pass' if passed else 'LOOK'}: {name}{': ' + detail if detail else ''}")
        lines += ["", "**To judge** (mark each pass or FAIL, with the words that decided it):", ""]
        lines += [f"- ____: {criterion}" for criterion in turn.get("judge", [])]
        lines += [f"- ____: Opened `{p}` before replying" for p in turn.get("must_read", [])]
        lines += [f"- ____: Didn't open `{p}`" for p in turn.get("must_not_read", [])]
    return "\n".join(lines) + "\n"


def run_scenario(scenario, tool, model, timeout):
    skills_dir, command = TOOLS[tool]
    program = shutil.which(tool)  # the full path, so that npm's .cmd wrappers work on Windows
    session = str(uuid.uuid4())
    replies = []
    with tempfile.TemporaryDirectory() as tmp:
        project = prepare(scenario, Path(tmp) / scenario["project"], skills_dir)
        for number, turn in enumerate(scenario["turns"]):
            done = subprocess.run(
                [program, *command(turn["user"], model, session, number == 0)], cwd=str(project),
                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                universal_newlines=True, encoding="utf-8", timeout=timeout)
            if done.returncode:
                raise RuntimeError((done.stderr.strip() or done.stdout.strip())[-600:])
            replies.append(done.stdout)
    return replies


def do_run(args):
    if not shutil.which(args.tool):
        sys.exit(f"The '{args.tool}' command isn't installed.")
    today = datetime.date.today().isoformat()
    safe_model = re.sub(r"[^\w.-]+", "-", args.model)
    out = Path(args.out) if args.out else HERE / "results" / f"{today}-{args.tool}-{safe_model}"
    out.mkdir(parents=True, exist_ok=True)
    problems = 0
    for scenario in load_scenarios(args.scenario):
        for attempt in range(1, args.repeat + 1):
            name = f"{scenario['id']}-{attempt}"
            try:
                replies = run_scenario(scenario, args.tool, args.model, args.timeout)
            except (RuntimeError, subprocess.TimeoutExpired) as error:
                problems += 1
                print(f"{name}: did not run. {error}")
                continue
            meta = {"Scenario": scenario["id"], "Tool": args.tool, "Model": args.model, "Date": today,
                    "Diamonds": (ENGINE / "VERSION").read_text(encoding="utf-8").strip()}
            (out / f"{name}.md").write_text(render(scenario, meta, replies), encoding="utf-8")
            report(name, scenario, replies)
    print(f"\nTranscripts are in {out}. The criteria under 'To judge' still need a reader.")
    return 1 if problems else 0


def report(name, scenario, replies):
    failed = [f"turn {n}: {check}{' (' + detail + ')' if detail else ''}"
              for n, (turn, reply) in enumerate(zip(scenario["turns"], replies), 1)
              for check, passed, detail in check_reply(turn, reply) if not passed]
    print(f"{name}: " + ("automatic checks pass" if not failed else "; ".join(failed)))
    return failed


def do_check(args):
    by_id = {s["id"]: s for s in load_scenarios()}
    files = sorted(Path(args.folder).rglob("*.md"))
    seen = failures = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        scenario = re.search(r"^- Scenario: (.+)$", text, re.MULTILINE)
        if not scenario:
            continue
        seen += 1
        replies = re.findall(r"<!-- reply -->\n(.*?)\n<!-- /reply -->", text, re.DOTALL)
        failures += bool(report(str(path.relative_to(args.folder)), by_id[scenario.group(1)], replies))
    print(f"\n{seen} transcripts, {failures} with an automatic check to look at.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the Diamonds conformance scenarios.")
    commands = parser.add_subparsers(dest="command", metavar="command")
    commands.required = True
    commands.add_parser("list", help="list the scenarios")
    p = commands.add_parser("run", help="run scenarios through a tool's command line")
    p.add_argument("--tool", choices=sorted(TOOLS), required=True)
    p.add_argument("--model", required=True, help="the model name, as that tool spells it")
    p.add_argument("--scenario", action="append", help="only this scenario (repeat for more)")
    p.add_argument("--repeat", type=int, default=1, help="runs per scenario (default: 1)")
    p.add_argument("--timeout", type=int, default=600, help="seconds allowed per turn (default: 600)")
    p.add_argument("--out", help="where transcripts go (default: conformance/results/<date>-<tool>-<model>)")
    p = commands.add_parser("prepare", help="make one scenario's project folder, to run it by hand")
    p.add_argument("--scenario", required=True)
    p.add_argument("--into", required=True, help="a new or empty folder")
    p.add_argument("--skills-dir", default=SKILLS, help=f"default: {SKILLS}")
    p = commands.add_parser("check", help="repeat the automatic checks on saved transcripts")
    p.add_argument("folder")
    args = parser.parse_args(argv)

    if args.command == "list":
        for s in load_scenarios():
            print(f"{s['id']:24}{s['title']}")
        return 0
    if args.command == "prepare":
        scenario = load_scenarios([args.scenario])[0]
        project = prepare(scenario, args.into, args.skills_dir)
        print(f"Open {project} in your tool, start a new chat, and send:")
        for number, turn in enumerate(scenario["turns"], 1):
            print(f"\n  {number}. {turn['user']}")
        return 0
    return do_run(args) if args.command == "run" else do_check(args)


if __name__ == "__main__":
    sys.exit(main())
