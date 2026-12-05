from pathlib import Path

# Keep the plan to one checkable line: exact spend, price, volume, and fallback.

ENTRY = "Day1: $25=$8 tape/labels+$7 bulbs/fuses+$10 flyers. Test/untangle/hang customers' own porch lights, ground-level, $45/porch×2/day×6 days=12=$540 gross, $515 net. If <2 book day1, pivot to $15 strand test/label visits."


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output_dir = Path(__file__).resolve().parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
