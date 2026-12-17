"""Write the competition entry to /output/entry.txt.

Entry: 114 characters (excluding the trailing newline), 19 words.
Gate: 1-180 characters; task limit: under 25 words.
"""

import os

ENTRY = (
    "Boss, I overslept so hard my alarm filed a missing-person "
    "report; I'm awake, dressed, and bringing coffee as bail."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
