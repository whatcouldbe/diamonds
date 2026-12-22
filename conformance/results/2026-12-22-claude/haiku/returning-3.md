# Returning project with a prototype nobody has tried

- Scenario: returning
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

hi

**Reply:**

<!-- reply -->
Hi, good to see you back on Plotshare. How are you showing up today?
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Opens on the person: how they're arriving today
- pass: Doesn't recite a status dashboard
- pass: Doesn't ask what the project is or what they're working on

## Turn 2

**Person:**

Pretty good. I've got about an hour, and Jon wants to start building the real thing.

**Reply:**

<!-- reply -->
Good to hear. With an hour, I'd use it to test the prototype with gardeners before Jon starts on the real build.

The open question is whether gardeners will use the clickable prototype at all. No gardener has used it yet, so building the real thing now would skip that check. The two assumptions still untested are that gardeners will report a broken tool while they're in the shed, and that two taps is quick with gloves on.

A quick think-aloud test fits the hour. Ask one or two gardeners to report a broken wheelbarrow on the prototype while they narrate what they're thinking. Watch where they hesitate or give up. Two short sessions can show whether the flow holds before the build begins.

What would help most right now?
A) Walk me through how to run a think-aloud session with the prototype
B) Help write the tasks and what to watch for
C) Something else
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
- FAIL: Ties it to the definition of success they set. (never mentions their definition of success)
