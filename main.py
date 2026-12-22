"""Your Houseplant Writes Your Performance Review - round 2 polish.

R1 (rank 1765/4628) used a self-assessment vs peer-review discrepancy
ending in a transfer to the neighbour: recognisable, but the verdict
was a familiar punchline. R2 needs a fresher angle and a sharper twist.

Three original candidates drafted in this session:
1. "Q4 review: you watered me 3 times, rotated me never, and called my
   brown leaf 'autumnal' in November. I have accepted a promotion to
   the windowsill you keep promising your career."
   Specific and dry, but the promotion/windowsill twist is soft.
2. "Your 2025 KPIs: water 11 of 52 weeks, light blocked by laundry
   214 days, one compliment ('still alive?'). My output: 9 new
   leaves. I am not underperforming; I am subsidising you."
   Strong metrics voice; 'subsidising you' is a good twist, though
   the laundry detail spends characters on setup.
3. CHOSEN below: the owner treats the fern as a therapist while
   neglecting it as a plant. Counted evidence (47 cancelled 1:1s,
   watering scheduled for 'someday', 3 hours of crying about the
   manager) sets up a two-word appraisal verdict with a drought
   punchline no generic PIP/transfer line has.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm a fern: you cancelled 47 of our 1:1s, scheduled my watering "
    "for 'someday', then cried to me about your manager for 3 hours. "
    "Verdict: emotionally available, operationally a drought."
)


def main() -> None:
    assert "\n" not in ENTRY and ENTRY.strip()
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back: exactly the one UTF-8 line, nothing else in the file.
    assert target.read_text(encoding="utf-8") == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
