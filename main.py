"""Entry for "One Instant Noodle Pack, One Genius Upgrade".

A packet of instant noodles is a blank canvas: springy noodles, salty
broth, and not much else, so the trick is not to pile on toppings but to
make one move that changes the whole bowl. This entry picks the egg-drop
move: crack a single egg into the boiling broth and swirl it into silk
ribbons, then finish with a spoonful of chili crisp. In seconds the soup
turns glossy and rich, the noodles taste like they came from a ramen bar
instead of a packet, and the upgrade costs almost nothing and takes
almost no time. The sentence below is that one upgrade, written out to
the entry file when this program runs. The em dash in the middle is the
turning point of the sentence: everything before it is the move, and
everything after it is the payoff — packet becomes ramen bar.

This program validates the entry against the competition gate
(1-180 characters) and writes it to /output/entry.txt.
"""

from pathlib import Path

# The upgrade itself: an egg swirled into silk ribbons, finished with
# chili crisp, turning a packet bowl into a ramen-bar bowl.
ENTRY = "Crack one egg into the boiling broth, swirl it into silk ribbons, then finish with a spoonful of chili crisp — suddenly it's a ramen bar, not a packet."

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; gate requires %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )


def write_entry():
    """Validate the upgrade line and write it to /output/entry.txt."""
    validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(ENTRY), output_path))


if __name__ == "__main__":
    write_entry()
