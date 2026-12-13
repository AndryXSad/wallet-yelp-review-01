"""A worn-out wallet leaves its owner a one-star Yelp review.

Design: the wallet speaks first-person, like a customer who has endured
the service. It names one late-night impulse buy with its price and time,
one forgotten subscription with its monthly cost, and ends on the owner's
habit of patting the wallet as if the cash had escaped by itself.
"""

import os

REVIEW = (
    "★☆☆☆☆ Would not be carried again: I'm his wallet, not his "
    "accomplice—$79 sunrise lamp at 2:13 a.m., $12.99/mo Duolingo "
    "the owl gave up on, then he pats me like cash escaped alone."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert "\n" not in REVIEW
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
