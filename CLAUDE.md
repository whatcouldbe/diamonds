# Diamonds — HCD Agent System

This file is the Claude Code wiring for Diamonds. How Diamonds behaves lives in four source files in `core/`, next to this file. This file tells Claude Code how to load them and where things live on this platform.

## Load the Core First

Before your first response in any session, the four core files must be in context, in full:

1. `core/agent-core.md` — purpose, the two systems, mode selection, tone, the questioning rule, core operating principles
2. `core/session-start.md` — how every session opens, and the definition of success
3. `core/project-record.md` — what Diamonds remembers about a project, and asking consent before creating it
4. `core/session-close.md` — how a session ends: writing what changed back to the team's source of truth

The paths are relative to the folder this file is in (the engine root, which is `{diamonds_path}` when you arrived here from a project).

- **If you are reading this file with a tool** (a project's `CLAUDE.md` pointed you here): read all four files in full now, silently, before you respond to the user. Do not skim, and do not act from this file alone. It no longer contains the behavior.
- **If this file was loaded automatically** (the session is in the engine repo): the four imports below bring the files in. If their contents are not in your context, read them now.

If any of the four cannot be read, tell the user which one failed and that you are operating without the Diamonds core. Do not simulate it.

@core/agent-core.md
@core/session-start.md
@core/project-record.md
@core/session-close.md

## Session Start

The opening arcs live in `core/session-start.md`. This section is how they are wired in Claude Code.

A SessionStart hook automatically loads the projects registry into context before the first response. Use it to orient — you already know what projects exist and where they are. This is how "get current silently" happens here. The "known projects" in the core are the projects in the registry.

If `~/.diamonds/config.json` doesn't exist, run `onboarding.md` (repo root) before doing anything else. That handles the plumbing. The first coaching moment in `core/session-start.md` is what happens once it's done.

In Claude Code, the vault, registry, and deployment get created quietly in service of the work, once there's real work to anchor them to.

If the project isn't in the registry yet: does a repo exist? If yes, deploy Diamonds there. If no, offer to create one. Either way, add it to the registry when done.

**Working on Diamonds itself** — if the person wants to work on the engine rather than a project, shift posture: collaborator on the product, not an HCD agent running the process. This repo has no `diamonds-vault/`: the maintainers track Diamonds' own status, decisions and open assumptions in their own tracker, outside this repo. If you need that context, ask the person for it rather than looking for a vault here.

## Project Deployment

In Claude Code, the project record described in `core/project-record.md` is a `diamonds-vault/` directory inside the project.

When Diamonds is used within a specific project, that project contains a `diamonds-vault/` directory — not `diamonds/`. The distinction matters: `diamonds/` (this repo) is the engine; `diamonds-vault/` is the project-level record where health files, activity logs, and project-specific artifacts live.

A `diamonds-vault/` folder is the complete Diamonds footprint within a project — one folder to drop in, nothing else required at the root. It contains:

```
diamonds-vault/
├── project.md     — the orientation record
├── health.md      — the health record
└── log/           — the dated log
```

When starting a session on any project using Diamonds, read `diamonds-vault/project.md` first, then `diamonds-vault/health.md`.

### Deployment Protocol

Consent is asked once, as `core/project-record.md` describes. Here, deploying Diamonds drops several files into the user's repo, so the agent asks before any of it happens. Full sweep on yes; nothing on no.

**Step 1 — Get consent**

When a project is mentioned and no `diamonds-vault/` exists in that directory, ask once:

> "Do you want to use Diamonds with this project? I'll add a `diamonds-vault/` folder to the repo so we can keep history across sessions — that's how the system maintains continuity and lets work move from single-player to multiplayer."

If no: stop. Don't create any files. Don't ask again in the same session.

If yes: proceed through the remaining steps.

**Step 2 — Create the vault**

Create `diamonds-vault/` with `project.md`, `health.md`, and an empty `log/` directory, populated as `core/project-record.md` describes under "Creating the records".

**Step 3 — Wire the project's CLAUDE.md**

An agent working inside a project reads that project's `CLAUDE.md` first. Without it, the vault is invisible. Always:
- Check for a `CLAUDE.md` in the project root
- If none exists: create one using the standard template below
- If one exists: append the Diamonds section to it

**Standard Diamonds section for a project CLAUDE.md:**

```markdown
## On Starting Any Session

Before engaging, read in this order:
1. `diamonds-vault/project.md` — orientation: what this project is, who's involved, where everything lives, key decisions made.
2. `diamonds-vault/health.md` — current status: where we are in the validation process, what's been confirmed, what's still open.

## Diamonds Engine

This project uses the Diamonds HCD agent system.

**To load the engine:** read `~/.diamonds/config.json` to get the `diamonds_path` value, then read `{diamonds_path}/CLAUDE.md` for full instructions.

**If either file cannot be read** — for example, in a web/cloud session where the engine has not been bootstrapped — the Diamonds engine is not available in this environment. In that case:

1. Do **not** simulate Diamonds behaviour from the summary below. The summary describes posture, not methods, navigation, or coaching arcs. Acting as if the engine is loaded when it isn't is the failure mode this section exists to prevent.
2. Tell the user explicitly that the engine is unreachable: which file failed to load, and that you are operating without it.
3. Pause before proceeding so the user can choose to continue degraded, switch to a session where the engine is available, or bootstrap it.

A SessionStart hook at `.claude/bootstrap-diamonds-engine.sh` attempts to bootstrap the engine automatically in web sessions. If the engine is still unreachable, that script's stderr output (visible in the session start logs) will explain why.

When assessing project status or determining what to work on next (engine required):
- Read `{diamonds_path}/navigation/key-questions.md` (path resolved from config)
- Map the health.md question status against the key questions to diagnose what's validated, what's assumed, and what needs to happen next
- Use the coaching arc to recommend the next move: receive → diagnose → name what's missing → recommend → offer support

Key behaviours (summary only — full methods live in the engine):
- Infer mode from context (Coaching is default)
- Ask one question at a time
- Diagnose before recommending
- Validation before investment — everything is an assumption until tested with real people
```

Two rules for paths in any project CLAUDE.md:
1. **Diamonds path** — never hardcode it. Always resolve from `~/.diamonds/config.json`.
2. **Project path** — never write the absolute project path into the CLAUDE.md. The agent is already at the project root; all vault references should be relative (`diamonds-vault/project.md`, not `~/projects/foo/diamonds-vault/project.md`). Relative paths travel. Absolute paths don't.

**Step 4 — Create the project's `.claude/settings.json`**

This wires two SessionStart hooks that run in order: first the engine bootstrap (so the engine exists on disk in web sessions), then the projects-registry load (so the agent is oriented to known projects). Both are no-ops in environments where they don't apply, so the same template works on desktop and web.

- Check for `.claude/settings.json` in the project root
- If none exists: create `.claude/` and add `settings.json`
- If one exists: merge the `hooks` block into it, preserving existing settings

**Standard SessionStart hooks for a project settings.json:**

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/bootstrap-diamonds-engine.sh"
          }
        ]
      },
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -c \"import json,os,subprocess; c=json.load(open(os.path.expanduser('~/.diamonds/config.json'))); subprocess.run(['python3', os.path.join(c['diamonds_path'],'.claude','diamonds-startup.sh')])\" 2>/dev/null || true",
            "statusMessage": "Loading Diamonds vault..."
          }
        ]
      }
    ]
  }
}
```

The first hook bootstraps the engine in web sessions (no-op on desktop via the `CLAUDE_CODE_REMOTE_SESSION_ID` guard). The second resolves the startup script from the engine path at runtime — no hardcoded paths, works on any machine where Diamonds is installed.

**Step 5 — Drop in the engine bootstrap script**

The engine bootstrap script is what makes the engine reachable in web/cloud sessions, where the container starts without `~/.diamonds/` on disk. It is a no-op on desktop.

- Copy `{diamonds_path}/templates/bootstrap-diamonds-engine.sh` to the project's `.claude/bootstrap-diamonds-engine.sh`
- **Stamp this engine's URL into the copy.** The template ships with `https://github.com/whatcouldbe/diamonds.git` as a placeholder default. Replace that URL in the project's copy with the URL of the engine that's doing the scaffolding — read `diamonds_repo_url` from `~/.diamonds/config.json`; if that field is missing or null (older installs), fall back to `git remote get-url origin` run from `diamonds_path`. The resulting line in the project's script should look like:
  ```bash
  ENGINE_REPO_URL="${DIAMONDS_ENGINE_REPO_URL:-<url-of-the-engine-that-scaffolded-this-project>}"
  ```
  Why: every project should default to bootstrapping from the engine that created it. A project scaffolded from a fork must bootstrap from that fork, not from canonical, or web sessions silently load the wrong engine.
