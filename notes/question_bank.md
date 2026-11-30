# Question bank

A spaced-repetition deck. Every card has a box (1-6) and a due date. Get it right without a hint
and it moves up a box: the next review comes 1, 3, 7, 16, 35, then 90 days later. Miss it and it
drops to box 1, due tomorrow, with a `(missed: YYYY-MM-DD)` tag. Something learned on day 4
comes back on days 5, 8, 15 and 31 if you keep getting it right.

Card types:
- `Q`: answer out loud.
- `D`: derive on paper.
- `R`: rewrite from a blank file in `~/personal/learning/redo/`, timed, AI off, then check it
  against torch or your own tests.

Never edit card lines by hand. Use `uv run notes/review.py` (run with no arguments to see due
cards; `add`, `pass` and `fail` change them). The script stops on a malformed line.

## Cards

