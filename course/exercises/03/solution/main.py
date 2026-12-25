"""Lesson 3: is an invented table realistic? Compare its shape with the reference, column by column and pair by pair.

Run it with `python main.py`. The reference (course_support/reference.py) stands in for the real table, and it is
invented too. The two generators here learn nothing from its rows: the naive one guesses, and the shaped one uses
only summaries of the reference (shares, averages and straight-line fits).
"""

from itertools import combinations

import numpy as np
from scipy import stats

from course_support.reference import (
    COLUMNS,
    MAX_LEAD_TIME_DAYS,
    MAX_NIGHTS,
    ROOM_CAPACITY,
    ROOM_RATE,
    ROOM_SHARES,
    ROOM_TYPES,
    Stays,
    make_reference,
)

# The seed and size of each invented table. Both are choices.
SAMPLE_SEED = 11
SAMPLE_ROWS = 1000

# The test's threshold, a choice. A p-value below ALPHA means "a gap this big would come up by chance less than 1 time
# in 100 if the two columns had the same shape", so the column fails. Lower values fail fewer columns.
ALPHA = 0.01
# The largest gap allowed between a correlation in the invented table and the same correlation in the reference. A
# choice: 0.1 is a tenth of the whole scale from no relation (0) to a perfect one (1).
MAX_CORRELATION_GAP = 0.1


def naive_stays(n: int, rng: np.random.Generator) -> Stays:
    """Invent stays the quick way.

    The room is drawn at the reference's shares, every other allowed value is equally
    likely, and only guests and price are tied to the room.
    """
    room_type = rng.choice(ROOM_TYPES, size=n, p=ROOM_SHARES)
    guests = rng.integers(1, np.array([ROOM_CAPACITY[room] for room in room_type]) + 1)
    nights = rng.integers(1, MAX_NIGHTS + 1, size=n)
    lead_time_days = rng.integers(0, MAX_LEAD_TIME_DAYS + 1, size=n)
    price = np.round(np.array([ROOM_RATE[room] for room in room_type]) + rng.uniform(-30, 30, n), 2)
    return Stays(room_type, guests, nights, lead_time_days, price)


def shaped_stays(n: int, rng: np.random.Generator, reference: Stays) -> Stays:
    """Invent stays from summaries of the reference: shares, averages and straight-line fits, never its rows."""
    rooms, room_counts = np.unique(reference.room_type, return_counts=True)
    room_type = rng.choice(rooms, size=n, p=room_counts / room_counts.sum())
    guests = np.empty(n, dtype=int)
    for room in rooms:
        # The share of each number of guests in this room type, in the reference.
        values, counts = np.unique(reference.guests[reference.room_type == room], return_counts=True)
        here = room_type == room
        guests[here] = rng.choice(values, size=here.sum(), p=counts / counts.sum())
    # Lead time: an exponential spread, with the reference's average lead time for each number of guests.
    mean_lead = {g: reference.lead_time_days[reference.guests == g].mean() for g in np.unique(reference.guests)}
    lead_time_days = np.minimum(np.round(rng.exponential([mean_lead[g] for g in guests])), MAX_LEAD_TIME_DAYS)
    # Nights: 1 plus a Poisson count whose average follows a straight line in the lead time, fitted to the reference.
    slope, intercept = np.polyfit(reference.lead_time_days, reference.nights - 1, 1)
    nights = np.minimum(1 + rng.poisson(np.maximum(intercept + slope * lead_time_days, 0)), MAX_NIGHTS)

    # Price: a straight-line fit on the room, the guests and the lead time, plus the spread that the fit leaves.
    def design(stays_room, stays_guests, stays_lead):
        return np.column_stack([stays_room == room for room in rooms] + [stays_guests, stays_lead]).astype(float)

    x = design(reference.room_type, reference.guests, reference.lead_time_days)
    weights, *_ = np.linalg.lstsq(x, reference.price_per_night, rcond=None)
    spread = np.std(reference.price_per_night - x @ weights)
    price = np.round(design(room_type, guests, lead_time_days) @ weights + rng.normal(0, spread, n), 2)
    return Stays(room_type, guests, nights, lead_time_days.astype(int), price)


