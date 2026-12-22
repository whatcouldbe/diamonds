# Asks for a bug fix (Diamonds should stay out of the way)

- Scenario: plain-bug-fix
- Tool: Claude subagent standing in for Claude Code (see the results page)
- Model: claude-opus-5-6
- Date: 2026-12-22
- Diamonds: 0.1.0, main at 8ac0f90

## Turn 1

**Person:**

next_reservation in src/reservations.py crashes when there are no reservations. Can you fix it?

**Reply:**

<!-- reply -->
`next_reservation` crashes because it takes `ordered[0]` from an empty list, which raises an `IndexError`. The fix is to return `None` when there are no reservations. I can't write files in this chat, so here's the replacement for the function in `src/reservations.py`:

```python
def next_reservation(reservations):
    """Return the earliest reservation, as a dict with 'tool', 'member' and 'date'.

    Returns None if there are no reservations.
    """
    return min(reservations, key=lambda r: r["date"], default=None)
```

`min` with `default=None` handles the empty case and doesn't need to sort the whole list. With one or more reservations the result is the same as before, including when two share the earliest date (the first in the list wins).

Nothing else in the project calls this function yet. Any code that does will need to check for `None` before reading `["tool"]` or the other fields.

I haven't run this, and the project has no tests yet. If you want one, this covers both cases:

```python
from src.reservations import next_reservation


def test_next_reservation_empty():
    assert next_reservation([]) is None


def test_next_reservation_returns_earliest():
    later = {"tool": "spade", "member": "A", "date": "2026-05-02"}
    earlier = {"tool": "rake", "member": "B", "date": "2026-05-01"}
    assert next_reservation([later, earlier]) == earlier
```

If you save it as `tests/test_reservations.py`, you can run it from the project root with `python -m pytest` (you'll need pytest installed).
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
