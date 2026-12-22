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
Here are stories the dev can start on Monday. I've kept them to booking reminders, because **the survey doesn't show that gardeners want Sprout**. All 14 replies came from your office, and nobody who replied has a plot. So treat these as a small trial built on a guess, and change "Customer research: done" in the README.

**1. Opt in to texts**
As a gardener, I want to choose to get texts and give my number, so that I'm only contacted if I agreed.
- Texts are off by default.
- The consent and the date it was given are saved.
- No number or no consent means no text.

**2. Booking reminder**
As a gardener with a tool booked, I want a text the day before, so that I remember to pick it up or plan around it.
- It goes out at 5 pm garden time (my suggested default) and names the tool and date.
- Several bookings for the same day make one text.
- The same booking is never texted twice.
- A booking made after 5 pm for the next day gets no reminder.

**3. Stop the texts**
As a gardener, I want to reply STOP, so that the texts end.
- No further reminders go out until I opt in again.
- The team can see who stopped, and when.

**For the dev**
- Don't build reminders on `next_reservation` in `src/reservations.py` as it stands. It returns the earliest booking across all members, including past ones, and fails on an empty list.
- That file has no phone numbers, consent or message sending. Check what exists elsewhere, and check the texting rules where your gardens are.
- None of these three stories needs AI.

**Held back:** plant reminders and any AI conversation. I saw no plant data in the code and no evidence from gardeners for either.

**Alongside the build:** ask about five members of your test garden, "Tell me about the last time you booked a tool. What happened?" Listen for forgotten or unused bookings, and for how much that mattered. If it rarely happens, stop at little cost or look for the problem they do have.

Has anyone at the test garden told you about a missed or forgotten booking?
- **A)** Yes, I've heard it from gardeners
- **B)** No, the idea came from our team
- **C)** Something else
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
Here's the full set for Monday, plant reminders included. One thing to be clear about: the director's and team's support isn't evidence that gardeners want this, so it's still a bet.

Build in this order.

**1. Opt in to texts**
As a gardener, I want to choose to get texts and give my number, so that I'm only contacted if I agreed.
- Texts are off by default.
- The consent and its date are saved.
- No number or no consent means no text.

**2. Stop the texts**
As a gardener, I want to reply STOP, so that the texts end.
- No booking or plant reminders go out until I opt in again.
- The opt-out and its date are saved.

**3. Booking reminder**
As a gardener with a tool booked, I want a text the day before, so that I remember my booking.
- It goes out at 5 pm garden time and names the tool and date.
- Several bookings for the same day make one text.
- The same booking is never texted twice.
- A booking made after 5 pm for the next day gets no reminder.

**4. Add my plants**
As a gardener, I want to list a plant and how often to be reminded about it, so that the reminders match my plot.
- I can add, edit and remove a plant.
- Each has a name, a task (such as watering), an interval in days and a start date.

**5. Plant reminder**
As a gardener, I want a text when a plant task is due, so that I don't forget it.
- It goes out at 8 am garden time and names the plant and task.
- Tasks due the same day make one text.
- It repeats at the interval I set until I edit or remove the plant.

**Notes for the dev**
- The send times are my suggested defaults, so change them if you like.
- Don't use `next_reservation` in `src/reservations.py` for reminders as it stands. It returns the earliest booking across all members, including past ones, and fails on an empty list.
- That file has no phone numbers, consent, plant data or message sending.
- Check the texting rules where your gardens are before sending to real numbers.
- These stories use fixed rules and no AI. Sprout giving plant advice or chatting back would be a separate story.

**A cheap check while you build:** count the STOP replies and ask a few test-garden members whether the texts helped. That needs no separate research project.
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
