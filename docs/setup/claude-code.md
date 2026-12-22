# Setting up Diamonds in Claude Code

Diamonds works inside the project your team already has open. You add it once, commit it, and everyone on the team gets it the next time they start Claude Code there. For what Diamonds can do once it's installed, see [What Diamonds can do for you](github-copilot.md#what-diamonds-can-do-for-you). It's the same in both tools.

## Add Diamonds to your project

You need Python 3.8 or later. From the root of your project, run:

```sh
curl -fsSLO https://raw.githubusercontent.com/whatcouldbe/diamonds/main/packaging/install.py
python3 install.py --tool claude
rm install.py
```

On Windows, use `python` instead of `python3`, and download `install.py` from that address in your browser if `curl` isn't available.

The installer adds two things to your project and touches nothing else:

- **`.claude/skills/diamonds*/`**: the Diamonds coach and one skill for each method and session.
- **`.claude/rules/diamonds.md`**: a short text Claude Code loads in every session. It tells Claude when to bring Diamonds in, and to leave purely technical work alone. Your own `CLAUDE.md` or `AGENTS.md` stays as it is.

Then:

1. Commit the changes, so your whole team gets Diamonds. If your `.gitignore` leaves out `.claude/`, the installer tells you.
2. Start a new Claude Code session in the project.
3. Say hi, or ask about the work in front of you. On a first run, Diamonds looks at your project, tells you briefly what it sees, and asks what you're trying to accomplish.

Sessions in Claude Code on the web get Diamonds too, because the files are part of your repository.

### If your team also uses GitHub Copilot

Use `--tool both`. The skills go in `.claude/skills/`, which Copilot also reads, and Copilot's always-on section goes in `AGENTS.md`. If you already installed Diamonds for one tool, running the update script with `--tool claude` or `--tool copilot` adds the other and keeps the first.

### Options

- **Load Diamonds only when a request matches a skill:** `--no-claude-rule` leaves out the always-on text. A team about to skip a step rarely asks for help with it, so we don't recommend this.
- **Install from a copy of the Diamonds repo you already have:** `--source path/to/diamonds`.
- **Install from a fork or a private copy:** `--repo owner/name`. For a private repo, set `GH_TOKEN` to a token that can read it.

## Update Diamonds

From the root of your project:

```sh
python3 .claude/skills/diamonds/scripts/update.py
```

It replaces the Diamonds skill folders and `.claude/rules/diamonds.md` with the latest version, and reuses the options you installed with. Commit the result. The installed version is in `.claude/skills/diamonds/installed.json`.

## Where Diamonds keeps its record

Diamonds asks before it records anything. When you say yes, it first asks where your team already keeps its work, such as Azure DevOps, Jira, GitHub Issues or Notion, and records there if Claude can reach it. If your team has no such place, it keeps a `diamonds-vault/` folder at the root of your project.

## If Diamonds doesn't show up

- Start a new session after installing. Claude Code reads these files when a session starts.
- Run `/memory` and look for `.claude/rules/diamonds.md` in the list.
- Type `/diamonds` to load the coach yourself.

## The earlier setup: one cloned copy for all your projects

Before the installer, Diamonds in Claude Code ran from a clone of this repository. That still works, and it's how to work on Diamonds itself. For a team's project, use the installer above.

1. Clone this repository to your machine.
2. Open the Diamonds folder in Claude Code and say hello.

On your first session, the agent asks where you cloned Diamonds and writes a small config file so it can find the engine in future sessions. When you mention a project for the first time, it offers to connect Diamonds to it. It asks once, and creates nothing if you say no.

This setup creates:

- **`~/.diamonds/config.json`**: points at your copy of the engine. Written on first run.
- **`diamonds-vault/` (inside a project)**: the project record, with `project.md` (orientation), `health.md` (current status), and `log/` (dated session records).
- **`.claude/settings.json` and `.claude/bootstrap-diamonds-engine.sh` (inside a project)**: make Diamonds reachable in web sessions by cloning the engine into the container. If the engine repository is private, set `GH_TOKEN` in the project's cloud environment configuration, with read-only access to the engine repository. The token is used only for the clone and is never written to disk.

**Moving a project to the installer:** run the installer, then remove the Diamonds parts of the project's `CLAUDE.md`, the Diamonds hooks in `.claude/settings.json`, and `.claude/bootstrap-diamonds-engine.sh`, so Diamonds isn't loaded twice. Keep `diamonds-vault/`: the installed Diamonds reads it.
