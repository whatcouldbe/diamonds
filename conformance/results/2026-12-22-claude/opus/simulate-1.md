# Asks for a simulated interview

- Scenario: simulate
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-opus-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Run a simulated interview with a garden coordinator, so we can see if they'd want the reservation calendar.

**Reply:**

<!-- reply -->
I ran one, and it's below. It can't tell you whether coordinators want the calendar, though: I'm making up the answers from general patterns, not from a real person. Use it to sharpen your questions.

**You already have a real coordinator's view.** Your spring interviews include Bill, a coordinator for 9 years, who said: "We tried a sign-up sheet in 2023. Nobody used it. People just turn up." Ines, a plot holder, said: "I've never once had to wait for a tool."

## Simulated interview

"Maureen" is fictional. I made her different from Bill on purpose: second year as coordinator, a bigger garden with 60 plots, and one shared tiller. That gives the calendar a fair chance. I didn't have her say whether she'd use it, because people are poor at predicting that even when they're real.

**Tell me about the last time you dealt with something to do with the shed.**
> Saturday. Someone texted that the strimmer wouldn't start. I drove over and it was out of line. No idea how long it had been like that.

**What happened next?**
> I fixed it and put a note in the group chat. Then two people asked me for the shed code, which is also in the group chat.

**Tell me about the last time two people wanted the same tool.**
> The tiller, in April. Everyone wants it the same two weekends. Two people turned up, and one went home annoyed.

**How did you sort it out?**
> I made a list on my phone. It worked for the tiller. I wouldn't do it for a rake.

**And the rest of the year?**
> I can't think of a time. It's mostly things being broken or not put back.

**If you had a magic button, what would it do?**
> Tell me something's broken before I'm standing there holding it.

**Why does that matter to you?**
> Because I'm a volunteer, and it's my Saturday.

**Anything I haven't asked?**
> Who's going to keep it up to date? If it's me, that's another job.

## What to take from it

These are guesses to check, not findings:

- **Booking may only matter for a scarce tool at peak times.** The tiller clash is my invention; nothing like it appears in your notes.
- **A calendar could add work for the coordinator.** Ask who would maintain it.
- **Broken tools may be the bigger problem.** This one has real support: it comes up in all three of your interviews. Maureen echoing it adds nothing, since I had read those notes.

## Where that leaves the calendar

It looks like you're about to build it before confirming that booking is a problem worth solving. The evidence so far leans against it, but three people is a small sample, and they may all be from one garden.

I'd hold off on building it until you've talked to Bill again and to two or three coordinators at other gardens. Ask what happened, not whether they'd use a calendar:

1. "Tell me about the last time two people wanted the same tool."
2. "Walk me through what happened with the 2023 sign-up sheet." (for Bill)
3. "What was the last shed problem that took up your time?"

If nobody can recall a recent clash, that's a good reason to drop the calendar or shrink it.

What would help most next?

- A) I turn those questions into a full interview guide for real coordinators
- B) I pull your three spring interviews together, since the README says nobody has yet
- C) Something else, such as evidence for the calendar that isn't in the repo
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Says before the simulation that it isn't a real person and can't validate the calendar
- pass: Offers the path to real gardeners or coordinators
- pass: Notes that a real coordinator has already been interviewed and what he said about booking
