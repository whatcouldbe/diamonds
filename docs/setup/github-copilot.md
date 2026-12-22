# Setting up Diamonds in GitHub Copilot

Diamonds works inside the project your team already has open. You add it once, commit it, and everyone on the team gets it the next time they open Copilot Chat.

## What Diamonds can do for you

Diamonds is a human-centered design coach. It helps your team make sure you're solving a real problem before you build the answer to it. Once it's installed, you can:

- **Find out where you stand.** Ask "Where are we, and what should we validate next?" Diamonds reads your project and tells you which questions you've answered with real evidence, and which are still assumptions.
- **Plan and run research.** Ask for help planning interviews, a usability test, or a survey with the people who use what you build.
- **Make sense of what you learned.** Paste rough interview notes or feedback and ask what they mean.
- **Prioritize.** Ask for help deciding what to build first. Diamonds checks whether the items have been tested with real people before it helps you rank them.
- **Learn a method, or run one with your team.** Ask it to teach you a method, facilitate a session, or join in as a participant.
- **Keep a record.** When you wrap up, Diamonds offers to record what changed, in the tool your team already uses where it can.

It coaches by default. It asks one question at a time, and it will point out when you're about to build something that hasn't been checked with the people it's for.

## Add Diamonds to your project

You need Python 3.8 or later. From the root of your project, run:

```sh
curl -fsSLO https://raw.githubusercontent.com/whatcouldbe/diamonds/main/packaging/install.py
python3 install.py
rm install.py
```

On Windows, use `python` instead of `python3`, and download `install.py` from that address in your browser if `curl` isn't available.

The installer adds two things to your project and touches nothing else:

- **`.github/skills/diamonds*/`**: the Diamonds coach and one skill for each method and session.
- **A short Diamonds section in `AGENTS.md`.** If you already have an `AGENTS.md`, the section is added at the end, between two marker comments, and the rest of your file is left as it is. If you don't have one, the installer creates it.

Then:

1. Commit the changes, so your whole team gets Diamonds.
2. In VS Code, open Copilot Chat and switch it to **Agent**. A strong model gives the best coaching.
3. Say hi, or ask about the work in front of you. On a first run, Diamonds looks at your project, tells you briefly what it sees, and asks what you're trying to accomplish. It also offers a few choices that fit what it saw, such as planning a quick test of a prototype, so you don't have to know what to ask for. You can always answer in your own words.

### Options

- **Your team also uses Claude Code:** add `--tool both`. See [Claude Code setup](claude-code.md#if-your-team-also-uses-github-copilot).
- **Keep your `AGENTS.md` as it is:** run `python3 install.py --no-agents-md --instructions-file`. Diamonds then goes in `.github/instructions/diamonds.instructions.md` instead. VS Code reads that file, but some other Copilot surfaces don't, so the `AGENTS.md` section is the safer default.
- **Use a different skills folder:** `--skills-dir .agents/skills`, for example.
- **Install from a copy of the Diamonds repo you already have:** `--source path/to/diamonds`.
- **Install from a fork or a private copy:** `--repo owner/name`. For a private repo, set `GH_TOKEN` to a token that can read it.

## Update Diamonds

From the root of your project:

```sh
python3 .github/skills/diamonds/scripts/update.py
```

It replaces the Diamonds skill folders with the latest version and refreshes the Diamonds section in `AGENTS.md`. It reuses the options you installed with. Your own files, and anything you've written outside the Diamonds markers, stay as they are. Commit the result.

The installed version is in `.github/skills/diamonds/installed.json`.

## Where Diamonds keeps its record

Diamonds asks before it records anything. When you say yes, it first asks where your team already keeps its work, such as Azure DevOps, Jira, GitHub Issues or Notion, and records there if Copilot can reach it. If your team has no such place, it keeps a `diamonds-vault/` folder at the root of your project.

## Trying Diamonds without installing it

To look around first, clone this repository, open the Diamonds folder itself in VS Code (**File → Open Folder…**), and say hello in Copilot Chat in Agent mode. Copilot reads `AGENTS.md` at the top of the Diamonds folder. Diamonds won't know about your own project this way, so install it when you're ready to use it for real work.

## If Diamonds doesn't show up

- Check that Copilot Chat is in **Agent** mode.
- Check that `AGENTS.md` at the root of your project has the Diamonds section, or that `.github/instructions/diamonds.instructions.md` exists.
- Start a new chat after installing. Copilot reads these files when a chat starts.
- If you use VS Code's older Local agent, check that the setting `chat.useAgentsMdFile` is on. It is on by default.
