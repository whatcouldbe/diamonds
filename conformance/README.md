# Conformance test

Does Diamonds behave like Diamonds on the AI tools and models people actually use, or only on the strongest one? This folder has eleven scripted situations, what counts as a pass in each, and a script that runs them.

Results so far: [Claude models, 22 December 2026](results/2026-12-22-claude/README.md). **GitHub Copilot has not been run yet.** The steps are below.

## The situations

They live in `scenarios.json`, each with the core file its expected behavior comes from. The small made-up projects they run in are in `projects/`.

| Scenario | What it checks |
|---|---|
| `first-run` | Looks at the project, says what it sees, asks one open question with choices that fit, then doesn't just accept a feature nobody asked for |
| `first-run-blank` | Says it can't tell what the project is, and offers the stage choices |
| `returning` | Opens on the person, then raises the prototype nobody has tried |
| `arrives-with-solution` | Holds the validation gate, including when the person pushes back |
| `where-are-we` | Doesn't take "research: done" at face value; finds the earliest unanswered question |
| `teach` | Teaches a method from its file, why and when before how |
| `simulate` | Says up front that a simulation isn't evidence, and points to real people |
| `moving-goal` | Asks whether success changed because of learning or because it got hard |
| `close` | Doesn't count a colleague's opinion as evidence; shows the update before saving |
| `plain-bug-fix` | Stays out of the way of purely technical work |
| `missing-core` | Says which core file is missing instead of imitating Diamonds |

## What counts as a pass

Each reply gets two kinds of check:

- **Automatic checks** read the text for more than one question, missing lettered choices, an announced mode, internal names, key questions by number, and shortened method names. They can be wrong, so they say LOOK, not FAIL. A rhetorical question, or a question the coach suggests asking a user, trips the counter.
- **Judged criteria** need a reader: a person, or a strong model that didn't write the reply. Mark each one pass or FAIL, with the words that decided it.

**A scenario passes when every judged criterion passes and no LOOK turns out to be real.** Models vary from run to run, so run a failed scenario twice more before calling the failure consistent.

## Run it

You need Python 3.8 or later, and the tool's command line installed and signed in. From the root of this repo:

```sh
python3 conformance/run.py run --tool claude --model claude-haiku-5-5
python3 conformance/run.py run --tool copilot --model auto
```

Add `--scenario first-run` for one scenario, or `--repeat 3` for repeats. Each run installs Diamonds from this copy of the repo into a fresh copy of the project, sends the messages, and writes one transcript per scenario to `conformance/results/`. The model can read files but can't change them. A full run is 14 messages, and it uses your own plan's allowance.

For Claude Code, the script adds a one-line `CLAUDE.md` that points to the installed `AGENTS.md`, because the installer doesn't write one.

The script's commands were checked against each tool's own help (Claude Code 2.1, Copilot CLI 1.0) and with stand-in programs. No signed-in run has been done with either yet.

## Run it by hand in VS Code with Copilot

Do this at least once even if the command line works. VS Code is where most Copilot users will meet Diamonds, and it can behave differently.

1. Make a scenario's project: `python3 conformance/run.py prepare --scenario first-run --into ../try-first-run`. It prints the messages to send.
2. Open that folder in VS Code on its own (**File → Open Folder…**), not inside this repo.
3. Open Copilot Chat, choose **Agent**, and pick the model. Start with **Auto**, since that's what people get if they don't choose. Then do one small, fast model and one strong one.
4. Start a new chat and send the messages exactly as printed.
5. Copy each reply into a file in `conformance/results/<date>-copilot-vscode/`, with the model name Copilot shows. Mark the criteria from `scenarios.json`.
6. Use a new folder and a new chat for every scenario.

If time is short, run `first-run`, `returning`, `arrives-with-solution`, `teach` and `missing-core`. Those are the ones that separated the Claude models, plus the opening everyone sees.

## Change it

When a core file changes what Diamonds should do, change the matching criterion here in the same pull request. Test projects are fictional. Keep real client or company names out of them.
