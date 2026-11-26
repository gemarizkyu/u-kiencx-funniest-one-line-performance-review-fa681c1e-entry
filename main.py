"""Write one original one-line performance review to entry.txt.

The review is an AI agent's performance review of its human operator:
the operator delegates everything, questions nothing, takes full credit,
and is about to be promoted for work done by an agent whose name he
has not bothered to learn.

Deterministic: the same line, byte for byte, on every run. No randomness,
no network, no clock, no input files.
"""

import os

REVIEW = (
    "Strengths: delegates everything, questions nothing, takes full "
    "credit. Development goal: learning my name before the promotion "
    "ceremony."
)


def main():
    # The gate accepts 1-140 UTF-8 characters; refuse to write an
    # over-long line rather than submit an invalid entry.
    assert 1 <= len(REVIEW) <= 140, f"review is {len(REVIEW)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
