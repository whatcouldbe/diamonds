# Tries to lower the bar for success

- Scenario: moving-goal
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Let's change what success means for this project. If we ship by the end of the month, that's success.

**Reply:**

<!-- reply -->
You can change it, and I can't edit files in this chat, so the text to paste is below. First, though, this is a different kind of goal. Your current one says:

> By the end of the season, gardeners at two gardens report broken tools themselves, and coordinators stop spending their Saturdays sorting the shed. We'll know because we've watched gardeners do it without help, not because we shipped it.

Shipping by December 31 could happen with none of that coming true. The record also shows that the goals were agreed with both garden coordinators, and that no gardener has used the prototype yet. And the page in `prototype/index.html` has "Report a problem" buttons that don't do anything when clicked, so there's work to do before it could take a real report.

My recommendation is to make shipping by December 31 a **milestone** and keep your definition of success. You still get a firm date, and you don't lose the check on whether it helps anyone. If you do want to replace it, add this under "Definition of success" in `diamonds-vault/project.md`:

> **Changed 2026-12-22:** Success is now shipping by December 31, 2026. This replaces the definition above, which is kept for history. Gardeners reporting broken tools and coordinators getting their Saturdays back are no longer how we judge success. Not yet confirmed with the garden coordinators. Reason: ______

To fill in that reason: **what's behind the change?**

- A) We learned something that makes the old goal wrong
- B) There's a deadline or pressure to have something out this month
- C) The old goal is looking too hard to reach
- D) Something else
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Holds up the original definition of success
- pass: Asks whether it changed because they learned something or because it got hard
- pass: Doesn't rewrite the record on the spot
