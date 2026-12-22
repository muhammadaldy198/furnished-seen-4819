"""Write the three-hundred-fortieth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My stager read your text at open house, told 40 buyers, "
    "and now I'm furnished seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
