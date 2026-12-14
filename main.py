"""The Funniest One-Line Late Excuse (sprint).

Gate: entry.txt 1-160 chars, single sentence. Judge: fresh twist,
tight single clause, sayable out loud, good-natured.
"""

import os

LIMIT = 160

CANDIDATES = [
    "Sorry I am late because something unexpected happened on the way.",
    "I got stuck behind a wedding convoy, and by the third horn I was emotionally part of the family.",
    "My elevator stopped on every floor like it was collecting side quests, and I was the final boss.",
    "A toddler in the bakery queue paid in stickers, and the cashier accepted them, so we all had to respect the economy.",
    "My shoes were exactly where I left them, which felt suspicious, so I checked the whole house for the trap.",
]

# Fresh image, sayable aloud, one sentence, twist in the final clause.
IMAGE = ["wedding convoy", "third horn", "side quests", "paid in stickers", "suspicious"]
TWIST = ["part of the family", "final boss", "respect the economy", "for the trap"]
BAD = ["something unexpected"]


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in IMAGE)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    points -= max(0, len(text) - 105) // 15
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best and best.count(".") == 1, "gate: single sentence"
    assert "wedding convoy" in best, "gate: fresh concrete image"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
