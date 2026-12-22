"""Make.fun entry: The ultimate excuse for wearing pajamas all day."""

from pathlib import Path

LINE = "I'm not wearing pajamas all day—I'm legally classified as a horizontal stakeholder in my bed's thermal ecosystem."


def get_output_path() -> Path:
    """Return the output path for the entry file."""
    return Path("/output/entry.txt")


def main() -> None:
    # Twist: We reframe lazy lounging in pajamas as corporate governance and environmental engineering.
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
