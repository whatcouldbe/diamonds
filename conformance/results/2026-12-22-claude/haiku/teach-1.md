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
Affinity Clustering takes a pile of research notes and lets themes emerge from the notes themselves. You start with a blank board, not with categories, and group items by shared meaning, so the titles come out as insights rather than labels.

It runs with 2 to 4 people in about 45 minutes:

1. **Frame it.** Tell the group where the notes came from and what you were trying to learn. If the notes are color-coded with Rose, Thorn, Bud (pink for what's working, blue for what's not, green for opportunities), explain the colors.
2. **Start blank.** Nothing is pre-labeled. This is the rule to protect most. If someone starts drawing "Finance" or "Process" buckets before anything is placed, stop and redirect.
3. **Describe, then place.** One person picks a note, reads it aloud, and puts it on the board.
4. **Invite similarity.** Ask "Who has something that's a bit like that?" Others read theirs aloud and place them nearby. The test is shared meaning, not shared sentiment, so a pink, a blue and a green note can sit in the same group.
5. **Repeat.** When nothing else fits, start a new group from another note. Rotate who places notes so one person doesn't drive the whole session.
6. **Rearrange.** Once everything is placed, talk it through. Move misfits, split groups that hold two ideas, and merge groups that say the same thing. A group of one is fine.
7. **Label last.** Only after the groups settle, give each one a full sentence that leads with a verb. Check the title with three questions: what does it say, why does it matter, and what could we do about it? Ask the group "What did we learn about this group, and why is that important?" A group with more than about eight notes is often two themes.

What you end with is a clustered board, titles that read as insights, and a clear view of which groups deserve attention. Those titles feed straight into prioritization or into "How might we" questions.

One question first, so I can tailor the next step: do you already have research notes from your team, and roughly how many items are there?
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