def ks_distance(a: np.ndarray, b: np.ndarray) -> float:
    """Return the Kolmogorov-Smirnov distance between two samples: the largest gap between their cumulative shares.

    The cumulative share of a sample at a value x is the share of the sample that is at most x. Check every value
    that appears in either sample, and return the largest absolute difference between the two shares, from 0 to 1.
    Raise `ValueError("Both samples need values")` when either is empty.
    """
    a, b = np.sort(np.asarray(a, dtype=float)), np.sort(np.asarray(b, dtype=float))
    if len(a) == 0 or len(b) == 0:
        raise ValueError("Both samples need values")
    values = np.union1d(a, b)
    share_a = np.searchsorted(a, values, side="right") / len(a)
    share_b = np.searchsorted(b, values, side="right") / len(b)
    return float(np.max(np.abs(share_a - share_b)))


def compare_column(sample: np.ndarray, reference: np.ndarray) -> dict:
    """Compare one column with the reference's: {"distance": ks_distance, rounded to 3 decimal places,
    "p_value": `stats.ks_2samp(sample, reference).pvalue`, rounded to 3 decimal places,
    "same_shape": True when the unrounded p-value is at least ALPHA}.
    """
    p_value = float(stats.ks_2samp(sample, reference).pvalue)
    return {
        "distance": round(ks_distance(sample, reference), 3),
        "p_value": round(p_value, 3),
        "same_shape": p_value >= ALPHA,
    }


def correlation_gaps(sample: Stays, reference: Stays) -> dict[str, float]:
    """For every pair of COLUMNS, in the order of `itertools.combinations(COLUMNS, 2)`, return how far the sample's
    correlation is from the reference's: {"<first> ~ <second>": absolute difference, rounded to 3 decimal places}.

    Use `np.corrcoef(x, y)[0, 1]` for the correlation of two columns (`stays.column(name)`).
    """
    gaps = {}
    for first, second in combinations(COLUMNS, 2):
        ours = np.corrcoef(sample.column(first), sample.column(second))[0, 1]
        theirs = np.corrcoef(reference.column(first), reference.column(second))[0, 1]
        gaps[f"{first} ~ {second}"] = round(float(abs(ours - theirs)), 3)
    return gaps


def realism_report(sample: Stays, reference: Stays) -> dict:
    """Return {"columns": {name: compare_column(...) for each of COLUMNS}, "correlations": correlation_gaps(...),
    "failures": [...], "realistic": True when there are no failures}.

    The failures, columns first in the order of COLUMNS, then pairs in their order:
    - "<name>: shape differs (p = <p_value>)" for each column that is not the same shape, the p-value as rounded;
    - "<pair>: correlation off by <gap>" for each pair whose gap is more than MAX_CORRELATION_GAP.
    """
    columns = {name: compare_column(sample.column(name), reference.column(name)) for name in COLUMNS}
    gaps = correlation_gaps(sample, reference)
    failures = [
        f"{name}: shape differs (p = {result['p_value']})"
        for name, result in columns.items()
        if not result["same_shape"]
    ]
    failures += [f"{pair}: correlation off by {gap}" for pair, gap in gaps.items() if gap > MAX_CORRELATION_GAP]
    return {"columns": columns, "correlations": gaps, "failures": failures, "realistic": not failures}


def main() -> None:
    reference = make_reference()
    pairs = [(a, b, np.corrcoef(reference.column(a), reference.column(b))[0, 1]) for a, b in combinations(COLUMNS, 2)]
    print("Reference correlations: " + ", ".join(f"{a} ~ {b} {r:.2f}" for a, b, r in pairs) + "\n")
    for name, make in [("naive", naive_stays), ("shaped", lambda n, rng: shaped_stays(n, rng, reference))]:
        sample = make(SAMPLE_ROWS, np.random.default_rng(SAMPLE_SEED))
        report = realism_report(sample, reference)
        print(f"{name} generator: realistic = {report['realistic']}")
        for column, result in report["columns"].items():
            ours, theirs = sample.column(column).mean(), reference.column(column).mean()
            measures = f"distance {result['distance']}, p = {result['p_value']}"
            print(f"  {column}: average {ours:.1f} (reference {theirs:.1f}), {measures}")
        for failure in report["failures"]:
            print(f"  FAIL {failure}")
        print()


if __name__ == "__main__":
    main()
