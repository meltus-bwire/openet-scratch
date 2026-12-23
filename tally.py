import sys


def count(path):
    with open(path) as f:
        return sum(1 for _ in f)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: tally.py <notes-file>", file=sys.stderr)
        sys.exit(2)
    try:
        print(count(sys.argv[1]))
    except (OSError, UnicodeDecodeError) as e:
        print(f"tally.py: {e}", file=sys.stderr)
        sys.exit(1)
