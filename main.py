"""One-line McDonald's-style cheeseburger recipe, built grill-first."""

STATIONS = {
    "grill": "Sear a salted, juicy beef patty till lacy-edged",
    "cheese": "melt American cheese over it",
    "bun": "stack on a toasted sesame bun with pickle, onion, ketchup, mustard; wrap warm",
}


def recipe():
    # Assembly-line order matters: cheese melts on the grill, not the bun.
    return ", ".join(STATIONS[step] for step in ("grill", "cheese", "bun")) + "."


def main():
    line = recipe()
    assert "\n" not in line and len(line) <= 160, len(line)
    print(line)


if __name__ == "__main__":
    main()
