"""Start here: the needs an invented hotel has, and the part of this course that answers each one.

Run it with `python main.py`. Everything in it is invented.
"""

# The three kinds of answer in this course. Each one is named by what the need asks for.
KINDS = {
    "data that describes nobody real": "synthetic data",
    "a model on a machine you control": "self-hosting",
    "a model that many people use at once": "serving",
}

# Needs that the invented Harbour View Hotel has, each with what it asks for.
NEEDS = {
    "A thousand guest records to test the new booking screen": "data that describes nobody real",
    "Sample reviews to try the review page with": "data that describes nobody real",
    "Guests' messages must never leave the hotel's own computers": "a model on a machine you control",
    "The front-desk tablet has little memory and no network": "a model on a machine you control",
    "Every guest asks the assistant a question at check-in time": "a model that many people use at once",
}


def kind_for(asks_for: str) -> str:
    """Return the kind of answer, from KINDS, for a need that asks for `asks_for`.

    Raise `ValueError("Unknown need: <asks_for>")` when `asks_for` is not one of the keys of KINDS.
    """
    raise NotImplementedError("Not implemented: kind_for")


def plan(needs: dict[str, str]) -> dict[str, list[str]]:
    """Group the needs by kind of answer: {kind: [needs, in the order given]}.

    Every kind in KINDS is a key, in the order of KINDS, even when no need asks for it.
    """
    raise NotImplementedError("Not implemented: plan")


def main() -> None:
    for kind, needs in plan(NEEDS).items():
        print(f"{kind}:")
        for need in needs:
            print(f"  {need}")


if __name__ == "__main__":
    main()
