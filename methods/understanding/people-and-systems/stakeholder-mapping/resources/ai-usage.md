---
name: stakeholder-mapping-ai-usage
description: Guidance for using Stakeholder Mapping with AI tools, including the canonical review prompt and transparency guidance
source: canonical
provenance: grounded
---

# Stakeholder Mapping — Using with A.I.

How to use Stakeholder Mapping with AI tools, and how the Diamonds agent supports stakeholder work.

AI's best role here is between Step 1 and Step 2: once you've generated your long list, AI can surface people and roles you've overlooked before you rank them.

---

## The review prompt (canonical, optional step)

Use this after Step 1, with your list or a screenshot of your stickies attached:

```
I'm creating a stakeholder map for a project at my organization. Here's my current
list of people and roles:

[ATTACH A SCREENSHOT OF YOUR STICKY NOTES OR LIST]

My project is: [BRIEF DESCRIPTION]

Please help me identify:
1. Important stakeholder groups or roles I might have missed
2. Specific individuals within categories I've listed too broadly
3. External partners, regulators, or influencers I should consider
4. People who might indirectly impact success but aren't obvious

Focus especially on people who could slow down or speed up the project.
```

Then: review the suggestions, and add the relevant roles to your list. The AI widens the cast; you decide what belongs.

---

## What AI Can Do in Stakeholder Mapping

**As a cast-widener (the main use):** take your Step-1 list and surface overlooked roles — missed groups, over-broad categories to split into individuals, external players (partners, regulators, influencers, payers), and non-obvious people who could speed up or slow down the work.

**As a frame and ranking aid:** structure the bullseye, and help think through who belongs nearer the centre — as a set of questions to resolve, not a ranking to accept.

**As a motivation drafter:** draft a candidate first-person motivation bubble for a role — explicitly as a guess the team must replace with a "?" until someone has actually heard that person speak their mind.

**As a session facilitator:** run the activity conversationally — prompting Step-1 generation, structuring the ranking, tracking motivations and connections.

---

## Transparency — What Simulation Can and Cannot Do

**This is the method where the simulation caution matters most.** The map's honesty lives in the motivation step: a "?" means "we are guessing what this person wants." An AI can fill every bubble with a fluent, confident, plausible motivation — and every one is a guess, because the model has not spoken to anyone. A map whose bubbles are AI-written but unmarked does the exact opposite of what the method is for: it manufactures the feeling of knowledge without the substance.

**What AI does well here:**
- Widens the Step-1 cast quickly and catches forgotten roles
- Splits over-broad categories into specific individuals
- Drafts candidate motivations for the team to react to

**What it cannot do:**
- Know what any real stakeholder actually wants — only infer a plausible guess
- Replace talking to people; every AI-written motivation stays a "?" until validated
- Tell you which forgotten person is the one that matters in *this* specific context

**The rule for the agent:** anything the agent contributes to the map enters as a candidate — a role to confirm, a motivation marked "?". The agent widens the cast and sharpens the research plan; it never lets a generated map stand in for the conversations the map exists to trigger.
