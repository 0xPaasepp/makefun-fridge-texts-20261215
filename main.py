"""The Fridge Texts at 3AM.

Writes one short fridge text message to /output/entry.txt and
prints it to stdout.

The line is written in the fridge's own voice: it opens with the
hour, so the message could only have been sent at 3am, then
reports exactly what it just watched its owner do in its light.
Eating shredded cheese by the handful is a specific, recognisable
late-night habit rather than a generic snack joke, and comparing
the owner to a raccoon with a mortgage lands the laugh while
keeping the fridge dry and observant instead of cute. The final
short plea to be closed gives the appliance its slightly needy
edge and ends the text the way a real message would end.

Revision: after the first test run confirmed the line fits the
160-character gate with room to spare, this summary was tightened
to name the hour, the habit, and the closing plea as the three
beats; the printed line itself is unchanged.
"""

import os

LINE = (
    "3am. you just ate shredded cheese by the handful in my light "
    "like a raccoon with a mortgage. please close me."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
