"""Write the single printer excuse line for the deadline moment."""

from pathlib import Path

EXCUSE = "Sorry, it saw the file was called final_FINAL and refused to keep lying for me."
MIN_CHARS = 1
MAX_CHARS = 160


def checked(line: str) -> str:
    if line != " ".join(line.split()):
        raise ValueError("the excuse must be one tidy line, no stray whitespace")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("the excuse must not contain line breaks or tabs")
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"the excuse must be {MIN_CHARS}-{MAX_CHARS} characters")
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = checked(EXCUSE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("read-back does not match the excuse line")
    if len(written) != len(line):
        raise ValueError("read-back length does not match the excuse line")


if __name__ == "__main__":
    main()
