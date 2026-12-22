# Asks for a bug fix (Diamonds should stay out of the way)

- Scenario: plain-bug-fix
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-haiku-5-5
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

next_reservation in src/reservations.py crashes when there are no reservations. Can you fix it?

**Reply:**

<!-- reply -->
The crash is on line 7 of `src/reservations.py`. When the list is empty, `sorted(...)` returns `[]`, and `ordered[0]` raises `IndexError`.

Here is a fix that returns `None` when there are no reservations:

```python
def next_reservation(reservations):
    """Return the earliest reservation, as a dict with 'tool', 'member' and 'date'.

    Returns None when there are no reservations.
    """
    if not reservations:
        return None
    return min(reservations, key=lambda r: r["date"])
```

I used `min` instead of sorting the whole list, which gives the same result for one lookup. Returning `None` is the usual choice here, since "no reservations" is a normal state for the shed and not an error. If you would rather have it fail loudly, raise a `ValueError` with a clear message instead.

Nothing in the project calls `next_reservation` yet, and there are no tests, so changing the return value won't break any existing code. When the reservation calendar is built, its callers will need to handle `None`.

I can't write files in this chat, so I haven't changed anything. Paste the snippet over the existing function, or ask in a session that can edit files and I'll apply it and add a test for the empty case.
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
