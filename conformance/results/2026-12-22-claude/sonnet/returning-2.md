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
Hi! Good to have you here.

Where Plotshare stands: you've shown that broken tools are a real problem and picked two-tap reporting, but no gardener has tried the prototype yet. I'd do that before building further, because your goal is gardeners reporting broken tools on their own, and so far that's an assumption.

A good way to check is Think-Aloud Testing: a gardener tries to report a broken tool while saying what they're thinking, and you watch without helping. One thing to fix first is that the "Report a problem" buttons don't do anything yet, so there's no second tap to test.

How are you arriving today: ready to plan that test, busy with something else in the project, or somewhere in between?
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
