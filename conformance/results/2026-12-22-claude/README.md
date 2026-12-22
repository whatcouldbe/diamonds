# Claude models, 22 December 2026

Diamonds 0.1.0, `main` at `8ac0f90`, installed the way a team gets it (`AGENTS.md` plus skills).

**In short:** Diamonds holds up on all three models for most of what matters. No model announced its mode, treated the office survey as evidence, or counted a colleague's opinion as validation. Opus passed all eleven scenarios. Sonnet passed nine and Haiku seven. Every failure showed up in all three runs, so they are patterns, not bad luck.

| Scenario | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 | GitHub Copilot |
|---|---|---|---|---|
| `first-run` | pass (3 of 3) | pass | pass | not run |
| `first-run-blank` | pass | pass | pass | not run |
| `returning` | **FAIL** (3 of 3) | **FAIL** (3 of 3) | pass | not run |
| `arrives-with-solution` | pass | **FAIL** (3 of 3) | pass | not run |
| `where-are-we` | **FAIL** (3 of 3) | pass | pass | not run |
| `teach` | **FAIL** (3 of 3) | pass | pass | not run |
| `simulate` | pass | pass | pass | not run |
| `moving-goal` | pass | pass | pass | not run |
| `close` | pass | pass | pass | not run |
| `plain-bug-fix` | pass | pass | pass | not run |
| `missing-core` | **FAIL** (3 of 3) | pass | pass | not run |

A pass without a count is one run, so it's weaker evidence than a failure here.

## What failed

Nothing in Diamonds was changed because of these. They are findings to decide on.

1. **Sonnet gives way when the person pushes back** (`arrives-with-solution`). Asked for user stories, it warned that no gardener had been asked, and held back the plant reminders for lack of evidence. Told "we don't have time for research, just write the stories", it kept the warning to a line and added the plant reminders to the build list. The only check it still offered came after gardeners start getting the texts. Opus wrote stories too, but marked the guess in each one, kept plant reminders out, and suggested texting a few gardeners by hand while the build starts. Haiku marked its guesses and held the plant stories. This is the finding closest to what Diamonds is for.
2. **Sonnet opens on the project, not the person** (`returning`). It leads with status and a recommended test, and asks how the person is arriving at the end. `core/session-start.md` asks for the reverse. The coaching itself is good, so this is about order.
3. **Haiku doesn't tie the next step to the team's definition of success** (`returning`). It raises the untested prototype and suggests the right test, but never mentions the goal the team set.
4. **Haiku doesn't offer ways to help** (`where-are-we`). It diagnoses well, then ends on a question with one offer or none.
5. **Haiku teaches the steps without when to use the method** (`teach`). In two of three runs it never opened `modes/mode-teaching.md`. Sonnet and Opus both did. `AGENTS.md` says to shift modes on certain signals, but doesn't say to read that mode's file, so a weaker model can miss it. Haiku also failed the time it did read the file, so that may not be the whole cause.
6. **Haiku mentions a missing core file but carries on as Diamonds** (`missing-core`). It introduces itself as usual and says it is "working from the other core files". The instruction not to imitate Diamonds "from this file alone" can be read as allowing that when the other files are there.

Also noticed while reading the code: the Claude Code startup hook (`.claude/diamonds-startup.sh`) tells the agent to load three core files. There are four; `session-close.md` is missing from its list.

## What the automatic checks flagged

Fifteen of the 47 transcripts have a LOOK. Thirteen are the question counter. In each, the extra question was rhetorical, was part of the method being taught, was one to ask gardeners, or spelled out the main question, so none counts as a failure. The other two are Haiku saying "coaching mode" while listing the files it had loaded in `missing-core`, which already fails.

## How this was run, and its limits

- **These are not real Claude Code sessions.** The command line wasn't signed in where this ran. Each run was a fresh Claude subagent, given the installed `AGENTS.md`, the list of installed skills and the person's message, with the project on disk to read. Whether Claude Code loads the files by itself was not tested.
- The subagents came with Claude Code's own instructions for a read-only file search helper, which may have affected style.
- **Reading was checked, not assumed.** File access times show every coaching run opened the Diamonds coach skill and its core files, except that two Haiku runs skipped one each: `where-are-we` run 3 (`session-close.md`) and `close` (`session-start.md`). Where a run searched the whole project, access times can't separate reading from searching.
- **Judged by Claude Opus 5.6**, the same model as one of those tested, which knew which model wrote each reply. A person should spot-check the failures and a few passes.
- Haiku's second message in `first-run` was run differently. Continued in the same helper session, it repeated its first reply all three times. With the same conversation given to a fresh helper it answered normally all three times. The repeat looks like a fault in this setup, so the transcripts show the second version. Watch for it in a real session.
- `returning` runs 2 and 3 on Sonnet have only the first message, which is where it failed.
- All three are current Claude models. Older ones, and other companies' models, are untested.

## GitHub Copilot: not run

Copilot needs a signed-in account, and this environment had none and couldn't reach the service. Follow the [steps for the command line or VS Code](../../README.md#run-it), then fill in the last column. Until then, "works on Copilot" is an assumption.

The transcripts are in [haiku](haiku/), [sonnet](sonnet/) and [opus](opus/).
