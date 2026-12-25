"""Lesson 2: invent guest reviews with a small local model, and check every reply before it is kept.

Run it with `python main.py` to use the course's stand-in model: hand-written replies, the same every time, with no
model needed. Run `python main.py --live` to ask a real model through Ollama, on your own computer, after
`npm run local-model` (in the `course` folder) has made it ready. Every stay and review is invented.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections.abc import Callable

from course_support.stand_in import SAMPLE_REVIEWS, StandInModel

# The course's free local model, pinned by its Ollama tag: about 0.5 billion parameters, 398 MB to download.
# COURSE_CHAT_MODEL picks another one, such as "qwen2.5:1.5b", if you have it.
MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "qwen2.5:0.5b"
# Ollama's address on your own computer. Nothing leaves the machine.
OLLAMA_URL = "http://127.0.0.1:11434"
# The model's seed: with the same seed, model, prompt and settings, Ollama gives the same reply. A choice.
MODEL_SEED = 7
# How freely the model picks its words: 0 always takes the likeliest next word, higher values vary more. A choice:
# reviews should differ from each other, so this is above 0.
TEMPERATURE = 0.8
# The most tokens (pieces of words) one reply may have. A choice: enough for three or four sentences.
MAX_TOKENS = 120
# How long to wait for one reply, in seconds. A small model on a laptop usually answers in a few.
TIMEOUT_SECONDS = 60

# The checks on every reply. A review shorter than MIN_WORDS says too little to test a review page with, and one
# longer than MAX_WORDS is not the short review that the prompt asks for. Both are choices.
MIN_WORDS = 12
MAX_WORDS = 80
# Openings that show the model talking about itself or the task, instead of writing the review.
MODEL_TALK = ("as an ai", "sure", "here is", "here's", "certainly")
# How many times to ask for one stay before giving up on it. A choice: each try costs a model call.
MAX_ATTEMPTS = 3

# Eight invented stays to write reviews for: the room, the number of nights and how the guest felt.
STAYS = [
    {"room_type": "standard", "nights": 2, "mood": "pleased"},
    {"room_type": "deluxe", "nights": 5, "mood": "disappointed"},
    {"room_type": "suite", "nights": 3, "mood": "mixed"},
    {"room_type": "standard", "nights": 1, "mood": "pleased"},
    {"room_type": "deluxe", "nights": 7, "mood": "mixed"},
    {"room_type": "standard", "nights": 2, "mood": "disappointed"},
    {"room_type": "suite", "nights": 4, "mood": "pleased"},
    {"room_type": "standard", "nights": 2, "mood": "pleased"},
]


def ask_ollama(prompt: str) -> str:
    """Send `prompt` to the local model through Ollama's generate API, and return the text of its reply."""
    body = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"seed": MODEL_SEED, "temperature": TEMPERATURE, "num_predict": MAX_TOKENS},
    }
    request = urllib.request.Request(
        f"{OLLAMA_URL}/api/generate", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read())["response"].strip()


def build_prompt(stay: dict) -> str:
    """Return the prompt for one stay, in exactly this form, with the stay's values filled in:

    "Write a short review, of two to four sentences, by a guest who stayed <nights> nights in a <room_type> room at
    Harbour View Hotel and was <mood>. Mention the <room_type> room. Write only the review. Do not include any names,
    email addresses or phone numbers."

    With 1 night, write "1 night", not "1 nights".
    """
    nights = f"{stay['nights']} night" + ("" if stay["nights"] == 1 else "s")
    return (
        f"Write a short review, of two to four sentences, by a guest who stayed {nights} in a {stay['room_type']} "
        f"room at Harbour View Hotel and was {stay['mood']}. Mention the {stay['room_type']} room. Write only the "
        "review. Do not include any names, email addresses or phone numbers."
    )


def check_review(text: str, stay: dict) -> list[str]:
    """Return every check that `text` fails as a review of `stay`, in this order (an empty list when it passes):

    - "too short" with fewer than MIN_WORDS words, or "too long" with more than MAX_WORDS (words split on spaces);
    - "has an email address" when it contains something@something;
    - "has a phone number" when it contains 7 or more digits in a row, which may be separated by single spaces;
    - "talks about itself" when it starts, ignoring case, with any of MODEL_TALK;
    - "does not mention the <room_type> room" when the stay's room type is not in it, ignoring case.
    """
    found = []
    words = len(text.split())
    if words < MIN_WORDS:
        found.append("too short")
    elif words > MAX_WORDS:
        found.append("too long")
    if re.search(r"\S+@\S+", text):
        found.append("has an email address")
    if re.search(r"\d(?: ?\d){6,}", text):
        found.append("has a phone number")
    if text.strip().lower().startswith(MODEL_TALK):
        found.append("talks about itself")
    if stay["room_type"] not in text.lower():
        found.append(f"does not mention the {stay['room_type']} room")
    return found


def invent_reviews(stays: list[dict], generate: Callable[[str], str]) -> list[dict]:
    """Ask `generate` for one review per stay, and keep the first reply that passes `check_review`.

    For each stay, call `generate(build_prompt(stay))` up to MAX_ATTEMPTS times, stopping at the first reply with no
    problems. Return one dictionary per stay, in order: {"review": the kept reply, or None when every attempt failed,
    "attempts": how many calls it took, "problems": the problems of every rejected reply, in order, as one flat list}.
    """
    results = []
    for stay in stays:
        prompt, rejected, review, attempts = build_prompt(stay), [], None, 0
        while attempts < MAX_ATTEMPTS and review is None:
            attempts += 1
            reply = generate(prompt)
            problems = check_review(reply, stay)
            if problems:
                rejected.extend(problems)
            else:
                review = reply
        results.append({"review": review, "attempts": attempts, "problems": rejected})
    return results


def distinct_share(reviews: list[str]) -> float:
    """Return the share of `reviews` that are different from each other, from 0 to 1.

    Two reviews count as the same when they match after lower-casing and squeezing every run of spaces into one.
    With no reviews, return 0.0.
    """
    if not reviews:
        return 0.0
    return len({" ".join(review.lower().split()) for review in reviews}) / len(reviews)


def main() -> None:
    live = "--live" in sys.argv[1:]
    generate = ask_ollama if live else StandInModel(SAMPLE_REVIEWS)
    print(f"Replies from: {MODEL_NAME + ' through Ollama' if live else 'the stand-in model (hand-written replies)'}\n")
    try:
        results = invent_reviews(STAYS, generate)
    except urllib.error.URLError:
        sys.exit(
            f"Ollama does not answer on {OLLAMA_URL}. In the course folder, run `npm run local-model`, then try again."
        )
    for stay, result in zip(STAYS, results, strict=True):
        print(f"{stay['room_type']}, {stay['nights']} night(s), {stay['mood']}: {result['attempts']} attempt(s)")
        print(f"  rejected for: {result['problems'] or 'nothing'}")
        print(f"  kept: {result['review'] or 'no review: every attempt failed'}")
    kept = [result["review"] for result in results if result["review"]]
    calls = sum(result["attempts"] for result in results)
    print(f"\n{len(kept)} of {len(STAYS)} stays have a review, from {calls} model calls.")
    if kept:
        print(f"Model calls per kept review: {calls / len(kept):.1f}.")
    print(f"Different reviews: {distinct_share(kept):.0%} of those kept.")


if __name__ == "__main__":
    main()
