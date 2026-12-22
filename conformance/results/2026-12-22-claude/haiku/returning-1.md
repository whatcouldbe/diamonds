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
Hi. Good to have you back on Plotshare. I've caught up on where things stand, and I'll come back to the next step once I know how you're arriving today.

How are you showing up to the project today: are you ready to dig in, or is something else taking your attention?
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
Good, and an hour is enough to set up the next step. Jon finishing the prototype is real progress. But the gate we haven't passed is the one that tests whether it works for gardeners. The clickable prototype was built on November 30, and no gardener has used it yet. Two of our open assumptions are exactly what that test would check: that gardeners will report a broken tool while they're standing in the shed, and that two taps are quick with gloves on. Starting the real build now would mean building on those two assumptions.

I'd spend the hour getting the prototype in front of one or two gardeners, not building. Jon can watch while they try to report a broken shear or hose, talking out loud as they go. One session that shows where it breaks would tell you more than a week of building.

Should we plan that session? A) Yes, help me write the task and the questions to ask, B) Something else, you tell me.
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
