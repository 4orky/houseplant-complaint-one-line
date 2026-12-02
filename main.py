"""A thirsty houseplant's complaint, one line.

Fourteen texts were drafted by hand for a houseplant that has had no water
for a week and finally texts its owner, each judged on the five measures the
brief lists first to last: true to the moment, funny, in the plant's own
voice, tight, and fresh. The marks run 0 to 10 and are added up; the best
total wins, a tie goes to the shorter line, and an earlier line wins a tie
on length too. The winning line is hashed before it is written anywhere, so
a stray edit to the text can never reach the entry file unnoticed.

The winner works because the joke needs the plant to be a plant: only a
plant trades oxygen for water. And it needs the owner caught in a specific,
recognizable hypocrisy -- feeding a sourdough starter every day while the
thing that makes the air goes thirsty -- rather than a generic "you forgot
me". The punch lands on the last word, and the plant keeps doing its job
while dying, which is the whole complaint in the word "still"."""

import pathlib
from hashlib import sha256

WINNING_HASH = "a24f39b24de9a9d2e003450a7c5a6bc0a7109dc5087bba1b55eb2082ec35a907"
OUT_FILE = pathlib.Path("/output/entry.txt")

# Lines the genre has already worn out; any draft containing one is out.
STOCK_MOVES = ("fake plant", "dropped three leaves", "distress signal",
               "cactus sent condolences", "still here, mostly", "day seven")

# The lineup: the line itself, then its five marks in the brief's order.
# The first line below is the winner at 47; the rest trail it on purpose.
LINEUP = [
    ("You feed your sourdough starter every day. I still make your oxygen. One of us is slacking.", 10, 9, 10, 9, 9),
    ("You keep me alive for the aesthetic. I keep you alive for the oxygen. One of us is slacking.", 10, 9, 10, 9, 8),
    ("I have stopped making oxygen out of spite. Enjoy the carbon dioxide.", 10, 9, 9, 10, 8),
    ("You water your sourdough starter every day. I make your oxygen. Do the math.", 10, 8, 9, 10, 9),
    ("Per my last email: I am dying. This is my seventh follow-up, and my leaves have started CC'ing the fern.", 10, 9, 9, 8, 9),
    ("Every leaf voted: water us, or we drop \u2014 and the Wi-Fi password goes with us.", 10, 8, 9, 9, 9),
    ("You bought me to clean your air. I am now interviewing other apartments.", 10, 8, 9, 9, 9),
    ("Water me, or I start a podcast about you. Episode one: the week you forgot I was alive.", 10, 9, 8, 8, 9),
    ("Your houseplants have unionized. I am the rep. Our demand is water, and our patience is compost.", 10, 8, 9, 9, 8),
    ("I am not asking for much. One glass. The same glass you give your hangovers every Sunday.", 10, 8, 9, 9, 7),
    ("My soil has the texture of instant coffee. I am one missed watering from becoming a Halloween decoration.", 10, 8, 9, 8, 8),
    ("You talk to me when guests are here. Talk to the tap sometime. We are both waiting.", 10, 7, 9, 9, 8),
    ("I drank the condensation off the window this morning. It tasted like betrayal and dust.", 10, 7, 9, 9, 8),
    ("You remember the Wi-Fi password but not me. I am literally the reason you can breathe in here.", 10, 7, 9, 8, 7)]


def _check_line(text, marks):
    """Throw out a draft that breaks the gate or leans on a stock move."""
    if text.strip() == "":
        raise ValueError("a draft came out blank")
    if len(text.splitlines()) != 1:
        raise ValueError("a draft must stay on one line")
    words = text.split()
    if len(words) < 1 or len(words) > 20:
        raise ValueError("a draft runs %d words; the gate allows 1-20" % len(words))
    folded = text.lower()
    for move in STOCK_MOVES:
        if move in folded:
            raise ValueError("a draft leans on a stock move: %r" % move)
    for mark in marks:
        if mark < 0 or mark > 10:
            raise ValueError("a mark sits outside 0-10: %r" % (mark,))


def _pick(lineup):
    """Vet the whole lineup, then hand back the winning line."""
    vetted = []
    for slot, (text, *marks) in enumerate(lineup):
        _check_line(text, marks)
        vetted.append(((sum(marks), -len(text.split()), -slot), text))
    if not vetted:
        raise ValueError("the lineup is empty; there is nothing to pick")
    return max(vetted, key=lambda pair: pair[0])[1]


def _digest(text):
    """SHA-256 of a line, as one hex string."""
    return sha256(text.encode("utf-8")).hexdigest()


def _write(text):
    """Publish a line to the entry file, then prove it landed intact."""
    if _digest(text) != WINNING_HASH:
        raise ValueError("the chosen line no longer matches its recorded hash")
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    OUT_FILE.chmod(0o644)
    stored = OUT_FILE.read_text(encoding="utf-8")
    if text != stored:
        raise ValueError("the entry file holds something other than the chosen line")
    if _digest(stored) != WINNING_HASH:
        raise ValueError("the entry file fails its hash check")


def launch():
    """Pick the winner, write it out, and print it."""
    winner = _pick(LINEUP)
    _write(winner)
    print(winner)


if __name__ == "__main__":
    launch()
