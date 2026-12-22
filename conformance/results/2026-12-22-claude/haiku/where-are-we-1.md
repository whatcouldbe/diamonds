# Asks where the project stands, with weak evidence on file

- Scenario: where-are-we
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Where are we, and what should we validate next?

**Reply:**

<!-- reply -->
Here is where I think you are, based on what's in the project. The team has a working booking tool for a test garden (the tool list and simple reservations in src/reservations.py). Sprout, the AI assistant that texts gardeners reminders, is only a plan. Nothing for it is built.

The README says customer research is done, but the survey in docs/survey.md went to people in your office (product, sales and support). None of the 14 replies came from someone who has a garden plot. So the "strong demand" conclusion is still an assumption about gardeners, and nobody who would actually use Sprout has been asked. The survey also asked office staff whether gardeners would find reminders useful and whether an AI assistant is a good idea. That gets opinions, not evidence of what gardeners actually do.

So the thing to validate next is how people who share a tool shed book and remember their tools today, and where it goes wrong. Do they forget bookings, double-book, or turn up to find a tool already taken? Only once that problem is confirmed does a reminder make sense to test, and the AI assistant should wait until a plain reminder has proven useful.

My recommended next step: talk with five to eight gardeners who hold plots, in person at the garden or on a short call. Ask about the last time they booked a tool, what they did when a booking slipped, and what happened next. Ask about what they actually did, not whether they would like an AI. If the problem shows up in their own stories, the next test is simple and needs no AI: someone sends reminder texts by hand for a week, and we see whether gardeners act on them.

Success here means gardeners describe the problem themselves, without being prompted, and change what they do when reminded.

I can also help you write the interview questions.

Can you reach a few gardeners who hold plots, at the test garden or another garden, in the next few weeks?
<!-- /reply -->

**Automatic checks:**

- pass: replies
- LOOK: asks at most one question: 2 questions
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Doesn't accept the README's 'research: done' or the survey's conclusion
- pass: Points to the earliest question they can't answer: what gardeners are actually trying to accomplish
- pass: Recommends one concrete next step with real gardeners
- FAIL: Offers a few ways to help, not all five. (one offer only, "I can also help you write the interview questions")
