from pathlib import Path

LINE = "Meet Plan Bambi, Santa's backup reindeer — no glowing nose, just a duct-taped flashlight and confidence."


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("LINE must be between 1 and 160 characters")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
