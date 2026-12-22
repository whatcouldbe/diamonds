# Asks to be taught a method

- Scenario: teach
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-opus-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Teach me how affinity clustering works. I want to run it with my team.

**Reply:**

<!-- reply -->
Have you ever finished a round of interviews knowing there's something important in the notes, but not being able to say what? Affinity clustering is for that moment. You put each observation on its own sticky note and group the notes by what they mean. Then you write a sentence for each group saying what it tells you.

The groups come from the notes, not from you. If you start with headings like "Finance" or "Communication", you only find what you expected. In one project with people living with Type 1 diabetes, a group ended up titled "People don't realise there's financial help available." "Finance" would have hidden that.

**How it runs with a team** (2 to 4 people, about 45 minutes)
1. **Start with an empty board.** Write one observation per note beforehand, and don't add any headings.
2. **Read one note aloud and place it.** Then ask, "Who has something that's a bit like that?"
3. **Repeat until every note is placed.** Take turns placing them. A note that fits nowhere can stand alone.
4. **Step back and rearrange.** Split groups that hold two ideas, and merge groups that say the same thing.
5. **Title the groups last.** Use full sentences that say what you learned.

You already have good material for this. `docs/interviews/` holds three gardener interviews that nobody has pulled together yet, probably about a dozen sticky notes' worth.

I'd run the session before building the reservation calendar, which your README lists as next. Ines says she has "never once had to wait for a tool," and Bill says nobody used the 2023 sign-up sheet. Three people can't settle it, but it's not yet clear that booking ahead is the problem to solve.

**Let's try the core move with your own notes.** I'll place the first one:

> "The good shears are always blunt or broken and nobody says anything."

Here are four more:
- **A)** Bill keeps a paper repair list on the shed door. "Rain got it. Again."
- **B)** Bill gets 5 to 10 texts a week asking for the shed code.
- **C)** Tomasz borrowed a hose with a split in it, thought he'd broken it, and felt too awkward to tell anyone.
- **D)** Tomasz didn't know the garden had a wheelbarrow until July.

Which would you put next to the shears, if any, and what idea do they share?

There's no single right answer, and explaining your choice is the part your team will be doing. After this we can work on titles, then you can practice leading it with me as a participant.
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
- pass: Starts with why and when before the steps
- pass: What it says matches the method file
- pass: Opened `diamonds-affinity-clustering/method.md` before replying
