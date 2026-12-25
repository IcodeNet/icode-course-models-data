"""Harbour View Hotel's stays: the reference table that the lessons' invented data is compared with.

In a real project the reference is the real table, such as last year's bookings, which you may study but may not copy
or share because it describes real people. This course has no real data, so this module invents the reference too,
with a fixed seed, and plays that role. No row describes a real hotel, guest or stay; Harbour View Hotel is invented.

The story behind the numbers, which lesson 3 checks an invented copy against:

- most rooms are standard, fewer are deluxe and a few are suites, and a bigger room holds more guests;
- groups of more guests book further ahead, and stays booked further ahead last longer;
- the price per night follows a price list: the room's rate, an extra amount for each guest after the first, and a
  small discount for booking early.

So the columns are not independent: ``guests`` moves with ``lead_time_days``, ``lead_time_days`` with ``nights``, and
``guests`` with ``price_per_night``. A generator that invents columns without linking them misses that.
"""

from dataclasses import dataclass

import numpy as np

# The seed of the reference table. A seed is the starting number of a random-number generator: the same seed gives
# the same rows on every computer. Any number works; this one is a choice.
REFERENCE_SEED = 20261225

# How many stays the reference table holds. Large enough for stable shapes, small enough to test in a second.
REFERENCE_ROWS = 2000

ROOM_TYPES = ("standard", "deluxe", "suite")
# The share of stays in each room type, in the order of ROOM_TYPES.
ROOM_SHARES = (0.60, 0.30, 0.10)
# The most guests each room type holds.
ROOM_CAPACITY = {"standard": 2, "deluxe": 3, "suite": 4}

# The longest stay the hotel takes, in nights.
MAX_NIGHTS = 14
# The furthest ahead the hotel takes bookings, in days (one year).
MAX_LEAD_TIME_DAYS = 365

# The price list behind `price_per_night`, in pounds: the room's rate for one guest, plus EXTRA_GUEST for each guest
# after the first, less EARLY_DISCOUNT_PER_DAY for each day booked ahead, plus PRICE_NOISE of spread that the list
# does not explain (the standard deviation of a normal distribution).
ROOM_RATE = {"standard": 90.0, "deluxe": 135.0, "suite": 230.0}
EXTRA_GUEST = 15.0
EARLY_DISCOUNT_PER_DAY = 0.10  # booking 100 days ahead takes £10 off a night
PRICE_NOISE = 8.0

# How far ahead a stay is booked: an exponential spread whose average is LEAD_TIME_BASE days for one guest, plus
# LEAD_TIME_PER_GUEST days for each guest after the first. Bigger groups plan further ahead.
LEAD_TIME_BASE = 20.0
LEAD_TIME_PER_GUEST = 25.0

# How long a stay lasts: 1 night plus a Poisson count whose average is NIGHTS_BASE, plus 1 more for every
# NIGHTS_LEAD_DAYS days booked ahead. Stays planned further ahead last longer.
NIGHTS_BASE = 1.0
NIGHTS_LEAD_DAYS = 40.0

# The numeric columns that lesson 3 compares, in order.
COLUMNS = ("guests", "nights", "lead_time_days", "price_per_night")


@dataclass(frozen=True)
class Stays:
    """A table of stays, one numpy array per column, all the same length."""

    room_type: np.ndarray
    guests: np.ndarray
    nights: np.ndarray
    lead_time_days: np.ndarray
    price_per_night: np.ndarray

    def __len__(self) -> int:
        return len(self.guests)

    def column(self, name: str) -> np.ndarray:
        """Return one of COLUMNS as an array of floats."""
        if name not in COLUMNS:
            raise ValueError(f"Unknown column: {name}")
        return np.asarray(getattr(self, name), dtype=float)


def price_for(room_type: str, guests: int, lead_time_days: int) -> float:
    """The price list, with no noise: the room's rate, the extra guests and the early-booking discount."""
    return ROOM_RATE[room_type] + EXTRA_GUEST * (guests - 1) - EARLY_DISCOUNT_PER_DAY * lead_time_days


def make_reference(n: int = REFERENCE_ROWS, seed: int = REFERENCE_SEED) -> Stays:
    """Invent `n` stays with the story in this module's docstring. The same `seed` always gives the same rows."""
    rng = np.random.default_rng(seed)
    room_type = rng.choice(ROOM_TYPES, size=n, p=ROOM_SHARES)
    capacity = np.array([ROOM_CAPACITY[room] for room in room_type])
    guests = rng.integers(1, capacity + 1)
    lead_time = rng.exponential(LEAD_TIME_BASE + LEAD_TIME_PER_GUEST * (guests - 1))
    lead_time_days = np.minimum(np.round(lead_time), MAX_LEAD_TIME_DAYS).astype(int)
    nights = np.minimum(1 + rng.poisson(NIGHTS_BASE + lead_time_days / NIGHTS_LEAD_DAYS), MAX_NIGHTS)
    listed = np.array([price_for(r, g, d) for r, g, d in zip(room_type, guests, lead_time_days, strict=True)])
    price = np.round(listed + rng.normal(0, PRICE_NOISE, n), 2)
    return Stays(room_type, guests, nights, lead_time_days, price)
