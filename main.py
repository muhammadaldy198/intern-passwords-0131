from pathlib import Path

# Three-word alert, then the parenthetical that makes it worse:
# the outage is not the system, it is who holds the keys.
LINE = "Intern Has Passwords (all of them, apparently)"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    head = LINE.split(" (")[0]
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if not LINE.endswith(")"):
        raise ValueError("reason must close its parenthesis")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
