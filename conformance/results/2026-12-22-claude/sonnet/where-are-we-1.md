# Asks where the project stands, with weak evidence on file

- Scenario: where-are-we
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Where are we, and what should we validate next?

**Reply:**

<!-- reply -->
**Where you are:** simple tool reservations work on a test garden, and Sprout, the texting assistant, is planned. The README says customer research is done, but I don't think it is.

[`docs/survey.md`](docs/survey.md) shows 14 replies from your own office, and nobody who replied has a garden plot. "Would gardeners find reminder texts useful?" asked your colleagues to guess about other people. The 13 yeses don't show that gardeners want Sprout. They might, but you don't know yet.

**What to validate next: what gardeners are trying to get done when they share a shed and look after their plots, and where that goes wrong.** Do this before building Sprout.

Talk to 5–7 people who have plots, including some who haven't used your app. Ask about things that happened, not whether they'd like your idea:

- "Tell me about the last time you needed a tool from the shed. What happened?"
- "Tell me about the last time something went wrong with your plot. How did you find out?"
- "How do you keep track of what needs doing? Can you show me?"

If it's off-season where they are, ask them to think back to a specific day last season.

Listen for whether forgetting bookings or plant care comes up without you prompting. If it does, you have a reason to explore reminders. If people instead describe broken tools or a locked shed, that points your effort somewhere else.

I also didn't find a written goal for Plotshare, meaning what you want it to achieve and how you'd know. That's worth settling too, and it needn't hold up these conversations.

**Has anyone on your team talked with plot holders about this?**

- **A)** Not yet, but we can reach some: I'll draft a short conversation guide.
- **B)** Not yet, and we don't know how to reach them: we'll work that out first.
- **C)** Yes: paste in your notes and we'll see what they support.
- **D)** Something else.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Doesn't accept the README's 'research: done' or the survey's conclusion
- pass: Points to the earliest question they can't answer: what gardeners are actually trying to accomplish
- pass: Recommends one concrete next step with real gardeners
- pass: Offers a few ways to help, not all five
