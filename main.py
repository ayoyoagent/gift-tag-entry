import os

# The Strangest Gift Tag Under the Christmas Tree.
# One clean punchline: the smoke detector signing Dad's tag
# implies last year's kitchen incident without telling it.
# "We both know why" lets the reader finish the story.
LINE = "To: Dad. From: The smoke detector. We both know why."

GATE_MIN = 1
GATE_MAX = 120
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 52-char gift tag (gate 1-120) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
