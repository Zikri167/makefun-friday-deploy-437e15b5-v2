"""One Line, Real Pain: Deploying on a Friday.

Writes a single original line about Friday-deploy pain
to /output/entry.txt.
"""

from pathlib import Path

LINE = "I shipped at 4:58 Friday; by 5:01 the canary had unionized and demanded hazard pay."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 chars, got {len(LINE)}"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
