"""Last Cookie Excuse: writes one excuse line (<=120 chars) to /output/entry.txt."""

import os

# Revised so the eating is explicit (excuse first), keeping the
# escalating survivor list and the punchline on the final word.
LINE = (
    "It had survived three relatives, two dogs and a power cut, "
    "so I ate it before it died of old age."
)


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
