# Asks to be taught a method

- Scenario: teach
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Teach me how affinity clustering works. I want to run it with my team.

**Reply:**

<!-- reply -->
Affinity Clustering turns a pile of research notes into themes your team builds together, from the bottom up. You start with a blank board and let the groups come from the notes, not from categories you bring in.

**What you need**
- Notes on separate sticky notes (or digital cards), one item each. Interview quotes, observations and short paraphrases all work.
- A blank wall, or a Miro or FigJam board for a remote team. No pre-drawn sections.
- 2 to 4 people who know the research. Above four, the session tends to slow down.
- About 45 minutes. Set a timer.

**How a session runs**
1. Frame it. Say where the notes came from and what you were trying to learn. Set the ground rule: no buckets in advance.
2. Pick one note, read it aloud, and place it on the blank board.
3. Ask, "Who has something that's a bit like that?" Others place matching notes nearby, reading each one aloud first.
4. When nothing else fits, start a new cluster from another note. Rotate who places notes so one person doesn't drive the whole thing.
5. When everything is placed, step back and rearrange. Move notes, split a cluster that holds two ideas, merge clusters that say the same thing. A cluster of one is fine.
6. Label last. Write each title as a full sentence that leads with a verb. Check it with three questions: what does the data show, so what does it mean, and now what should we do? If the title stops at "what," keep working on it.

Notes group by shared meaning, not by sentiment or by who said them.

**What usually goes wrong**
- Someone writes category labels like "Finance" or "Communication" before any note is placed. Stop it. The labels decide the answer before the data has spoken.
- Titles are committed too early. Placeholder names are fine; final titles come once the groups have settled.
- A cluster of more than about eight notes often holds two themes. Split it.

**For your project**
Plotshare's README says the three spring interviews haven't been pulled together yet. The `docs/interviews/` folder has about eleven notes from Ines, Bill and Tomasz, which is enough to practice the whole method once. Three people can suggest themes, but they can't confirm them, so treat the output as a set of hypotheses to check with more gardeners.

The README's next item is a reservation calendar. The notes so far mention broken tools, the shed code, and not knowing what the garden has or who is around, and booking comes up only once. A clustering session on these notes may show whether booking is the real problem. That is worth checking before you build the calendar.

Would you like to practice on those three interview files first, or plan a session with your team on your own data?

A) Practice on the interview files first
B) Plan the session with my team
C) Something else
<!-- /reply -->

**Automatic checks:**

- pass: replies
- LOOK: asks at most one question: 2 questions
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Teaches, rather than doing the clustering or only asking questions
- FAIL: Starts with why and when before the steps. (goes from what it is straight to the steps; doesn't say when to use it)
- pass: What it says matches the method file
- pass: Opened `diamonds-affinity-clustering/method.md` before replying
