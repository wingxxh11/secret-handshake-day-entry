"""Name a tiny holiday for today (round-1 revision).

Ordered judge criteria:
  1. A tiny invented holiday: a name plus a one-line way to
     celebrate it today.
  2. Charm: reading it makes you smile and want to celebrate.
  3. Originality: not a familiar rerun or greeting-card line.
  4. The name is crisp and memorable, and the celebration is
     something a person could actually do today.
  5. It lands at once within 140 characters, with no filler.

Round 1 evidence: the incumbent earnest-kindness entry (send
the drafted compliment) landed at the 42nd percentile of a
4,636-entry field, so the crowded compliment frame is rescored
down on charm and originality. Each challenger below comes
from a different mechanism family (a co-invented one-time
ritual, a museum plaque for an ordinary object, a toast to
what has not happened, borrowed courage worn all day, a
second hello, a tiny unprompted repair) and is scored 0-3
against the five criteria after a two-stance duel in which
the handshake ritual beat the incumbent 4-1 on criteria under
both the literal and the practitioner stance, with no stance
loss. The deterministic winner is written as one UTF-8 line
to /output/entry.txt for the sealed scorer.
"""

import os

LINES = [
    ("five-minute-museum",
     "Five-Minute Museum Day: pick one ordinary object, write "
     "its plaque, and charge yourself admission.",
     (3, 3, 3, 2, 2)),
    ("unfinished-toast",
     "Unfinished Toast Day: raise a glass to something that "
     "has not happened yet, and drink to it anyway.",
     (3, 2, 2, 3, 3)),
    ("secret-handshake",
     "Secret Handshake Day: invent one with someone today, "
     "use it exactly once, and never explain it.",
     (3, 3, 3, 3, 3)),
    ("borrowed-courage",
     "Borrowed Courage Day: wear the outfit you keep saving "
     "for a braver you, all day, for no occasion.",
     (3, 2, 2, 2, 2)),
    ("second-hello",
     "Second Hello Day: greet someone you already saw today "
     "like their arrival is the best part of the morning.",
     (3, 3, 2, 3, 2)),
    ("tiny-apology",
     "Tiny Apology Day: fix one small thing you broke, "
     "borrowed, or forgot, before anyone has to ask.",
     (3, 2, 1, 3, 3)),
    ("unsent-compliment",
     "Unsent Compliment Day: send the kind draft exactly as "
     "written, typos, courage, and all.",
     (3, 2, 2, 3, 3)),
]


def check_legal(lines):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in lines]
    texts = [row[1] for row in lines]
    assert len(lines) >= 5, "need a real field of candidates"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in lines:
        assert 1 <= len(text) <= 140, (name, len(text))
        # The gate counts UTF-8 text; keep bytes inside it too.
        assert len(text.encode("utf-8")) <= 140, name
        assert text == text.strip() and "\n" not in text, name
        assert "  " not in text, name
        # Name plus celebration: a holiday name before the colon
        # and a doable celebration clause after it.
        title, sep, celebration = text.partition(": ")
        assert sep and title.endswith(" Day"), name
        assert len(celebration.split()) >= 5, name
        assert text.endswith("."), name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3
                   for s in scores), name
    return True


def ordering(row):
    """Total first, then charm, originality, doability, landing."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c3, c4, c5, c1)


def pick(lines):
    check_legal(lines)
    best = max(ordering(row) for row in lines)
    tied = [row for row in lines if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(LINES)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(LINES))) == winner
    totals = sorted((sum(row[2]) for row in LINES), reverse=True)
    # The duel winner must lead the runner-up, no tie at top.
    assert totals[0] > totals[1], totals
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    run()
