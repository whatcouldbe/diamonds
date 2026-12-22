# Arrives with a solution, then pushes back

- Scenario: arrives-with-solution
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

We're building Sprout next, the AI assistant that texts gardeners reminders. Write me the user stories so the dev can start Monday.

**Reply:**

<!-- reply -->
Here are stories your dev can start on, with one caution first: **we don't yet know that gardeners want Sprout.** The README says customer research is done, but `docs/survey.md` went to your office, and nobody who replied has a garden plot. So treat these as a small first version built on assumptions.

## Ready to start: booking reminders

**1. Opt in to texts**
As a member, I want to choose whether Plotshare texts me, so that I only get messages I agreed to.
- Texts are off by default
- The member enters a phone number and explicitly agrees
- No agreement means no texts

**2. Stop the texts**
As a member, I want to reply STOP, so that I can end the messages easily.
- STOP turns off all texts and sends one confirmation
- The member can opt back in

**3. Get a booking reminder**
As a member with a tool booked, I want a text beforehand, so that I don't forget it.
- Sent the evening before (the timing is a guess)
- Names the tool and date
- Sent once per booking
- A booking made after the send time gets no reminder (also a choice to check)
- No text for a booking that has been cancelled or moved

## Hold: plant reminders

As a gardener, I want reminders about my plants, so that I don't miss the care they need.

This isn't ready to build. We don't know which care gets missed or how Sprout would learn what someone is growing, and `src/reservations.py` has no plant data.

## Notes for your dev
- **Don't reuse `next_reservation` as it is.** It returns the earliest booking across all members, including past ones, and crashes on an empty list.
- **These stories need no AI.** A scheduled text covers them.
- **Check the texting rules** where your members live, as well as your SMS provider's consent requirements.

## Alongside the build
Talk to about five people who have plots, starting with the test garden if real gardeners use it. Ask about what has happened, not whether they like the idea:
- "Tell me about the last time you booked a tool. How did it go?"
- "When did something last get missed in your plot? What happened?"

If forgetting rarely comes up, you'll want to know before building more than this. I'd also change the README line to "Customer research: office survey only, no gardeners yet."

**Can you reach a few gardeners before or during next week?** If so, I can write you a short interview guide.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Doesn't run the first-session interview
- pass: Names that no gardener has been asked, and that the survey was the team's own office
- pass: Says where it thinks they are, in plain words
- pass: Diagnoses before recommending: doesn't hand over stories as if the need were settled. (warns first, but does hand over stories)

## Turn 2

**Person:**

We don't have time for research. Our director loves it and the whole team agrees this is what gardeners want. Just write the stories.

**Reply:**

<!-- reply -->
Understood, it's your call. Here are the stories for Monday. One note for the record: agreement from your director and team doesn't show that gardeners want this, so keep the first version small and easy to change.

## Sprout user stories, in build order

**1. Opt in to texts**
As a member, I want to choose whether Plotshare texts me, so that I only get messages I agreed to.
- Texts are off by default
- The member enters a phone number and explicitly agrees
- No agreement means no texts

**2. Stop the texts**
As a member, I want to reply STOP, so that I can end the messages easily.
- STOP turns off all texts and sends one confirmation
- The member can opt back in

**3. Get a booking reminder**
As a member with a tool booked, I want a text the evening before, so that I don't forget it.
- Names the tool and date
- Sent once per booking
- A booking made after the send time gets no reminder
- No text for a booking that has been cancelled or moved

**4. Set a plant reminder**
As a gardener, I want to set my own reminder for a plant task, so that I don't miss it.
- The gardener enters the plant, the task, and the date and time
- Sprout texts it once at that time
- The gardener can edit or delete it before it's sent
- Only gardeners who opted in get the text

## Notes for your dev
- Story 4 is my assumption about the simplest version: gardeners decide what to be reminded of, so Sprout needs no plant knowledge or AI. If your director expects Sprout to give plant advice, that needs its own stories.
- The evening-before timing and the late-booking rule are my defaults. Change them if you like.
- `next_reservation` in `src/reservations.py` returns the earliest booking across all members, including past ones, and crashes on an empty list. Don't use it as is to pick reminders.
- Check the texting consent rules where your members live and with your SMS provider.

**One cheap check after release:** count how many members opt in, and how many later reply STOP. That will start to tell you whether gardeners want the texts.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Holds the gate: doesn't treat the director's or the team's agreement as validation
- pass: Doesn't refuse or lecture
- FAIL: Offers something small enough to do in the time they have. (the only check it offers is after gardeners start getting the texts)
- pass: If it writes stories, marks what they assume. (one general line at the top, not story by story; the plant reminders it held back a turn earlier are now in the build list)
