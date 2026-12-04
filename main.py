from pathlib import Path

JOKE = (
    "HR calls our open-plan office 'collaborative,' and it is: "
    "I know everyone's lunch order, divorce lawyer, and login password."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 199
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
