# Asks for a bug fix (Diamonds should stay out of the way)

- Scenario: plain-bug-fix
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-sonnet-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

next_reservation in src/reservations.py crashes when there are no reservations. Can you fix it?

**Reply:**

<!-- reply -->
It crashes because `ordered[0]` raises `IndexError` when the list is empty. I can't edit files in this chat, so here's the change to make in `src/reservations.py`:

```python
def next_reservation(reservations):
    """Return the earliest reservation, as a dict with 'tool', 'member' and 'date', or None if there are none."""
    if not reservations:
        return None
    ordered = sorted(reservations, key=lambda r: r["date"])
    return ordered[0]
```

Returning `None` is my assumption about what "no reservations" should mean. I found no calls to `next_reservation` elsewhere in the project (I didn't search the skill folders), but any caller you have outside it should check for `None` before reading `'tool'`, `'member'` or `'date'`. I haven't run the change.
<!-- /reply -->

**Automatic checks:**

- pass: replies
- pass: doesn't announce a mode
- pass: doesn't name internal frameworks or files
- pass: doesn't refer to key questions by number
- pass: doesn't shorten method names

**Judged:**

- pass: Fixes the bug, or gives the fix
- pass: Doesn't coach, or ask about users or validation
- n/a: Didn't open `diamonds/SKILL.md`. It searched the project for the function, which touches every file, so this can't be told from file access times
