"""Tests for lesson 1. They use invented guests only: Faker's names, and this lesson's own safe contact details."""

import numpy as np
from faker import Faker

from course_support.reference import MAX_NIGHTS, ROOM_CAPACITY, ROOM_TYPES
from main import GUEST_SEED, drama_phone, email_for, invent_guest, invent_guests, problems

GOOD_ROW = {
    "guest_id": "G0001",
    "name": "Ruth Oneill",
    "email": "ruth.oneill.0001@example.com",
    "phone": "07700 900042",
    "room_type": "deluxe",
    "guests": 3,
    "nights": 2,
}


def test_an_email_is_built_from_the_name_and_the_number():
    assert email_for("Ms Ruth O'Neill", 7) == "ms.ruth.oneill.0007@example.com"
    assert email_for("Tom Hale-Price", 1234) == "tom.haleprice.1234@example.com"


def test_a_phone_number_is_always_in_the_drama_range():
    rng = np.random.default_rng(1)
    numbers = [drama_phone(rng) for _ in range(500)]
    assert all(number.startswith("07700 900") and len(number) == 12 for number in numbers)
    assert all(number[-3:].isdigit() for number in numbers)
    assert len(set(numbers)) > 100


def test_one_guest_has_every_column_in_order():
    fake = Faker("en_GB")
    fake.seed_instance(1)
    row = invent_guest(fake, np.random.default_rng(1), 7)
    assert list(row) == ["guest_id", "name", "email", "phone", "room_type", "guests", "nights"]
    assert row["guest_id"] == "G0007"
    assert row["email"] == email_for(row["name"], 7)
    assert row["room_type"] in ROOM_TYPES and isinstance(row["room_type"], str)
    assert len(row["name"].split()) >= 2


def test_invented_guests_keep_every_rule():
    rows = invent_guests(500)
    assert all(problems(row) == [] for row in rows)
    assert all(1 <= row["guests"] <= ROOM_CAPACITY[row["room_type"]] for row in rows)
    assert {row["nights"] for row in rows} <= set(range(1, MAX_NIGHTS + 1))
    assert len({row["email"] for row in rows}) == 500


def test_room_types_follow_their_shares():
    rows = invent_guests(1000)
    shares = [sum(row["room_type"] == room for row in rows) / 1000 for room in ROOM_TYPES]
    assert shares[0] > shares[1] > shares[2] > 0


def test_the_same_seed_gives_the_same_table():
    assert invent_guests(50, GUEST_SEED) == invent_guests(50, GUEST_SEED)
    assert invent_guests(50, 1) != invent_guests(50, 2)


def test_a_good_row_has_no_problems():
    assert problems(GOOD_ROW) == []


def test_each_broken_rule_is_named_in_order():
    row = {**GOOD_ROW, "email": "ruth@gmail.com", "phone": "07700 123456", "guests": 4, "nights": 15}
    assert problems(row) == [
        "email is not at example.com",
        "phone is not in the drama range",
        "guests outside 1 to 3 for a deluxe",
        "nights outside 1 to 14",
    ]


def test_an_unknown_room_and_too_few_guests():
    assert problems({**GOOD_ROW, "room_type": "penthouse"}) == ["unknown room type: penthouse"]
    assert problems({**GOOD_ROW, "guests": 0}) == ["guests outside 1 to 3 for a deluxe"]
    assert problems({**GOOD_ROW, "nights": 0}) == ["nights outside 1 to 14"]
    assert problems({**GOOD_ROW, "phone": "07700 9000421"}) == ["phone is not in the drama range"]
