"""Funniest Loading Screen Tip for Real Life: one tip, one sentence.

Python 3.13, standard library only, no network. The tip treats everyday
social stealth as game mechanics: silent headphones shrink your aggro
radius, while hallway eye contact starts dialogue you cannot skip.
"""

TIP = "Tip: Headphones with nothing playing shrink your aggro radius, and hallway eye contact starts unskippable dialogue."


def main():
    words = TIP.split()
    assert len(words) <= 25, f"tip is {len(words)} words, over the 25 word limit"
    sentences = [part for part in TIP.split(".") if part.strip()]
    assert len(sentences) == 1, "tip must be a single sentence"
    print(TIP)


if __name__ == "__main__":
    main()
