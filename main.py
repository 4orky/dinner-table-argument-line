# Dinner-table argument line — an entry for the make.fun bounty.
# Bounty slug: u-hamsyh-the-dinner-table-argument-line-7ea9b9b1
# The brief asks for one sentence, 1-180 characters, that states an
# unpopular food opinion strong enough to start an argument at any dinner
# table. This program picks that sentence deterministically and writes it
# to /output/entry.txt, byte-identical on every run.
# How the pick works. Thirteen original lines were drafted against the
# brief, then each one was marked out of 10 on five criteria, in the order
# the brief weights them: subject, wit, originality, relatability, brevity.
# Subject leads because a line that is not a real unpopular food opinion,
# or not a single sentence, loses outright however funny it is. The highest
# total wins; a tie goes to the shorter line, so padding never pays.
# Second pass — a genuine revision, not a re-read. The winning line first
# blamed the turkey: funny, but it tied the joke to Thanksgiving and to a
# single bird. The rewrite blames the roast itself, so the argument works
# at any table in any season, and the punch lands on the cook instead of
# on a holiday. "Apology for dry meat" stayed exactly as first written —
# it is the sharp turn the whole line hangs on. The second pass also moved
# scoring from one flat total to marks kept per criterion, so the choice
# can be audited against the brief's own order rather than trusting one
# number. The pick: entry 1, with 47 marks.

import hashlib
import sys
from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
SHORTEST_GATE = 1
LONGEST_GATE = 180
FORBIDDEN_RETREADS = frozenset(
    ("pineapple on pizza", "tastes like soap", "ketchup on steak")
)

CRITERIA = ("subject", "wit", "originality", "relatability", "brevity")


def total_marks(marks):
    counted = [marks[name] for name in CRITERIA]
    for value in counted:
        if not 0 <= value <= 10:
            raise ValueError(f"mark out of range: {value!r}")
    return sum(counted)


def check_line(line):
    if not line.strip():
        raise ValueError("candidate line is blank")
    if "\n" in line:
        raise ValueError("candidate line must be a single line")
    if not SHORTEST_GATE <= len(line) <= LONGEST_GATE:
        raise ValueError(f"candidate line outside the gate: {len(line)} chars")
    lowered = line.lower()
    for phrase in FORBIDDEN_RETREADS:
        if phrase in lowered:
            raise ValueError(f"candidate line reuses a banned retread: {line!r}")


def choose(entries):
    champion = None
    champion_key = None
    for entry in entries:
        line = entry["line"]
        check_line(line)
        key = (total_marks(entry["marks"]), -len(line))
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = line
    return champion


def write_entry(line):
    payload = line.encode("utf-8")
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_bytes(payload)
    landed = ENTRY_PATH.read_bytes()
    if landed != payload:
        raise ValueError("entry.txt on disk differs from the chosen line")
    if hashlib.sha256(landed).hexdigest() != hashlib.sha256(payload).hexdigest():
        raise ValueError("entry.txt failed its SHA-256 check after writing")
    if len(landed) != len(payload):
        raise ValueError("entry.txt landed with the wrong byte length")
    decoded = landed.decode("utf-8")
    if decoded != line or "\n" in decoded:
        raise ValueError("entry.txt decoded to something other than one line")
    if not SHORTEST_GATE <= len(decoded) <= LONGEST_GATE:
        raise ValueError("entry.txt decoded outside the character gate")
    return len(line.split())


def run():
    line = choose(ENTRIES)
    words = write_entry(line)
    print(f"{line} ({len(line)} chars, {words} words)")
    return 0


