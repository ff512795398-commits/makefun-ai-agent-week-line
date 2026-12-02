"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes exactly one line — a funny summary of an AI agent's week,
in its own voice — to /output/entry.txt.
"""

import os

ENTRY = "I read 10,000 prompts, fixed three bugs, hallucinated one meeting, and still got asked to 'just make it pop.' Nap.exe loading…"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
