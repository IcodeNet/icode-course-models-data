"""A stand-in for a language model, for tests and for running a lesson without one.

A real model needs a running server, and its replies can change from run to run. A test needs the opposite: the same
reply every time, with no network. `StandInModel(replies)` is a function that takes a prompt and returns the next of
`replies`, in order, and keeps every prompt it was sent in `prompts`.

`SAMPLE_REVIEWS` are hand-written replies in the shape that a small model gives when asked for a hotel review. They
are not a recording of any model: they are written to include the faults that a small model's replies really have
(contact details, a chatty opening, a reply that is too short or too long, a repeat), so that a lesson's checks have
something to catch. Every name, hotel and detail in them is invented, and the contact details are the reserved,
never-real kind from lesson 1 (example.com, and Ofcom's drama range).
"""

from dataclasses import dataclass, field


@dataclass
class StandInModel:
    """A pretend model: each call returns the next reply, in order, and records the prompt it was given."""

    replies: list[str]
    prompts: list[str] = field(default_factory=list)

    def __call__(self, prompt: str) -> str:
        if len(self.prompts) >= len(self.replies):
            raise AssertionError(
                f"The stand-in model has {len(self.replies)} replies but was called {len(self.prompts) + 1} times."
            )
        self.prompts.append(prompt)
        return self.replies[len(self.prompts) - 1]


SAMPLE_REVIEWS = [
    # 1. A standard room, 2 nights, pleased: kept at once.
    "The standard room was small but spotless, and the bed was very comfortable. Breakfast was generous and the staff "
    "remembered our names by the second morning. We would happily stay again.",
    # 2. A deluxe room, 5 nights, disappointed: the first reply gives contact details, the second is kept.
    "Our deluxe room smelled of damp and the window would not close. "
    "Email me at sam.reid@example.com if you want details.",
    "The deluxe room looked nothing like the photos: the carpet was stained and the window would not shut. Five nights "
    "of traffic noise left us exhausted, and nobody at reception seemed to care.",
    # 3. A suite, 3 nights, mixed: the first reply opens like a chatbot, the second is too short, the third is kept.
    "Sure! Here is a review of the suite: The view was lovely, but the heating was hard to control.",
    "Nice suite.",
    "The suite had a lovely view over the harbour and plenty of space for the four of us. The heating, though, was "
    "either off or roaring, and the lift was out of order for two of our three nights.",
    # 4. A standard room, 1 night, pleased: kept at once.
    "A quick one-night stay in a standard room before an early ferry. Check-in took two minutes, the room was quiet "
    "and warm, and the coffee in the morning was excellent.",
    # 5. A deluxe room, 7 nights, mixed: the first reply forgets the room, the second gives a phone number, the
    # third is kept.
    "A week by the sea was just what we needed. The pool was cold, but the restaurant made up for it every evening.",
    "The deluxe room was bright and the balcony faced the sea. "
    "Call 07700 900123 if you want to ask me anything about it.",
    "We spent a week in a deluxe room with a balcony facing the sea, which we loved. The pool was too cold to use, and "
    "housekeeping skipped our room twice, but the restaurant made up for a lot.",
    # 6. A standard room, 2 nights, disappointed: every reply breaks a rule, so the stay gets no review.
    "As an AI, I have not stayed in a hotel, but here is a review of a standard room.",
    "Terrible standard room. Avoid.",
    "As an AI language model, I cannot share personal experiences of a standard room.",
    # 7. A suite, 4 nights, pleased: kept at once.
    "The suite was the best room we have ever had on holiday: a separate sitting room, a deep bath and a view of the "
    "boats coming in. Four nights felt far too short, and the staff could not have been kinder.",
    # 8. A standard room, 2 nights, pleased: the same words as review 1, so it is kept and counted as a repeat.
    "The standard room was small but spotless, and the bed was very comfortable. Breakfast was generous and the staff "
    "remembered our names by the second morning. We would happily stay again.",
]
