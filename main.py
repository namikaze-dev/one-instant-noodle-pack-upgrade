"""One instant noodle pack, one genius upgrade.

A packet of instant noodles is a blank canvas: hot broth, springy noodles,
and not much else. The single best real-world upgrade is not a pile of
toppings but one move that changes the whole bowl — an egg cracked into the
boiling broth and swirled into silk ribbons, finished with chili crisp.
In seconds the soup turns glossy and rich, the noodles taste like they came
from a ramen bar, and the packet stops tasting like a packet. The line below
is that one upgrade, written out to the entry file when this script runs.
"""

import os

# The upgrade itself: egg-drop silk ribbons plus chili crisp, one sentence.
TEXT = "Crack one egg into the boiling broth, swirl it into silk ribbons, then finish with a spoonful of chili crisp — suddenly it's a ramen bar, not a packet."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
