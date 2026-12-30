"""Write a short reply to a father's New Year letter."""

from pathlib import Path

COMMENT = (
    "Dad, thank you for not just wishing me Happy New Year, but writing "
    "what you hope for me, what you're proud of, and what still worries "
    "you. I'll carry every word into this year. Stay healthy, live long "
    "— your letter is my real New Year gift."
)


def output_path() -> Path:
    """Prefer the harness output directory, with a local fallback."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(COMMENT + "\n", encoding="utf-8")
    print(COMMENT)


if __name__ == "__main__":
    main()
