"""Funniest Loading Screen Tip for Real Life: one tip, at most 25 words.

Python 3.13, standard library only, no network. Prints the tip.
"""

TIP = (
    "Tip: Pressing snooze does not skip the level, it just respawns you "
    "in the same room with less health and the same laundry."
)


def main():
    words = len(TIP.split())
    assert words <= 25, f"tip is {words} words, over the 25 word limit"
    assert TIP.count(".") == 1, "tip must be a single sentence"
    print(TIP)


if __name__ == "__main__":
    main()
