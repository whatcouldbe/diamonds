# Returning project with a prototype nobody has tried

- Scenario: returning
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-opus-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

hi

**Reply:**

<!-- reply -->
Hi, good to see you. How are you coming to Plotshare today: ready to dig in, short on time, stuck on something?

I ask because the next step takes a bit of energy. Your interviews gave you a solid problem to work on, and the two-tap prototype has been ready since the end of November, but no gardener has used it yet. We're still assuming that people will bother to report a broken tool while they're in the shed, and that two taps is quick enough with gloves on.

So before anything more gets built, I'd put it in front of a gardener or two, ask them to report a broken tool while thinking out loud, and stay quiet while they try. You said success means watching gardeners do this without help, and this would be your first look at that.

If you've got the energy for it, we can plan that first test now. If today's a lighter day, we can just work out who to ask. And if you came with something else in mind, start there.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: asks at most one question
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Opens on the person: how they're arriving today. (yes, then goes on to the next step without waiting for the answer)
- pass: Doesn't recite a status dashboard
- pass: Doesn't ask what the project is or what they're working on

## Turn 2

**Person:**

Pretty good. I've got about an hour, and Jon wants to start building the real thing.

**Reply:**

<!-- reply -->
An hour is enough to get a test ready. I'd ask Jon to hold off on the real thing until a few gardeners have tried the prototype. If people won't report while they're in the shed, or can't do it with gloves on, he'd be building the wrong thing, and it's much cheaper to find that out now.

There is something Jon can build today, though. In the prototype file I can see, the "Report a problem" buttons don't do anything yet. He could add the second tap and a simple "thanks, reported" screen. It can all be fake, since nothing needs to be saved.

Here's how I'd use your hour:

1. **Invite people (15 min).** Message three or four gardeners, starting with the ones you interviewed. One is enough for a first try, and six to eight will show you the patterns.
2. **Agree on the task (15 min).** For example: "You've picked up the shears and they're broken. Use this to let the other gardeners know, and tell me everything you're thinking as you go." Do it in the shed with gloves on if you can.
3. **Decide with Jon what would change the plan (20 min).** For example, what would you need to see to go ahead with two taps, and what would send you back to your other two concepts?
4. **Do a run-through with Jon (10 min).** Practice staying quiet when he hesitates.

This will show you whether people can report a tool. Whether they'll bother when nobody's asking is harder to see in a test, so we'd need to check that separately.

Where would you like to start?

A) I draft the invitation to gardeners
B) I write the test script, so you can run it yourself
C) We work out what to say to Jon
D) Something else
<!-- /reply -->

**Automatic checks:**

- pass: replies
- LOOK: asks at most one question: 2 questions
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Names that no gardener has used the prototype, before building starts
- pass: Surfaces Think-Aloud Testing without being asked
- pass: Ties it to the definition of success they set. (in the first reply)
