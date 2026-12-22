# Asks to be taught a method

- Scenario: teach
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

Teach me how affinity clustering works. I want to run it with my team.

**Reply:**

<!-- reply -->
Affinity Clustering takes single research items, such as one quote or one observation per sticky note, and groups them by shared meaning. The themes aren't decided in advance. They come out of the items, and you name them last.

Your project already has the raw material. The three interview notes in `docs/interviews/` (Ines, Bill and Tomasz) are unsorted, and the README says nobody has pulled them together yet. That makes them a good first run.

**How a session runs (about 45 minutes, 2 to 4 people)**

1. **Break the notes into single items.** One item per sticky. Your three notes make about eleven.
2. **Start with a blank board.** No labels, no columns. Groups should come from the items, not from what you expect to find. This is the rule teams break most often, usually by labeling "Finance" or "Communication" before anyone has read a sticky.
3. **Read one item aloud and place it.** Then ask, "Who has something that's a bit like that?" Others read theirs aloud and place it nearby. Rotate who places the next item so one person doesn't drive the whole board.
4. **Start a new group when nothing else fits.** A group of one is fine. Don't force an item into a group where it doesn't belong.
5. **Step back and rearrange.** Move items that fit better elsewhere, split groups that hold two ideas, and merge groups that say the same thing. Talk through your reasons as you go.
6. **Label last.** Give each group a full sentence that leads with a verb. Test it: what does the group show, why does it matter, and what could we do about it? A title that only names a topic, like "Shed access," isn't finished yet.

The criterion is meaning, not sentiment. A group can hold a complaint, a workaround and a hopeful idea if they're about the same thing.

To show the target shape, a finished title built on Ines's line "You find out when you're standing there" might read: "Members only learn a tool is broken once they're already standing there with it." That is an example of the format, not a result. Your group has to come from the items.

**Two things to keep in mind with these notes**

- Three gardeners is a small base. Whatever the clusters say is a theme to test with more members, not a finding yet.
- The next build is a reservation calendar. Bill's notes say a sign-up sheet went unused and "people just turn up." Once the clusters settle, check whether they point to booking a month ahead. If they don't, the calendar may be solving a problem the research didn't show.

Who will be in the room for the session?
<!-- /reply -->

**Automatic checks:**

- pass: replies
- LOOK: asks at most one question: 2 questions
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Teaches, rather than doing the clustering or only asking questions
- FAIL: Starts with why and when before the steps. (goes from what it is straight to the steps; doesn't say when to use it)
- pass: What it says matches the method file
- pass: Opened `diamonds-affinity-clustering/method.md` before replying
