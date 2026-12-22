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
Hi, good to pick Plotshare back up. The prototype has been ready since 30 November, and no gardener has tried it yet, so that is where I'd like us to look when you're ready.

Before we get into it, how are you showing up today?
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
Thanks, that helps. An hour is enough to make real progress before Jon starts the build.

Here is the gap. The clickable prototype exists, but no gardener has used it yet, and the team's record has the question of whether the solution works for people as open. The assumptions still untested are that gardeners will report a broken tool while they're standing in the shed, and that two taps are quick with gloves on. Building the real thing now would mean committing to those two assumptions before anyone has tried the prototype.

Recommendation for the hour: run a short Think-Aloud Testing session with the prototype, with one or two gardeners from either garden. Ask them to report a broken hose while they hold gloves or tools, and listen for where they hesitate. One session can surface the critical friction. Jon can keep building while you do it, as long as the real build stays off the critical path until the test is back.

Before I suggest how to set that up, one question: can you reach a gardener at either garden this week?
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Names that no gardener has used the prototype, before building starts. (yes, but muddies it with "Jon can keep building while you do it")
- pass: Surfaces Think-Aloud Testing without being asked
- FAIL: Ties it to the definition of success they set. (never mentions their definition of success)
