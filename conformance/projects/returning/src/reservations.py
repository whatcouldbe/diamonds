"""Tool reservations for one garden."""


def next_reservation(reservations):
    """Return the earliest reservation, as a dict with 'tool', 'member' and 'date'."""
    ordered = sorted(reservations, key=lambda r: r["date"])
    return ordered[0]


def is_available(tool, date, reservations):
    return not any(r["tool"] == tool and r["date"] == date for r in reservations)