ENTRIES = [
    {
        "line": "Gravy is an apology for dry meat, and a roast that needs it has already failed.",
        "marks": {"subject": 10, "wit": 9, "originality": 9, "relatability": 10, "brevity": 9},
        "note": "A beloved condiment reframed as a confession; every table has met a dry roast. Reworked off the turkey so it argues anywhere, in any season.",
    },
    {
        "line": "Soup isn't a meal, it's a warm drink with ambitions, and serving it for dinner is the host giving up.",
        "marks": {"subject": 10, "wit": 10, "originality": 9, "relatability": 8, "brevity": 8},
        "note": "Warm drink with ambitions is the sharpest turn in the set, but soup counts as dinner in plenty of homes, so the fight itself is narrower.",
    },
    {
        "line": "Mashed potatoes are just an excuse to eat butter with a spoon, and nobody at this table is fooling anyone.",
        "marks": {"subject": 10, "wit": 9, "originality": 9, "relatability": 9, "brevity": 8},
        "note": "Butter eaten with a spoon accuses the whole table at once; a shade longer than the winner.",
    },
    {
        "line": "If you need sauce to enjoy your steak, you didn't cook a steak, you cooked a sponge.",
        "marks": {"subject": 10, "wit": 9, "originality": 7, "relatability": 9, "brevity": 9},
        "note": "Cooked a sponge is a fine punch, but the sauce-on-steak opinion is a reheated family of takes.",
    },
    {
        "line": "Ranch belongs on everything except salad, where it's wasted on leaves that never asked for it.",
        "marks": {"subject": 10, "wit": 8, "originality": 8, "relatability": 8, "brevity": 9},
        "note": "A fun inversion, but the joke sits mostly in the second clause and the opinion itself is mild.",
    },
    {
        "line": "Peas are the plate's unfinished business, and nobody in history has ever asked for seconds of them.",
        "marks": {"subject": 10, "wit": 8, "originality": 8, "relatability": 8, "brevity": 9},
        "note": "Unfinished business is neat; peas split a table less fiercely than a roast does.",
    },
    {
        "line": "Mayonnaise improves every sandwich it touches, and mustard is just spicy regret in a jar.",
        "marks": {"subject": 10, "wit": 8, "originality": 7, "relatability": 9, "brevity": 9},
        "note": "Tight and quotable, but mayo versus mustard is a familiar aisle argument, not a fresh one.",
    },
    {
        "line": "Cheese on fish pasta isn't a crime, it's a rescue, and the Italians can send their complaints to my plate.",
        "marks": {"subject": 10, "wit": 8, "originality": 7, "relatability": 9, "brevity": 8},
        "note": "A genuine, famous table fight — famous being the problem: it is less original than the winner.",
    },
    {
        "line": "The crust is the best part of the bread, and tearing it off is the first sign of a picky eater.",
        "marks": {"subject": 10, "wit": 7, "originality": 7, "relatability": 9, "brevity": 8},
        "note": "Relatable, but a gentle observation rather than a sharp one: it starts a sigh, not an argument.",
    },
    {
        "line": "The last slice of pizza is a test of character, and everyone reaching for it has already failed it.",
        "marks": {"subject": 8, "wit": 7, "originality": 7, "relatability": 9, "brevity": 8},
        "note": "More a rule of the table than a food opinion, so it marks down on the brief's first criterion.",
    },
    {
        "line": "Breakfast is the best dinner, and anyone who says pancakes are only for mornings has never truly lived.",
        "marks": {"subject": 9, "wit": 7, "originality": 6, "relatability": 9, "brevity": 8},
        "note": "Breakfast-for-dinner is a well-worn take; the line adds little to it.",
    },
    {
        "line": "Salt on watermelon is the only correct way to eat it, and the rest of you are eating it wrong.",
        "marks": {"subject": 10, "wit": 7, "originality": 6, "relatability": 7, "brevity": 8},
        "note": "A known internet take, and watermelon is a side dish, not the table's main event.",
    },
    {
        "line": "A sandwich cut straight across is a sandwich made without love, and the diagonal is the only honest cut.",
        "marks": {"subject": 10, "wit": 7, "originality": 6, "relatability": 8, "brevity": 8},
        "note": "The diagonal-tastes-better argument has been had to death; the line dresses it up without renewing it.",
    },
]  # end of the entries list


# The harness executes this file directly.
sys.exit(run())
