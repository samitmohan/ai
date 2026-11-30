# /// script
# requires-python = ">=3.12"
# ///
"""Spaced-repetition deck for the study plan. Cards live in question_bank.md next to this file.

uv run notes/review.py                       list cards due today, oldest first
uv run notes/review.py add Q "ckpt02 | text"  add a card (Q answer, D derive, R redo from blank file)
uv run notes/review.py pass c003 c007        right without hints: card moves up a box
uv run notes/review.py fail c005             wrong or needed a hint: card goes back to box 1
uv run notes/review.py selftest
"""

import re
import sys
from datetime import date, timedelta
from pathlib import Path

BANK = Path(__file__).with_name("question_bank.md")
INTERVALS = [1, 3, 7, 16, 35, 90]  # days until the next review, indexed by box - 1
CARD = re.compile(r"^- \[([QDR])\] id=(c\d{3,}) box=([1-6]) due=(\d{4}-\d{2}-\d{2}) \| (.+)$")


def schedule(box: int, ok: bool, today: date) -> tuple[int, date]:
    box = min(box + 1, len(INTERVALS)) if ok else 1
    return box, today + timedelta(days=INTERVALS[box - 1])


def load() -> tuple[list[str], dict[str, tuple[int, re.Match]]]:
    lines = BANK.read_text().splitlines()
    cards = {}
    for i, line in enumerate(lines):
        if line.startswith("- ["):
            m = CARD.match(line)
            if not m:
                sys.exit(f"{BANK.name}:{i + 1}: malformed card: {line}")
            cards[m[2]] = (i, m)
    return lines, cards


def main(argv: list[str]) -> None:
    today = date.today()
    cmd = argv[0] if argv else "due"
    if cmd == "selftest":
        d = date(2026, 1, 1)
        assert schedule(1, True, d) == (2, date(2026, 1, 4))
        assert schedule(3, True, d) == (4, date(2026, 1, 17))
        assert schedule(6, True, d) == (6, d + timedelta(days=90))
        assert schedule(5, False, d) == (1, date(2026, 1, 2))
        assert CARD.match("- [R] id=c012 box=3 due=2026-01-02 | ckpt02 | logsoftmax fwd+bwd")
        assert not CARD.match("- [X] id=c012 box=3 due=2026-01-02 | t")
        print("selftest ok")
        return
    lines, cards = load()
    if cmd == "due":
        due = sorted((m[4], cid) for cid, (_, m) in cards.items() if m[4] <= today.isoformat())
        print(f"{len(due)} due today, {len(cards)} cards in the deck")
        for _, cid in due:
            m = cards[cid][1]
            print(f"{cid} [{m[1]}] box {m[3]}, due {m[4]} | {m[5]}")
        return
    if cmd == "add":
        if len(argv) != 3 or argv[1] not in ("Q", "D", "R") or not argv[2].strip():
            sys.exit('usage: review.py add Q|D|R "topic | text"')
        cid = f"c{max((int(c[1:]) for c in cards), default=0) + 1:03d}"
        lines.append(f"- [{argv[1]}] id={cid} box=1 due={today + timedelta(days=1)} | {argv[2].strip()}")
        print(f"added {cid}, first review {today + timedelta(days=1)}")
    elif cmd in ("pass", "fail"):
        unknown = [cid for cid in argv[1:] if cid not in cards]
        if unknown or len(argv) < 2:
            sys.exit(f"unknown or missing card ids: {unknown}")
        for cid in argv[1:]:
            i, m = cards[cid]
            box, due = schedule(int(m[3]), cmd == "pass", today)
            text = m[5] + (f" (missed: {today})" if cmd == "fail" else "")
            lines[i] = f"- [{m[1]}] id={cid} box={box} due={due} | {text}"
            print(f"{cid}: box {box}, next review {due}")
    else:
        sys.exit(__doc__)
    BANK.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
