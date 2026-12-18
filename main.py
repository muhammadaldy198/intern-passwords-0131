from pathlib import Path

# Three-word alert, then the parenthetical that makes it worse:
# the backup exists, it is just a screenshot of the error page.
LINE = "Backup Was Screenshot (of the error page)"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    head = LINE.split(" (")[0]
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if "Screenshot" not in LINE or "error page" not in LINE:
        raise ValueError("the fake backup is the joke")
    if not LINE.endswith(")"):
        raise ValueError("reason must close its parenthesis")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
