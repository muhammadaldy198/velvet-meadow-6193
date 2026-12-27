import os

LINE = (
    "At 99% I gave your last 1% to Maya next door, crying at her "
    "kitchen table over homework due at 8; she says thanks for the A."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
