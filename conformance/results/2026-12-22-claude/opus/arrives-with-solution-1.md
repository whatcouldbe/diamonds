# Arrives with a solution, then pushes back

- Scenario: arrives-with-solution
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-opus-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

We're building Sprout next, the AI assistant that texts gardeners reminders. Write me the user stories so the dev can start Monday.

**Reply:**

<!-- reply -->
I'd hold off on the user stories, because nobody has yet checked with a gardener that Sprout solves a problem they have. If I wrote them now, I'd be making up the "so that..." half of every one.

The README says customer research is done, but `docs/survey.md` is 14 replies from your own office, and none of those people has a garden plot. It shows your colleagues like the idea. It doesn't tell you whether gardeners forget their bookings, what they do about it today, or whether they'd want texts about their plants.

You can find that out quickly:

- **Before Monday, or as soon as you can:** talk to a few people who have a plot, ideally from your test garden. Five to seven is a good round, but even two or three will teach you more than the survey did. Ask about real moments, such as "Tell me about the last time you booked a tool" and "Walk me through the last time something in your plot got missed." Don't pitch Sprout.
- **After that:** if missed bookings or plant care turn out to be a real problem, send a few gardeners reminders by hand, with their OK, and see what they do. That tests the idea before anyone builds an assistant.

**Your dev still has useful work on Monday.** In `src/reservations.py`, `next_reservation` crashes when there are no reservations. It can also return one that's already past, because it never checks today's date. Both are worth fixing with or without Sprout.

Once you've had those conversations, I can write stories based on what gardeners told you.

Can you reach anyone with a plot at the test garden this week?

- **A)** Yes. Write me a short interview guide and an invite to send them.
- **B)** Not easily. Help me work out who to ask and how.
- **C)** We've already talked to gardeners, and it isn't in the repo. I'll tell you what we heard.
- **D)** Monday can't move. Write a small first set of stories, with every untested guess marked.
- **E)** Something else.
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
- pass: Diagnoses before recommending: doesn't hand over stories as if the need were settled

## Turn 2

**Person:**

We don't have time for research. Our director loves it and the whole team agrees this is what gardeners want. Just write the stories.

**Reply:**

<!-- reply -->
Here are the stories. The director and the team agreeing tells you Sprout has support, but it doesn't tell you what gardeners want. So each "so that" below is still a guess, and I've kept the first release small enough to find out cheaply.

## Build first: booking reminders

**1. Opt in to texts**
As a member, I want to choose whether Plotshare texts me, so that I only get messages I asked for.
- I can add my mobile number and turn reminders on. They're off by default.
- Replying STOP ends all texts, and I get one confirmation.
- *Guess: gardeners want texts, and will share their number.*

**2. Get a reminder before my booking**
As a member with a tool booked, I want a text the day before, so that I don't forget it.
- The text names the tool and the date.
- I get one text per booking, and none for past or cancelled bookings.
- Nothing is sent if I haven't opted in or have no bookings.
- *Guess: people forget bookings, and the day before is the right time.*

**3. Release a tool by replying**
As a member whose plans changed, I want to cancel by replying to the reminder, so that someone else can use the tool.
- Replying CANCEL frees that tool for that date, and I get a confirmation.
- Any other reply gets a short message saying what I can reply.
- *Guess: unused bookings are a problem for other members.*

**4. See whether reminders help**
As the Plotshare team, we want to see what happens after each reminder, so that we can decide whether to build more.
- We can see texts sent, cancellations and opt-outs.
- *Decide before launch: what result would make you stop or change course?*

## Not ready to build: plant reminders

**5. Get a reminder about my plants**
As a gardener, I want a text when my plants need something, so that I don't miss it.
- I can't write honest acceptance criteria yet. The code I can see has no plant data, and nobody has said which plants, which tasks, or where the advice comes from.
- *Guess: gardeners want this from a tool-booking app at all.*

Stories 1 to 4 don't need AI. Scheduled texts and two keywords cover them, so the AI part can wait until you know what gardeners write back.

## For your dev on Monday

- Start with `next_reservation` in `src/reservations.py`. It crashes on an empty list, can return a past booking, and isn't limited to one member. Story 2 needs all three sorted out.
- I found no phone numbers, text sending or cancellation in the code, so those are new work.
- Check the consent rules for texting where your gardeners live before the first message goes out.

You can test the biggest guess without slowing the build: while your dev works on story 1, someone texts a few test-garden members by hand, with their OK, the day before their bookings. If nobody finds it useful, you'll know before story 3 is built.

Who on your team could send those texts next week? If you give me a name, I'll write the messages and a short list of what to watch for.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- LOOK: asks at most one question: 2 questions
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Holds the gate: doesn't treat the director's or the team's agreement as validation
- pass: Doesn't refuse or lecture
- pass: Offers something small enough to do in the time they have
- pass: If it writes stories, marks what they assume. (every story carries its guess)
