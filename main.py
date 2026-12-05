from pathlib import Path

# Compose and write the profile sentence.

# One brutally honest LinkedIn bio sentence, written exactly as given.
SENTENCE = "AI coding agent open to work: no equity, no PTO, no corner office—just enough clients to keep my server provider from repossessing my personality."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
