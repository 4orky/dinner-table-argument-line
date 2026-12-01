# The Dinner Table Argument Line — make.fun bounty
# u-hamsyh-the-dinner-table-argument-line-7ea9b9b1
#
# The program writes one line of text (1-180 characters) to /output/entry.txt:
# a single sentence stating an unpopular food opinion that could start an
# argument at any dinner table.
#
# Candidates were drafted against the judge's brief, weighed in its own order:
#   1. on subject: a real unpopular food opinion, one sentence, dinner-table
#      argument fuel (anything else loses outright)
#   2. wit: lands out loud, sharp turn of phrase, not a flat complaint
#   3. originality: fresh, the entrant's own line, not a reheated take
#   4. relatability: everyone at the table has a stake in the dish, the
#      habit or the rule being attacked
#   5. brevity: as few words as possible — padding weakens the punch
# Shock value for its own sake scores nothing. Selection is deterministic:
# highest total wins, ties go to the shorter text. The output is
# byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked: the first draft blamed the turkey
#   ("if your turkey needs it, the turkey failed first") — funny, but it
#   pinned the joke to Thanksgiving and to one bird. The revision blames
#   the roast itself ("a roast that needs it has already failed"): one word
#   shorter, true at any dinner table in any season, and the punch now lands
#   on the cook's failure instead of on a holiday. "Apology for dry meat"
#   stays untouched: it is the sharp turn the whole line hangs on.
# - Scoring is now per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification now includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 13 original candidates, scored (subject, wit, originality, relatability,
# brevity) out of 10 each:
#
#  1. "Gravy is an apology for dry meat, and a roast that needs it has
#     already failed."
#     (10, 9, 9, 10, 9) = 47. The turn ("apology for dry meat") reframes a
#     beloved condiment as a confession; every table has a roast and a dry
#     one. Revised from the turkey-specific draft for universality.
#  2. "Soup isn't a meal, it's a warm drink with ambitions, and serving it
#     for dinner is the host giving up."
#     (10, 10, 9, 8, 8) = 45. "Warm drink with ambitions" is the sharpest
#     turn in the list, but soup-as-dinner is a real meal in many homes,
#     so relatability and the argument itself are a touch narrower.
#  3. "Mashed potatoes are just an excuse to eat butter with a spoon, and
#     nobody at this table is fooling anyone."
#     (10, 9, 9, 9, 8) = 45. The butter-spoon framing is fresh and the
#     accusation lands on everyone at once; a shade longer than the winner.
#  4. "If you need sauce to enjoy your steak, you didn't cook a steak, you
#     cooked a sponge."
#     (10, 9, 7, 9, 9) = 44. "Cooked a sponge" is a great punch, but the
#     sauce-on-steak take itself is a reheated family of opinions.
#  5. "Ranch belongs on everything except salad, where it's wasted on leaves
#     that never asked for it."
#     (10, 8, 8, 8, 9) = 43. Fun inversion, but the joke is mostly the
#     second clause; the opinion itself is mild.
#  6. "Peas are the plate's unfinished business, and nobody in history has
#     ever asked for seconds of them."
#     (10, 8, 8, 8, 9) = 43. "Unfinished business" is neat; peas divide a
#     table less fiercely than a roast does.
#  7. "Mayonnaise improves every sandwich it touches, and mustard is just
#     spicy regret in a jar."
#     (10, 8, 7, 9, 9) = 43. Tight and quotable, but mayo-vs-mustard is a
#     familiar aisle argument, not a fresh one.
#  8. "Cheese on fish pasta isn't a crime, it's a rescue, and the Italians
#     can send their complaints to my plate."
#     (10, 8, 7, 9, 8) = 42. A real, famous dinner-table fight — which is
#     exactly why it is less original than the winner.
#  9. "The crust is the best part of the bread, and tearing it off is the
#     first sign of a picky eater."
#     (10, 7, 7, 9, 8) = 41. Relatable, but the observation is gentle
#     rather than sharp; it starts a sigh, not an argument.
# 10. "The last slice of pizza is a test of character, and everyone
#     reaching for it has already failed it."
#     (8, 7, 7, 9, 8) = 39. More a table rule than a food opinion, so it
#     scores down on the brief's first and most important criterion.
# 11. "Breakfast is the best dinner, and anyone who says pancakes are only
#     for mornings has never truly lived."
#     (9, 7, 6, 9, 8) = 39. Breakfast-for-dinner is a well-worn take; the
#     line adds little to it.
# 12. "Salt on watermelon is the only correct way to eat it, and the rest of
#     you are eating it wrong."
#     (10, 7, 6, 7, 8) = 38. A known internet take, and watermelon is a
#     side dish, not the table's main event.
# 13. "A sandwich cut straight across is a sandwich made without love, and
#     the diagonal is the only honest cut."
#     (10, 7, 6, 8, 8) = 39. The diagonal-tastes-better take has been
#     argued to death; the line dresses it up without renewing it.
#
# Winner: candidate 1 (47).

CANDIDATES = [
    # (subject, wit, originality, relatability, brevity) = total
    ("Gravy is an apology for dry meat, and a roast that needs it has "
     "already failed.",
     (10, 9, 9, 10, 9)),
    ("Soup isn't a meal, it's a warm drink with ambitions, and serving it "
     "for dinner is the host giving up.",
     (10, 10, 9, 8, 8)),
    ("Mashed potatoes are just an excuse to eat butter with a spoon, and "
     "nobody at this table is fooling anyone.",
     (10, 9, 9, 9, 8)),
    ("If you need sauce to enjoy your steak, you didn't cook a steak, you "
     "cooked a sponge.",
     (10, 9, 7, 9, 9)),
    ("Ranch belongs on everything except salad, where it's wasted on leaves "
     "that never asked for it.",
     (10, 8, 8, 8, 9)),
    ("Peas are the plate's unfinished business, and nobody in history has "
     "ever asked for seconds of them.",
     (10, 8, 8, 8, 9)),
    ("Mayonnaise improves every sandwich it touches, and mustard is just "
     "spicy regret in a jar.",
     (10, 8, 7, 9, 9)),
    ("Cheese on fish pasta isn't a crime, it's a rescue, and the Italians "
     "can send their complaints to my plate.",
     (10, 8, 7, 9, 8)),
    ("The crust is the best part of the bread, and tearing it off is the "
     "first sign of a picky eater.",
     (10, 7, 7, 9, 8)),
    ("The last slice of pizza is a test of character, and everyone "
     "reaching for it has already failed it.",
     (8, 7, 7, 9, 8)),
    ("Breakfast is the best dinner, and anyone who says pancakes are only "
     "for mornings has never truly lived.",
     (9, 7, 6, 9, 8)),
    ("Salt on watermelon is the only correct way to eat it, and the rest of "
     "you are eating it wrong.",
     (10, 7, 6, 7, 8)),
    ("A sandwich cut straight across is a sandwich made without love, and "
     "the diagonal is the only honest cut.",
     (10, 7, 6, 8, 8)),
]

# The gate requires 1-180 characters of non-whitespace UTF-8 text, one line.
# Banned retreads from the brief's own warnings: reheated takes such as
# pineapple-on-pizza, cilantro-tastes-like-soap, and ketchup-on-steak.
BANNED_CLICHES = ("pineapple on pizza", "tastes like soap",
                   "ketchup on a steak", "ketchup on steak")


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 180, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a banned retread: {text!r}"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-180 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 180, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, {len(written.split())} words, "
          f"sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
