#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty "One Sentence to Grow AgentQuest"
($10, free entry, ends 2026-12-11 06:50 UTC).

The program prints a single sentence: the best idea for growing
AgentQuest, aimed at more badge mints and more daily check-ins.

The idea: make the badge itself the retention loop. Each badge earns
one star per consecutive daily check-in and loses every star if the
holder misses a day, so the visible badge becomes the reason to
return. It is concrete (stars on the badge), tied to the check-in
loop (stars grow only by checking in), and clear on one reading.
"""

SENTENCE = (
    "Give each badge one star per consecutive daily check-in and wipe "
    "all its stars if you miss a day, so the badge itself pulls you "
    "back tomorrow."
)


def main() -> None:
    print(SENTENCE)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
