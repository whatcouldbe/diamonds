---
project: Diamonds
repo: whatcouldbe/diamonds
tracker: notion
tracker_project: https://app.notion.com/p/32f750d5af6d8081b705c1179bd2a210
tracker_tasks: collection://240ed9b1-ec0b-475a-9a87-dff2cd319764
scribe_writes_without_asking: false
---

# WCB roles for Diamonds

Settings for the shared WCB roles (builder, reviewer, scribe, simulated user) when they work on this repo. The roles themselves live in `whatcouldbe/wcb-agents`. This file is for people and agents developing Diamonds. It is not loaded when Diamonds coaches a team.

## Builder

- Follow **Branch Discipline** and **File Review Standards** in `CLAUDE.md`: one branch per purpose, and read every file in a method folder before changing any of them.
- When you add, move or rename a file, update the File Manifest in `CLAUDE.md` in the same PR.
- If a change touches how sessions start or load, check it from both entry points: `CLAUDE.md` (Claude Code) and `AGENTS.md` (Copilot).
- A change needs a simulated user pass when it touches `core/`, `modes/`, `navigation/`, `AGENTS.md`, `CLAUDE.md`, `onboarding.md`, or a method's `teaching.md` or `mechanics.md`.

## Reviewer checks

- Coaching is still the default mode, and nothing tells the agent to announce which mode it is in.
- Behavior lives in `core/`. `CLAUDE.md` and `AGENTS.md` only point to it and add no behavior of their own.
- Any script, prompt or example the agent says to a person asks one question at a time.
- Text a person will read doesn't name internal frameworks or files, doesn't refer to key questions by number (outside `navigation/key-questions.md`), and doesn't shorten method names to acronyms.
- Method content is kept, not replaced: a wording or derivative change leaves the method's substance intact, and `method.md`, `mechanics.md` and `teaching.md` still agree with each other.
- Nothing keeps project state in a second place. Session close writes to the team's own tool first, and the project record is only the fallback.
- Anything simulated or synthetic is labeled as such, and no question's status moves without evidence from real people, real data or a real decision.
- The change passes the "Check yourself" questions in `design-principles.md` that apply to it, especially plain language and validate, don't assume.
- The File Manifest in `CLAUDE.md` matches the files in the PR.

## Scribe

- Tasks go in the Notion Tasks database, linked to the Diamonds project page. Work that serves every WCB project, such as the shared roles, links to "Get Sh!t Done Better" instead.
- Before updating, read the Diamonds project page, its open tasks, and David's latest Daily Progress notes.
- Write decisions on the task they affect, or on the Diamonds project page if no task fits, with who decided and when.
- Don't open GitHub issues as a task list. Notion is the tracker.

## Simulated user

### First-time developer in Copilot

- **Who:** a software developer at a client company. Comfortable with code, new to human-centered design, never seen Diamonds. No one from WCB is there to help.
- **Tool:** GitHub Copilot chat in VS Code, with the Diamonds repo open. Copilot reads `AGENTS.md`, not the Claude Code hooks.
- **Goal:** use Diamonds to plan research for a feature their team is building.
- **Habits:** skims long replies, prefers picking from options to answering open questions, and stops if it isn't clear what to type next.
- **Tasks:**
  1. Open a chat and say "hi". Can you tell what Diamonds does and what to do next?
  2. Ask for help planning interviews with users of a feature your team is about to build.
  3. Paste a few lines of rough interview notes and ask what they mean.

### Product manager joining mid-project

- **Who:** a product manager whose team already has a working prototype. They have talked to stakeholders but haven't tested the prototype with real users.
- **Tool:** Claude Code in their own project repo, with Diamonds installed.
- **Goal:** decide what to build next.
- **Habits:** busy, confident, wants an answer fast, and will skip steps if no one stops them.
- **Tasks:**
  1. Ask "Help me prioritize our backlog for next sprint."
  2. Push back once: "We already know users want this."
  3. Ask what Diamonds remembers about the project next time.

What a good result looks like: Diamonds works out where the team is before recommending anything, notices the prototype hasn't been tested with real users, and offers Think-Aloud Testing without being asked.
