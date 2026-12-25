"""Lesson 1: invent a table of hotel guests that is realistic enough to use and safe to share.

Run it with `python main.py`. Every row is invented: Faker makes the names, and this file's own generators make the
contact details and the stays, so that no address or number can belong to a real person.
"""

import re

import numpy as np
from faker import Faker

from course_support.reference import MAX_NIGHTS, ROOM_CAPACITY, ROOM_SHARES, ROOM_TYPES

# The seed for both random-number generators, Faker's and numpy's: the same seed gives the same table on every
# computer, with the same pinned Faker version. Any number works; this one is a choice.
GUEST_SEED = 7

# How many guests `main` invents. A choice: enough to show the checks at work, small enough to run in a second.
GUEST_ROWS = 1000

# Faker's locale: British names. A locale is a language and country setting.
LOCALE = "en_GB"

# example.com is reserved for examples by the internet's own rules (RFC 2606), so no real mailbox can exist there.
EMAIL_DOMAIN = "example.com"

# The UK regulator, Ofcom, keeps the mobile numbers 07700 900000 to 07700 900999 for drama and examples: none of them
# is ever given to a real phone. PHONE_PREFIX is the part that every one of them shares.
PHONE_PREFIX = "07700 900"


def email_for(name: str, number: int) -> str:
    """Return an address at EMAIL_DOMAIN for `name`, unique because of `number`.

    Keep only the letters and spaces of the name, lower-case it and join its words with ".", then add "." and
    `number` as four digits: `email_for("Ms Ruth O'Neill", 7)` is "ms.ruth.oneill.0007@example.com".
    """
    raise NotImplementedError("Not implemented: email_for")


def drama_phone(rng: np.random.Generator) -> str:
    """Return a mobile number in the drama range: PHONE_PREFIX and three random digits, such as "07700 900042"."""
    raise NotImplementedError("Not implemented: drama_phone")


def invent_guest(fake: Faker, rng: np.random.Generator, number: int) -> dict:
    """Return one invented guest and stay as a dictionary with these keys, in this order:

    - `guest_id`: "G" and `number` as four digits, such as "G0007";
    - `name`: `fake.first_name()` and `fake.last_name()`, with a space between them;
    - `email`: `email_for(name, number)`; `phone`: `drama_phone(rng)`;
    - `room_type`: one of ROOM_TYPES, drawn with the shares in ROOM_SHARES (`rng.choice(..., p=...)`), as a str;
    - `guests`: a whole number from 1 to the room's ROOM_CAPACITY; `nights`: a whole number from 1 to MAX_NIGHTS.
    """
    raise NotImplementedError("Not implemented: invent_guest")


def problems(row: dict) -> list[str]:
    """Return every rule that `row` breaks, as messages in this order (an empty list when it breaks none):

    - "email is not at example.com" when the email does not end with "@" and EMAIL_DOMAIN;
    - "phone is not in the drama range" when the phone is not PHONE_PREFIX followed by exactly three digits;
    - "unknown room type: <room_type>" when the room is not in ROOM_TYPES (then skip the guests check);
    - "guests outside 1 to <capacity> for a <room_type>" when guests is less than 1 or more than ROOM_CAPACITY allows;
    - "nights outside 1 to 14" when nights is less than 1 or more than MAX_NIGHTS.
    """
    raise NotImplementedError("Not implemented: problems")


def invent_guests(n: int = GUEST_ROWS, seed: int = GUEST_SEED) -> list[dict]:
    """Invent `n` guests. Faker and numpy both start from `seed`, so the same seed gives the same rows."""
    fake = Faker(LOCALE)
    fake.seed_instance(seed)
    rng = np.random.default_rng(seed)
    return [invent_guest(fake, rng, number) for number in range(1, n + 1)]


def faker_free_emails(n: int = GUEST_ROWS, seed: int = GUEST_SEED) -> list[str]:
    """Faker's own `free_email()`: addresses at real free email services, which this lesson does not use."""
    fake = Faker(LOCALE)
    fake.seed_instance(seed)
    return [fake.free_email() for _ in range(n)]


def main() -> None:
    guests = invent_guests()
    for row in guests[:3]:
        print(row)
    broken = sum(1 for row in guests if problems(row))
    emails = {row["email"] for row in guests}
    print(f"\n{len(guests)} guests invented; {broken} break a rule; {len(emails)} different email addresses.")
    print(f"The same seed gives the same table: {invent_guests() == guests}")
    rooms = {room: sum(row["room_type"] == room for row in guests) for room in ROOM_TYPES}
    print(f"Rooms: {rooms}; average stay: {np.mean([row['nights'] for row in guests]):.1f} nights.")
    free = faker_free_emails()
    real_domains = sorted({email.split("@")[1] for email in free})
    unsafe = sum(1 for email in free if not email.endswith("@" + EMAIL_DOMAIN))
    print(f"Faker's free_email(): {unsafe} of {len(free)} addresses are at real services, such as {real_domains[:3]}.")


if __name__ == "__main__":
    main()
