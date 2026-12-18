"""One-line excuse for being late to work (make.fun, at most 160 characters).

Construction, following the measured winner shape for big-field one-liners
(about 130 characters, first person, a concrete digit, a named person, an
escalation beat, and a deadpan final reframe):

- Two exact times, 8:05 and 8:20, make the morning feel logged, not invented.
- Greg is named in the first clause and only revealed as the boss at the end,
  so the culprit was sitting in the passenger seat the whole time.
- The second lockout outbids the first: his keys in his car, then his wife's
  keys in mine, which is why a fifteen-minute favour cost the whole commute.
- The last three words are the sting: after all that, he still marked me late.
"""

import os

LINE = (
    "At 8:05 Greg locked his keys in his car, so I drove him in; "
    "at 8:20 his wife locked hers in mine. Greg's my boss. He marked me late."
)

MAX_CHARS = 160


def main() -> None:
    assert "\n" not in LINE, "the excuse must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    assert LINE.strip() == LINE, "no leading or trailing whitespace"
    assert len(LINE.split()) >= 20, "keep the tiny-story density winners use"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
