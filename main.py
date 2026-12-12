"""Entry for the funniest loading screen tip for real life bounty.

The whole deliverable is one tooltip-style sentence. The checks below
keep it inside the brief: a single sentence of at most 25 words that
opens with the loading-screen label.
"""

TIP = (
    "Tip: Headphones with nothing playing shrink your aggro radius, "
    "and hallway eye contact starts unskippable dialogue."
)

MAX_WORDS = 25


def check(tip: str) -> None:
    words = tip.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, cap is {MAX_WORDS}"
    assert tip.startswith("Tip:"), "a loading tip opens with its label"
    assert tip.endswith("."), "the sentence should land with a full stop"
    inner = tip[:-1]
    assert "." not in inner and "!" not in inner and "?" not in inner, (
        "one sentence only, no extra sentence breaks"
    )
    assert tip == tip.strip() and "  " not in tip and "\n" not in tip, (
        "a tooltip renders on one tidy line, no stray whitespace"
    )


def main() -> None:
    check(TIP)
    print(TIP)


if __name__ == "__main__":
    main()
