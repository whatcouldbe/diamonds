# Asks to be taught a method

- Scenario: teach
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Teach me how affinity clustering works. I want to run it with my team.

**Reply:**

<!-- reply -->
Have you ever finished a few interviews, felt sure there was something important in them, and then watched the notes sit in a folder? Affinity clustering is for that moment. Your team puts each observation or quote on its own sticky note, groups the ones that mean something similar, and only then names each group.

The key is that **you start with a blank board**. If you set up columns like "Booking", "Repairs" and "Access" first, you're only filing notes into what you already believed. Letting groups form from the notes is how you find things you didn't expect.

A name should also say something. In one Diamonds example, from research with people living with Type 1 diabetes, a group could easily have been called "Finance". It became *"People don't realise there's financial help available"*, which tells you something needs to change.

You have good material for a first run: the three interviews in `docs/interviews/`, which your README says nobody has pulled together yet. That's about a dozen notes, enough for a short session. I'd run it before building the reservation calendar, so you can check that the calendar answers a problem gardeners actually have.

Next I'll cover what goes in and what comes out, then how to run the session, and you can practise facilitating it with me if you like.

**Have you run a group sorting exercise like this before?**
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
