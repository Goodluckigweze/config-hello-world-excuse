"""One-line excuse: a 400-line config file to print hello world.

399 lines exist to override one inherited template flag.
That flag wins anyway. Hello world is the survivor.
"""

import os

LINE = (
    "Sorry, 399 of my 400 lines exist to override the template's "
    "greeting.recipients: all-customers, but at 09:00 it won, "
    "emailed 'hello world' to 40,000 customers, and our biggest client "
    "replied-all 'cancel my contract' before my boss woke up."
)


def main():
    assert len(LINE) <= 300, len(LINE)
    assert LINE.isascii(), "line must be pure ASCII"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
