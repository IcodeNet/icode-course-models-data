"""Tests for the invented reference table of stays that the lessons compare their own invented data with."""

import numpy as np
import pytest

from course_support.reference import (
    COLUMNS,
    MAX_LEAD_TIME_DAYS,
    MAX_NIGHTS,
    REFERENCE_ROWS,
    ROOM_CAPACITY,
    ROOM_TYPES,
    make_reference,
    price_for,
)


def test_the_same_seed_gives_the_same_rows():
    first, second = make_reference(300, seed=3), make_reference(300, seed=3)
    for name in COLUMNS:
        assert np.array_equal(first.column(name), second.column(name))
    assert np.array_equal(first.room_type, second.room_type)


def test_a_different_seed_gives_different_rows():
    assert not np.array_equal(
        make_reference(300, seed=3).column("price_per_night"), make_reference(300, seed=4).column("price_per_night")
    )


def test_every_row_keeps_the_hotel_rules():
    stays = make_reference()
    assert len(stays) == REFERENCE_ROWS
    assert set(np.unique(stays.room_type)) == set(ROOM_TYPES)
    capacity = np.array([ROOM_CAPACITY[room] for room in stays.room_type])
    assert (stays.guests >= 1).all() and (stays.guests <= capacity).all()
    assert (stays.nights >= 1).all() and (stays.nights <= MAX_NIGHTS).all()
    assert (stays.lead_time_days >= 0).all() and (stays.lead_time_days <= MAX_LEAD_TIME_DAYS).all()
    assert (stays.price_per_night > 0).all()


def test_the_columns_move_together_as_the_story_says():
    stays = make_reference()
    corr = np.corrcoef([stays.column(name) for name in COLUMNS])
    guests, nights, lead, price = (COLUMNS.index(name) for name in COLUMNS)
    assert corr[guests, lead] > 0.3
    assert corr[nights, lead] > 0.5
    assert corr[guests, price] > 0.5


def test_the_price_list():
    assert price_for("standard", 1, 0) == 90.0
    assert price_for("suite", 3, 100) == pytest.approx(230.0 + 30.0 - 10.0)


def test_an_unknown_column_is_an_error():
    with pytest.raises(ValueError, match="Unknown column: room_type"):
        make_reference(10).column("room_type")
