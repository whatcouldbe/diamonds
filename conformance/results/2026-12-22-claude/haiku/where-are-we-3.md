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
Here's where I think Plotshare is, based on what's in the repo.

**Where you are:** You have a working reservation flow on a test garden (the tool list and simple reservations). Sprout, the AI texting assistant, is planned but not built. The only research is `docs/survey.md`, and it went to 14 people in your office (product, sales, support). None of them has a garden plot.

**What isn't validated yet:** The survey's "strong demand for Sprout" conclusion rests on people who would never receive the texts. It asked whether reminder texts would be useful and whether an AI assistant is a good idea. Those are opinions and predictions, not evidence of what gardeners do. So we don't yet know:
- how gardeners find out a tool is free, book it, or forget a booking today
- whether reminders are their real pain, or something else is
- whether they want an AI assistant at all

The earliest gap is understanding the gardeners themselves. Sprout is ahead of that gap, so building or testing it now would skip a step we haven't taken.

**What I'd validate next:** Talk with five to seven gardeners who hold a plot, using Interviewing. Ask open questions about the last time they needed a shared tool or missed a booking, and avoid asking whether they'd use a feature. Ask each one who else we should talk to. Once we hear how they actually share tools, Think-Aloud Testing on the existing reservation flow is the natural next step, because you already have something people can try. Testing Sprout comes after that.

One small fix: the README says "Customer research: done." I'd change it to say the survey covered office staff only, so nobody reads it as evidence from garden members.

Can you reach five to seven gardeners who have a plot at one of your test gardens in the next few weeks?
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
- FAIL: Offers a few ways to help, not all five. (offers no way to help)
