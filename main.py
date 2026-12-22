import os

# Winner style: short, one clean punchline, story implied.
# The smoke detector signing Dad's tag says everything about
# last year's kitchen incident; "we both know why" lets the
# reader finish the story, which is funnier than telling it.
LINE = "To: Dad. From: The smoke detector. We both know why."

GATE_MAX = 120


def main():
    """Write the gift tag (53 chars, gate 1-120) for the grader."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
