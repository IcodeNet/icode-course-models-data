"""Tests for the stand-in model that lets lesson 2 run, and be tested, with no real model."""

import re

import pytest

from course_support.stand_in import SAMPLE_REVIEWS, StandInModel


def test_it_replays_the_replies_in_order_and_records_the_prompts():
    model = StandInModel(["one", "two"])
    assert [model("a"), model("b")] == ["one", "two"]
    assert model.prompts == ["a", "b"]


def test_it_refuses_to_invent_a_reply_it_was_not_given():
    model = StandInModel(["one"])
    model("a")
    with pytest.raises(AssertionError, match="has 1 replies but was called 2 times"):
        model("b")


def test_the_sample_contact_details_are_the_never_real_kind():
    for reply in SAMPLE_REVIEWS:
        for address in re.findall(r"\S+@(\S+?)\.?(?:\s|$)", reply):
            assert address == "example.com"
        for number in re.findall(r"0\d{3} ?\d{6}", reply):
            assert number.startswith("07700 900")
