# Setting up Diamonds in Claude Code

Claude Code reads `CLAUDE.md` at the top of the Diamonds folder. That file loads the same `core/` files every other tool uses, and adds the Claude Code wiring described here.

## Get started

1. Clone this repository to your machine.
2. Open any project in Claude Code.
3. Say hello. Diamonds opens the conversation from there.

On your first session, the agent asks where you cloned Diamonds and writes a small config file so it can find the engine in future sessions. You won't be asked again.

When you mention a project for the first time, the agent offers to add Diamonds to it. It asks once, and creates nothing if you say no.

## What gets created

You don't have to set any of this up. The agent does it. It's worth knowing what to expect when you see it.

- **`~/.diamonds/config.json`** points at your copy of the engine and records which projects use Diamonds. Written on first run.
- **`diamonds-vault/` (inside a project)** is the project record when your team doesn't keep one in another tool. It holds `project.md` (orientation), `health.md` (current status), and `log/` (dated session records).
- **`.claude/settings.json` and `.claude/bootstrap-diamonds-engine.sh` (inside a project)** make Diamonds reachable in web sessions. They do nothing on desktop.

## Web sessions

Diamonds works in Claude Code on the web as well as on desktop. When a project is opened in a web session, a SessionStart hook clones the engine into the container, so the agent has its full instructions even though the container starts fresh.

If the engine repository is private (for example, a fork used for client work), set `GH_TOKEN` in the project's cloud environment configuration. A fine-grained token with read-only access to the engine repository is enough. The token is used only for the clone and is never written to disk.

The public engine needs no token.

## A note on AGENTS.md

Claude Code reads `AGENTS.md` only when a folder has no `CLAUDE.md`. Diamonds keeps both: `CLAUDE.md` for Claude Code, `AGENTS.md` for GitHub Copilot and other tools.
