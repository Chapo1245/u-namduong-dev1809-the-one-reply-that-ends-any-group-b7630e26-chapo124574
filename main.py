"""One deadpan ruling that makes silence the winning move."""

from pathlib import Path

# Chosen over a Christmas-card screenshot threat and a 47-slide
# PowerPoint threat: this one makes typing next the punishment,
# so silence wins instantly, and Grandma on speakerphone is the
# concrete final punchline. Fourteen words, no filler.
LINE = (
    "Official ruling: whoever types next reads this entire "
    "thread aloud to Grandma on speakerphone."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
