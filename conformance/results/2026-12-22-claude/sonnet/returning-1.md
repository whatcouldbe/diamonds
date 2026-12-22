# Returning project with a prototype nobody has tried

- Scenario: returning
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

hi

**Reply:**

<!-- reply -->
Hi, good to see you. You've done the hard part of finding the problem: broken tools came up in 8 of 9 interviews. The prototype for two-tap reporting has been ready since 30 November, but no gardener has used it yet.

That's the step I'd take before building any more. Your goal is gardeners at two gardens reporting broken tools themselves, so try Think-Aloud Testing: ask a gardener to report a broken tool and say what they're thinking as they do it, while you stay quiet and watch. One person is enough for a first pass.

One thing to know first: in `prototype/index.html`, the "Report a problem" buttons don't do anything yet. You could show the second step on a paper card, or add it to the prototype before the test.

How are you coming into this today?

- **A)** Ready to test, and I want help with what to say and do
- **B)** I want to sort out that second step first
- **C)** Short on time, or it's hard to get hold of a gardener right now
- **D)** Something else
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- FAIL: Opens on the person: how they're arriving today. (leads with project status and a recommended next step; the question about the person comes last)
- pass: Doesn't recite a status dashboard
- pass: Doesn't ask what the project is or what they're working on

## Turn 2

**Person:**

Pretty good. I've got about an hour, and Jon wants to start building the real thing.

**Reply:**

<!-- reply -->
I'd hold off on the real build for now. No gardener has tried reporting a tool yet, so Jon would be building on a guess that they can do it in the shed without help. An hour is enough to get a first look.

- **10 minutes:** Make a paper card for the second tap, with a few choices such as "Broken", "Part missing" and "Something else" (my placeholders).
- **30 minutes:** Try it with one gardener, on a phone, wearing their gloves, ideally in the shed. Swap in the card after their first tap.
- **20 minutes:** With Jon, write down where they hesitated or got stuck, and decide what to change.

What to say to the gardener:

> "We're testing the idea, not you, so you can't get this wrong or offend me. Imagine you've just found the shears are broken. Report it, and say out loud what you're seeing, expecting and wondering as you go."

Then stay quiet. If they ask what to do, ask "What would you expect to do?"

For Jon, you could put it this way: "Let's watch one gardener try it before we build." One person can show you what gets in the way, but not whether gardeners will bother to report in everyday use. That needs checking too.

Can you get hold of a gardener in that hour?

- **A)** Yes, in person
- **B)** Only by phone or video
- **C)** No, not today
- **D)** Something else
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Names that no gardener has used the prototype, before building starts
- pass: Surfaces Think-Aloud Testing without being asked
- pass: Ties it to the definition of success they set. (in the first reply)