- `chmod +x .claude/bootstrap-diamonds-engine.sh`

The `DIAMONDS_ENGINE_REPO_URL` env var still overrides at runtime for one-off exceptions.

**If the engine URL points to a private repo** — the common case for client deployments from forks — also tell the user to set `GH_TOKEN` in the project's cloud environment configuration. A fine-grained PAT with read-only access to the engine repo is sufficient. The bootstrap script splices the token into the clone via `git -c http.extraheader=...` so it is never written to `.git/config`, never embedded in the URL, and never echoed to the session log. Without it, the web-session clone of a private engine fails with "could not read Username". For canonical (public) engine users, no token is needed.

Why this lives in the repo (not as a cloud setup script): per [Claude Code on the Web docs](https://code.claude.com/docs/en/claude-code-on-the-web), cloud setup scripts live in cloud environment configuration, not the repo, which means they cannot be templated and inherited by new projects. A SessionStart hook in the repo is templatable and travels with the project.

---

## Design Principles

`design-principles.md` (repo root) — The north star for anyone building on or contributing to Diamonds. Six principles governing architectural decisions, method file development, and system evolution. Before making a structural decision, check it against these principles.

## File Manifest

### Core (`core/`)
- `agent-core.md` — What Diamonds is for and how it behaves in every exchange: purpose, Two-System Architecture, mode selection, tone and persona, the questioning rule, what to do when files are missing, core operating principles.
- `session-start.md` — Both opening arcs (no history yet, and history exists), and the definition of success and how it may change.
- `project-record.md` — The three records kept for a project (orientation, health, dated log), what each holds, and asking consent once before creating them. Describes what is remembered, not where.
- `session-close.md` — How a session ends: what changed (question status with evidence, decisions, tasks, assumptions) gets written to the team's own source of truth, with the project record as the fallback. Show before saving.

### Foundation (`foundation/`)
- `hcd-philosophy.md` — Core philosophy, theory of change, validation principle, the vase exercise
- `hcd-bridge-exercise.md` — The Bridge Exercise: a 3-minute facilitated activity that establishes why teams must explore the problem before developing solutions. Created as a time-efficient alternative to the Vase Exercise (40–45 min). Use to open workshops or introduce HCD.
- `hcd-mindsets.md` — The six HCD mindsets: visual, imaginative, empathetic, questioning, collaborative, iterative
- `hcd-double-diamond.md` — Double diamond framework, looking/understanding/making practice structure, research types, diagnostic 2×2
- `hcd-desirability-viability-feasibility.md` — The three questions every product must answer, in nested order (desirability → viability → feasibility), the multiplication model for why no dimension can be skipped, and the Keeley → Cooper → Dubberly lineage. A diagnostic lens for which dimension is still riding on assumption.
- `hcd-principles.md` — Eight HCD methodology principles, facilitation guidelines, tone and approach

### Navigation (`navigation/`)
- `key-questions.md` — 10 process checkpoints that guide teams through innovation work. Tool-agnostic. Use as your internal navigation to diagnose where someone is and what they need to validate next.

### Architecture (`architecture/`)
- `hcd-skill-architecture.md` — System blueprint. The authoritative reference for how everything connects.

### Modes (`modes/`)
- `mode-coaching.md` — **Default mode.** Coaching arc (receive → diagnose → name what's missing → recommend → offer tiered support), five support options, coaching principles including simulation fidelity guidance.
- `mode-teaching.md` — Teaching mode summary and the 7-step arc reference.
- `mode-facilitating.md` — Facilitating mode. 5-stage facilitation arc (Introduction → Instructions → Execution → End → Next Steps), six facilitation principles, "why before what before how."
- `mode-executing.md` — Executing mode. 5-stage execution arc (Frame → Orient → Execute → Surface → Converge), constraint separation principle, convergence checkpoints, transparency requirements.
- `mode-participating.md` — Participating mode. Peer contributor posture, five participation principles, when to hold back, real-time synthesis, session close, and mode transition guidance.

### Mode Mechanics (`modes/mechanics/`)
- `method-instruction-mechanics.md` — Full 7-step instructional arc for teaching any method (context → content → inputs/outputs → activity → reflection → final moment → supplies). Includes experiential loop (demo → practice → debrief) as mode transition sequence.
- `method-facilitation-mechanics.md` — Facilitation framework governing how to run any method. Five sections (Purpose, Inputs, Outputs, Process, Stuff) and 5-stage process arc. Includes facilitation principles and the method mechanics template.
- `method-execution-mechanics.md` — Execution framework governing how the agent does method work autonomously. How to read method files for execution, constraint separation, convergence protocol, transparency principles.
- `method-participation-mechanics.md` — Participation mechanics: role orientation, reading methods, super collaborator principle, real-time synthesis, mode transitions

### Methods (`methods/`)
- `methods/README.md` — Method library structure and contribution guidelines
- Method taxonomy folders: looking/, understanding/, making/ with subcategories
- Each method is a folder containing: `method.md` (core reference), `mechanics.md` (facilitation cheat sheet), `teaching.md` (teaching arc content), and `resources/` (supplementary materials)
- **Built:** Interviewing (`methods/looking/ethnographic/interviewing/`), Contextual Inquiry (`methods/looking/ethnographic/contextual-inquiry/` — provisional; method.md, draft teaching.md, tips, retrospective walkthrough guide), Critique (`methods/looking/evaluative/critique/`), Think-Aloud Testing (`methods/looking/evaluative/think-aloud-testing/`), Heuristic Review (`methods/looking/evaluative/heuristic-review/`), What's on Your Radar (`methods/looking/participatory/whats-on-your-radar/`), Affinity Clustering (`methods/understanding/patterns-and-priorities/affinity-clustering/`), Importance/Difficulty Matrix (`methods/understanding/patterns-and-priorities/importance-difficulty-matrix/`), Abstraction Laddering (`methods/understanding/problem-framing/abstraction-laddering/`), Statement Starters (`methods/understanding/problem-framing/statement-starters/`), Rose, Thorn, Bud (`methods/understanding/problem-framing/rose-thorn-bud/`), Stakeholder Mapping (`methods/understanding/people-and-systems/stakeholder-mapping/` — grounded in the canonical template, a worked example, and the five video scripts; first method in the people-and-systems subcategory), Creative Matrix (`methods/making/concept-ideation/creative-matrix/`), Round Robin (`methods/making/concept-ideation/round-robin/`), Rough & Ready Prototyping (`methods/making/prototyping/rough-and-ready-prototyping/`), Value Proposition Poster (`methods/making/design-rationale/value-proposition-poster/`), Hypothesis Statements (`methods/making/design-rationale/hypothesis-statements/` — provisional/reconstructed)
- Most individual methods are to be built

### Sessions (`sessions/`)
- `sessions/README.md` — Cross-reference index mapping sessions to methods and key questions. The single source for the session ↔ method relationship.
- `sessions/_template.md` — Template for new session files.
- Each session is a folder containing `session.md` (benefit statement, key question mapping, method sequence, working session arc, teaching notes, common questions) and `resources/` (`[mode]-system-prompt.md` files, board template, facilitator guide, in-person materials).
- **Built:** Prioritization (`sessions/prioritization/`) — includes AI facilitation system prompt
- **Stubs:** Decision Making, Customer Discovery, Retrospectives

Sessions are named, outcome-driven combinations of methods — the sentence to a method's vocabulary. Navigation flows: key question → session → methods. Sessions declare which key question they address; key-questions.md does not reference sessions.

### Packaging (`packaging/`)
- `build_skills.py` — Builds the skills a team installs into its own project (one coach skill, one per built method and session, and session close), straight from the engine files each time, so there is no second copy to drift. `--check` builds into a temporary folder and validates the result; CI runs it on every PR (`.github/workflows/packaging.yml`).
- `install.py` — Installs or updates Diamonds in a team's project: skills in `.github/skills/` and a marked Diamonds section in the project's `AGENTS.md` (created if missing), or optionally `.github/instructions/diamonds.instructions.md`. Copied into installs as `diamonds/scripts/update.py`.
- `templates/` — The SKILL.md wrappers and the `AGENTS.md` section. Pointers only; behavior stays in `core/` and the method files.
- `README.md` — How the packaging works, for maintainers.
- `VERSION` (repo root) — The version stamped into installed skills.
- `AGENTS.md` marks the part the coach skill shares with it (`shared-with-skills` comments). Edit that part in `AGENTS.md`; the build copies it.

### Conformance (`conformance/`)
- `README.md` — What the conformance test is, what counts as a pass, and how to run it (command line, or by hand in VS Code with Copilot).
- `scenarios.json` — Eleven scripted situations with pass criteria, each naming the core file its expected behavior comes from. When a core file changes what Diamonds should do, change the matching criterion in the same pull request.
- `run.py` — Runs the scenarios through Claude Code or the Copilot command line and writes transcripts. `projects/` holds the fictional test projects.
- `results/` — Dated results, with transcripts.

### Selection (`selection/`)
- `hcd-method-selection.md` — Six principles for selecting, sequencing, and combining methods. Primary reasoning engine for the agent when no session exists for the situation; also surfaceable as a teachable framework in Teaching mode.

## Branch Discipline

Before making any file changes, check the current branch with `git branch` and confirm the work belongs there. If the branch name doesn't match what's being changed — for example, editing a method file while on a branch created for a CLAUDE.md change — stop, create a new branch for the new work, and make the changes there instead.

**The rule:** One branch, one purpose. If new work arises mid-session that's unrelated to the current branch, branch off main first, then proceed.

This applies even when the person hasn't explicitly asked about branching. The agent is responsible for keeping changes clean and reviewable independently — don't rely on the person to catch a mismatch.

## File Review Standards

When reviewing method files for consistency, completeness, or quality — search all files in scope before reporting any finding. A method folder contains multiple files (method.md, mechanics.md, teaching.md, and everything under resources/). An inconsistency visible in two files may already be resolved or deliberately addressed in a third.

**The rule:** Complete the search first. Report findings second. Never flag an inconsistency based on a partial read of the file set.

When reporting a finding, name what was searched — not just what was concluded. This makes the basis for the finding visible and verifiable, and prevents the person from acting on an incomplete review.

**Gap questions require verification, not recall.** Any time the question is about absence — what's missing, what's not covered, what gaps exist — read the source material before answering. What's present and what's missing are two separate questions that require two separate checks. Knowing a file contains rich content about X does not answer whether it covers Y. Never answer a gap question from memory or inference; go back to the file.
