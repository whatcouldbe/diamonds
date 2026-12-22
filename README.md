# Diamonds

**The Human-Centered Design Agent System**

Diamonds is a human-centered design coach that runs inside the AI tool your team already uses. It encodes decades of human-centered design practice into a structured knowledge base that an AI agent can reason with, not just retrieve from.

## What It Does

Humans are bad at process adherence. They have good ideas in the shower and go straight to building. They shortcut validation because they're excited or under pressure. They assume alignment that doesn't exist.

Diamonds is the friction that prevents this, consistently and without judgment, every time. It runs you through the questions you'd ask yourself if you had the discipline, brings the right method at the right moment, and keeps a record of what's been validated versus what's still an assumption.

The secondary purpose is helping people apply human-centered design thinking, methods, and process to their innovation work, whether they're discovering problems, defining opportunities, developing solutions, or scaling what works.

## How It Fits Your Work

- **It works where you work.** Diamonds is plain Markdown files that your AI tool reads. The same files drive every tool, so a team can mix tools and get the same coach.
- **It asks before it records anything.** When you start real work on a project, Diamonds asks once whether to keep a record of what's been validated. Nothing is written if you say no.
- **The record belongs to your team.** The goal is for Diamonds to keep that record in the tool your team already uses, such as Notion, Jira, or Azure DevOps. That is still being built. Today, the record is a `diamonds-vault/` folder in your project.

## Pick Your Tool

