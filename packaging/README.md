# Packaging

This folder turns the Diamonds engine into skills a team installs into its own project. Teams use `install.py`. Maintainers only need this page when they change how Diamonds is packaged.

## What a team gets

```
their-project/
├── AGENTS.md                         their file, plus a Diamonds section between marker comments
└── .github/skills/
    ├── diamonds/                     the coach
    │   ├── SKILL.md                  how to load Diamonds in a team's project
    │   ├── references/               core/, modes/, navigation/, selection/, foundation/, architecture/
    │   ├── scripts/update.py         a copy of install.py
    │   └── installed.json            version, source and options, used by updates
    ├── diamonds-close-session/       points to core/session-close.md
    ├── diamonds-<method>/            one per built method: SKILL.md plus the method's own files
    └── diamonds-<session>-session/   one per session: SKILL.md plus the session's own files
```

That is the GitHub Copilot install. With `--tool claude` the same skills go in `.claude/skills/`, and the always-on text goes in `.claude/rules/diamonds.md` instead of `AGENTS.md`. With `--tool both`, the skills go in `.claude/skills/`, which Copilot also reads, and both always-on files are written.

Claude Code gets a rules file, not a section in `CLAUDE.md`, for two reasons. It loads whether the project has a `CLAUDE.md`, an `AGENTS.md` or neither, and creating a `CLAUDE.md` would stop Claude Code reading a team's `AGENTS.md`. It's also a file of its own, so an update never edits the team's instructions.

The `AGENTS.md` section, or the rule, is what makes Diamonds always on. Skills load only when a request happens to match their description, and a team about to skip validation won't phrase it as a request for help. The section tells the agent when to load the coach.

## How the build works

`build_skills.py` builds everything from the engine files each time. Nothing in this folder is a copy of method or core content:

- Method and session folders are copied as they are. Their `SKILL.md` comes from `templates/method.md` or `templates/session.md`, filled in from the name, description and heading in `method.md` or `session.md`.
- The coach copies the engine folders it needs into `references/`, and fills `templates/coach.md` with a map from engine paths to installed paths. Its opening and order of work are copied from the part of the root `AGENTS.md` marked `shared-with-skills`, so the two entry points can't disagree.
- Files over 1 MB (large images) are left out.

So when a method changes, the next install or update picks it up. There is nothing to regenerate by hand.

## The check

`python3 packaging/build_skills.py --check` builds into a temporary folder and checks that every skill has a valid name and description, that every file the coach points to is installed, and that every built method a core file names has a skill. CI runs it, plus an install and an update for each tool into a small test project, on every pull request.

## Versions

`VERSION` at the repo root is stamped into every installed `SKILL.md` and into `installed.json`. Raise it when a change would matter to a team that has installed Diamonds. Updates install from `main` unless a team chose another ref.

## Templates

The templates are wiring, not behavior. They say where things are and when to load them. Anything about how Diamonds coaches belongs in `core/` or the method files, and the templates point to it. Template values use `${name}`.

## Not built yet

- A plugin (Claude plugin and Agent Plugins 1.0 manifests) for teams that want updates without running a script.
- Microsoft 365 Copilot, which needs its own regrouped package.
