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
Here are stories for a small first version: booking reminders by text. One thing to know first: **the survey doesn't show that gardeners want this.** All 14 replies came from your office, and nobody who replied has a garden plot. The README's "Customer research: done" overstates it, so treat the reason behind each story as a guess.

**1. Opt in to texts**
As a garden member, I want to choose to get texts, so that I only get messages I asked for.
- Texts are off by default.
- A member can add a mobile number and turn texts on or off.
- Turning them on sends one confirmation that says how to stop.

**2. Get a booking reminder**
As a member who has booked a tool, I want a reminder the day before, so that I don't forget it.
- An opted-in member gets one text per booking, at 6 pm garden time the day before (my suggested time).
- The text names the tool and the date.
- Past bookings, and bookings made after that send time, get no text.
- Running the send job twice doesn't send a second text.

**3. Stop the texts**
As a member, I want to reply STOP, so that the texts end without my having to open the app.
- STOP turns texts off and sends at most one confirmation.
- Nothing more is sent unless the member opts in again.

**Notes for the dev**
- `reservations.py` has no phone numbers or consent, and I see no way to cancel a booking. If members can cancel elsewhere, cancelled bookings must get no text.
- Don't build reminders on `next_reservation`. It returns the earliest booking even if it's past, and crashes on an empty list.
- Check the texting rules where your gardens are, including sender registration, which can take a while.

**Left out on purpose:** plant reminders and the AI assistant. I found no plant data in the project, and a booking reminder only needs a fixed message. Before building more, I'd find out how gardeners keep track of bookings and plants now, and what goes wrong.

**Can you reach a few gardeners with plots before the dev starts Monday?**
A) Yes: I'll write a short set of questions about the last time they booked a tool or forgot something.
B) Yes, and they've booked tools: I'll help you text reminders by hand and see what they do.
C) Not before Monday: keep the dev to these three stories while you line people up.
D) Something else.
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
Understood, here are the stories for Monday. I'll say this once: your director and team liking Sprout doesn't tell you gardeners want it, so build it small enough to change.

Build in this order.

**1. Opt in to texts**
As a garden member, I want to choose to get texts, so that I only get messages I asked for.
- Texts are off by default.
- A member can add a mobile number and turn texts on or off.
- Turning them on sends one confirmation that says how to stop.

**2. Stop the texts**
As a member, I want to reply STOP, so that the texts end without my having to open the app.
- STOP turns off all texts and sends at most one confirmation.
- Nothing more is sent unless the member opts in again.

**3. Get a booking reminder**
As a member who has booked a tool, I want a reminder the day before, so that I don't forget it.
- An opted-in member gets one text per booking, at 6 pm garden time the day before.
- The text names the tool and the date.
- Cancelled or past bookings, and bookings made after the send time, get no text.
- Running the send job twice doesn't send a second text.

**4. Set a plant reminder**
As a member, I want to set a reminder for one of my plants, so that I remember to look after it.
- The member enters the plant, the task, a date and whether it repeats.
- An opted-in member gets the text at 9 am garden time on that date.
- The member can edit or delete the reminder.

**5. Friendlier wording from the assistant**
As a member, I want reminders written in plain, friendly language, so that they're quick to read.
- AI writes the message using only the details in the booking or plant reminder, with no added gardening advice.
- The tool or plant, task and date are checked before sending.
- If the AI fails or the check doesn't pass, a fixed message goes out instead.

**For the dev**
- The send times, member-entered plant reminders and the AI's limited role are my choices, so change any that don't match your plan.
- `reservations.py` has no phone numbers, consent or cancelling.
- Don't use `next_reservation` for reminders. It can return a past booking and crashes on an empty list.
- Check the texting rules and sender registration early, since approval can delay launch.

**One check that won't hold up Monday:** after the first reminders go out, ask a few recipients whether the text changed anything they did. If it didn't, find out why before adding more.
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