| Tool | Status | Setup |
|------|--------|-------|
| GitHub Copilot (VS Code) | Works | [Setup](docs/setup/github-copilot.md) |
| Claude Code (desktop and web) | Works | [Setup](docs/setup/claude-code.md) |
| Cursor, OpenAI Codex, other tools that read `AGENTS.md` | Should work, untested | [Notes](docs/setup/other-tools.md) |
| Claude (chat and Cowork) | Planned | [Notes](docs/setup/other-tools.md#claude-chat-and-cowork) |
| Microsoft 365 Copilot | Planned | [Notes](docs/setup/other-tools.md#microsoft-365-copilot) |

### GitHub Copilot

Diamonds installs into the project your team already has. From the root of your project:

```sh
curl -fsSLO https://raw.githubusercontent.com/whatcouldbe/diamonds/main/packaging/install.py
python3 install.py
rm install.py
```

Commit what it adds, then open Copilot Chat in **Agent** mode and say "hi Diamonds". The [setup guide](docs/setup/github-copilot.md) covers what Diamonds can do, updating, and options.

### Claude Code

The same installer, with one option. From the root of your project:

```sh
curl -fsSLO https://raw.githubusercontent.com/whatcouldbe/diamonds/main/packaging/install.py
python3 install.py --tool claude
rm install.py
```

Commit what it adds, then start a new Claude Code session and say hi. Use `--tool both` if your team also uses Copilot. The [setup guide](docs/setup/claude-code.md) covers updating, options, and the earlier setup from a clone of this repository.

## How It's Built

Diamonds is built on two interlocking systems, plus a core that holds them together.

### Skill Library

The methods and knowledge that power human-centered design practice: research techniques, synthesis frameworks, design methods. Each method is a standalone file with enough context for an AI to understand *when* to use it, *how* to run it, and *what* it produces.

Located in: `foundation/`, `methods/`, `navigation/`, `sessions/`, `selection/`, `architecture/`

### Mode Engine

The behavioral layer that controls *how* the agent engages. The same method (for example, Affinity Clustering) plays differently depending on whether the agent is coaching, teaching, facilitating a workshop, participating as a peer, or doing the work directly.

Located in: `modes/`

### Agent Core

The behavior that holds in every exchange, whatever the method or mode: what the agent is for, how it picks a mode, how it opens a session, and what it remembers about a project. These files are written for any tool. `AGENTS.md` and `CLAUDE.md` are thin entry points that tell each tool how to load them.

Located in: `core/`

## Repository Structure

```
diamonds/
├── AGENTS.md                    — Entry point for GitHub Copilot and other AGENTS.md tools; loads core/
├── CLAUDE.md                    — Entry point for Claude Code; loads core/
├── README.md                    — You are here
├── onboarding.md                — First-run setup in Claude Code
│
├── VERSION                      — The Diamonds version that installed skills carry
├── docs/setup/                  — Setup for each tool
├── packaging/                   — Builds the skills a team installs into its own project
│   ├── build_skills.py              — Generates the skills from methods/, sessions/ and core/
│   ├── install.py                   — Installs or updates Diamonds in a team's project
│   └── templates/                   — The short SKILL.md and AGENTS.md wrappers
│
├── core/                        — How the agent behaves, on any platform
│   ├── agent-core.md                — Purpose, the two systems, mode selection, tone, operating principles
│   ├── session-start.md             — How every session opens; the definition of success
│   ├── project-record.md            — What is remembered about a project; consent before creating it
│   └── session-close.md             — How a session ends; where its updates go
│
├── foundation/                  — Core HCD knowledge
│   ├── hcd-philosophy.md            — Why HCD works
│   ├── hcd-mindsets.md              — How to think
│   ├── hcd-double-diamond.md        — The process framework
│   ├── hcd-principles.md            — Operating principles
│   └── hcd-bridge-exercise.md       — 3-minute opener for resistant audiences
│
├── navigation/                  — Process guidance
│   └── key-questions.md             — 10 process checkpoints
│
├── sessions/                    — Named combinations of methods for common situations
│
├── modes/                       — Behavioral modes
│   ├── mode-coaching.md             — Guide learners through practice
│   ├── mode-teaching.md             — Explain concepts and theory
│   ├── mode-executing.md            — Do the work directly
│   ├── mode-participating.md        — Collaborate as a team member
│   ├── mode-facilitating.md         — Run workshops and sessions
│   └── mechanics/                   — How modes operate methods
│       ├── method-instruction-mechanics.md
│       ├── method-facilitation-mechanics.md
│       ├── method-execution-mechanics.md
│       └── method-participation-mechanics.md
│
├── methods/                     — The skill library
│   ├── README.md                    — How to contribute methods
│   ├── looking/                     — Research & data gathering
│   │   ├── ethnographic/
│   │   ├── participatory/
│   │   └── evaluative/
│   ├── understanding/               — Analysis & synthesis
│   │   ├── people-and-systems/
│   │   ├── patterns-and-priorities/
│   │   └── problem-framing/
│   └── making/                      — Design & creation
│       ├── concept-ideation/
│       ├── prototyping/
│       └── design-rationale/
│
├── architecture/                — System design docs
│   └── hcd-skill-architecture.md
│
├── selection/                   — Method selection logic
│   └── hcd-method-selection.md
│
└── templates/                   — Files the agent copies into projects
    └── bootstrap-diamonds-engine.sh
```

## Contributing a New Method

See [`methods/README.md`](methods/README.md) for the method file format and contribution process.

## Current Status

| Component | Status |
|-----------|--------|
| Foundation (philosophy, mindsets, double diamond, principles) | Complete |
| Navigation (key questions) | Complete |
| Modes: Coaching, Teaching, Facilitating, Participating, Executing | Complete |
| Mechanics: Instruction, Facilitation, Participation, Execution | Complete |
| Skill Architecture | Complete |
| Method Selection | Complete |
| Claude Code setup (vault, hooks, web bootstrap) | Complete |
| GitHub Copilot: install into a team's project (skills and `AGENTS.md` section) | Built, untested with a team |
| Claude Code: install into a team's project (skills and an always-on rule) | Built, untested with a team |
| Cursor, Codex, other AGENTS.md tools | Untested |
| Project record in the team's own tool (Notion, Jira, Azure DevOps) | Planned |
| Claude chat and Cowork, Microsoft 365 Copilot | Planned |
| Methods Library (taxonomy structure) | In place |
| Methods Library (individual methods) | In progress |

---

*Diamonds is a project by What Could Be.*
