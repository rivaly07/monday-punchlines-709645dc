import argparse
from pathlib import Path


ENTRY = """Sunday night I laid out my clothes so Monday would be easy. Monday woke up first and laid out my excuses instead."""

# Keep the submitted text within the gate's size and single-line limits.
assert 1 <= len(ENTRY) <= 200
assert "\n" not in ENTRY and "\r" not in ENTRY


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="/output/entry.txt")
    args = parser.parse_args()

    output_path = Path(args.out)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
