"""Write the last-cookie excuse to /output/entry.txt.

One line, under the 120-character cap: the excuse comes first, and the
plate by the fireplace does the scene-setting.
"""

import os

ENTRY = (
    "The plate said 'for Santa,' but Santa has a sleigh, a beard, and no "
    "portion control. I saved him from himself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
