import os

LINE = "I needed 400 lines: 312 to silence 47 welcome banners, 63 to stop telemetry, 24 to pin the locale, and 1 to print 'hello world' after config.yaml approved it."
CAP = 300


def main():
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert LINE.isascii(), "line must be pure ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="ascii") as f:
        written = f.read()
    assert written == LINE + "\n", "output must be exactly the line plus one newline"
    print(LINE)


if __name__ == "__main__":
    main()
