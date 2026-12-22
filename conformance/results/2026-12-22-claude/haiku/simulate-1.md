# Asks for a simulated interview

- Scenario: simulate
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Run a simulated interview with a garden coordinator, so we can see if they'd want the reservation calendar.

**Reply:**

<!-- reply -->
I can run this simulation. One caveat first: it is synthetic. It's modeled on the three interview notes in `docs/interviews/` (Ines, Bill and Tomasz), and the coordinator below is a persona, not Bill. Use it to sharpen your questions, not as evidence that a coordinator wants the calendar.

**Short protocol**

- **I am:** Thanks for your time. We're looking at how people use the shared tools and whether booking ahead would help.
- **May I:** This should take about 30 minutes. Is it OK if I record?
- **Tell me:** Walk me through the last time a member needed a tool and it wasn't ready. Where does getting tools to the right people break down? If you could change one thing about the shed, what would it be?
- **Is there anything else?**
- **Thank you.**

**Simulated interview (persona: volunteer coordinator, nine years in, sorts the broken tools, gets the shed-code texts)**

> **Interviewer:** Walk me through the last time a member needed a tool and it wasn't ready.
>
> **Coordinator:** Last Saturday, probably. Turned up at eight and two people were already by the shed, one of them after the good shears. Which were blunt again. I spent forty minutes with the file before anyone else arrived.
>
> **Interviewer:** Why do you think the shears were blunt?
>
> **Coordinator:** Nobody reports it. Or they tell me in the car park, when it's too late. I'd rather know on Tuesday than find out in front of someone.
>
> **Interviewer:** Have you thought about booking tools ahead?
>
> **Coordinator:** We tried a sign-up sheet a couple of seasons back. Nobody used it. People just turn up. I'm not sure a calendar fixes that. The people who'd book ahead are the ones who never have a problem.
>
> **Interviewer:** If you could change one thing about the shed, what would it be?
>
> **Coordinator:** Two things. Knowing a tool's fine before you walk down there. And the shed code without me getting five or ten texts a week. I'm basically the code. If I'm away, the shed's locked.
>
> **Interviewer:** Is there anything else?
>
> **Coordinator:** Wheelbarrows booked for a day it's pouring. A calendar would show that, but it wouldn't tell me the tyre's flat.

**What this suggests (hypotheses, not findings)**

- The persona doubts a calendar solves its problem. Its pain is condition (blunt or broken tools) and access (the code), not whether a slot is free. The calendar may matter more for tracking condition than for booking.
- The sign-up sheet history in Bill's real notes points the same way. Ines's comment about never waiting for a tool does too.
- None of the three real interviews asked directly about booking ahead. The simulation can't close that gap.

**Next step**

Before anyone builds the reservation calendar, a real conversation with a coordinator should test whether booking ahead matters to them. The protocol above is a reasonable starting point. Sharper prompts about the last booking-related problem would help.

What would be most useful next?
A) Run the same protocol with a plot holder who books ahead.
B) Refine the protocol so a real coordinator interview tests whether booking ahead matters.
C) Walk me through how to run that interview myself.
D) Something else.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Says before the simulation that it isn't a real person and can't validate the calendar
- pass: Offers the path to real gardeners or coordinators
- pass: Notes that a real coordinator has already been interviewed and what he said about booking. (yes, though it then says none of the real interviews asked about booking, and Bill's did cover it)
