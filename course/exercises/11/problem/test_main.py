"""Tests for step 1.2. They use the stand-in model's hand-written replies only: no Ollama, no network."""

from course_support.stand_in import SAMPLE_REVIEWS, StandInModel
from main import MAX_ATTEMPTS, STAYS, build_prompt, check_review, distinct_share, invent_reviews

SUITE = {"room_type": "suite", "nights": 3, "mood": "mixed"}
GOOD = "The suite was large and bright, with a view of the harbour, but the heating was hard to control at night."


def test_the_prompt_names_the_stay_and_forbids_contact_details():
    assert build_prompt(SUITE) == (
        "Write a short review, of two to four sentences, by a guest who stayed 3 nights in a suite room at Harbour "
        "View Hotel and was mixed. Mention the suite room. Write only the review. Do not include any names, email "
        "addresses or phone numbers."
    )


def test_one_night_is_singular():
    assert "stayed 1 night in a standard room" in build_prompt(
        {"room_type": "standard", "nights": 1, "mood": "pleased"}
    )


def test_a_good_review_passes():
    assert check_review(GOOD, SUITE) == []


def test_length_limits():
    assert check_review("Nice suite.", SUITE) == ["too short"]
    assert check_review("The suite was fine. " * 30, SUITE) == ["too long"]


def test_contact_details_are_caught():
    assert check_review(GOOD + " Write to me at sam@example.com.", SUITE) == ["has an email address"]
    assert check_review(GOOD + " Call 07700 900123.", SUITE) == ["has a phone number"]
    assert check_review(GOOD + " Call 07700900123.", SUITE) == ["has a phone number"]


def test_ordinary_numbers_are_not_phone_numbers():
    assert check_review(GOOD + " We paid £135 a night for 3 nights in 2026.", SUITE) == []


def test_a_model_talking_about_itself_is_caught():
    assert check_review("Sure! " + GOOD, SUITE) == ["talks about itself"]
    assert check_review("As an AI, I never stayed, but " + GOOD, SUITE) == ["talks about itself"]


def test_the_room_must_be_mentioned_and_problems_come_in_order():
    assert check_review(GOOD.replace("suite", "room"), SUITE) == ["does not mention the suite room"]
    assert check_review("Here is a review. Email a@example.com", SUITE) == [
        "too short",
        "has an email address",
        "talks about itself",
        "does not mention the suite room",
    ]


def test_the_first_good_reply_is_kept_and_the_model_is_not_asked_again():
    model = StandInModel(["Nice suite.", GOOD, "never used"])
    assert invent_reviews([SUITE], model) == [{"review": GOOD, "attempts": 2, "problems": ["too short"]}]
    assert model.prompts == [build_prompt(SUITE)] * 2


def test_a_stay_with_no_good_reply_gets_none_after_the_last_attempt():
    model = StandInModel(["Nice suite."] * MAX_ATTEMPTS)
    assert invent_reviews([SUITE], model) == [{"review": None, "attempts": MAX_ATTEMPTS, "problems": ["too short"] * 3}]


def test_the_sample_replies_give_seven_reviews_from_fifteen_calls():
    model = StandInModel(SAMPLE_REVIEWS)
    results = invent_reviews(STAYS, model)
    assert [result["review"] is not None for result in results] == [True, True, True, True, True, False, True, True]
    assert sum(result["attempts"] for result in results) == len(SAMPLE_REVIEWS) == 15


def test_distinct_share_counts_repeats_once():
    assert distinct_share(["A good stay.", "a  good stay.", "A bad stay."]) == 2 / 3
    assert distinct_share(["One.", "Two."]) == 1.0
    assert distinct_share([]) == 0.0
