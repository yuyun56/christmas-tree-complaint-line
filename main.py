"""Write the Christmas tree's complaint to /output/entry.txt.

A tired tree lists its December workload, then twists to the real
grievance: it is the one thrown out in January.
"""

import os

LINE = (
    "I've held your crooked star, 40 ornaments and the cat since "
    "December 1st on half a bowl of water — and somehow I'm still the "
    "one getting thrown out in January."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
