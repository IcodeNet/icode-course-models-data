"""Tests for Start here. They use the invented hotel's needs only."""

import pytest

from main import KINDS, NEEDS, kind_for, plan


def test_data_about_nobody_is_synthetic_data():
    assert kind_for("data that describes nobody real") == "synthetic data"


def test_a_model_you_control_is_self_hosting():
    assert kind_for("a model on a machine you control") == "self-hosting"


def test_many_users_at_once_is_serving():
    assert kind_for("a model that many people use at once") == "serving"


def test_an_unknown_need_is_an_error():
    with pytest.raises(ValueError, match="Unknown need: a new logo"):
        kind_for("a new logo")


def test_the_plan_groups_the_hotel_needs():
    assert plan(NEEDS) == {
        "synthetic data": [
            "A thousand guest records to test the new booking screen",
            "Sample reviews to try the review page with",
        ],
        "self-hosting": [
            "Guests' messages must never leave the hotel's own computers",
            "The front-desk tablet has little memory and no network",
        ],
        "serving": ["Every guest asks the assistant a question at check-in time"],
    }


def test_every_kind_is_in_the_plan_even_when_empty():
    assert plan({"Test data for the spa booking form": "data that describes nobody real"}) == {
        "synthetic data": ["Test data for the spa booking form"],
        "self-hosting": [],
        "serving": [],
    }
    assert list(plan({})) == list(KINDS.values())
