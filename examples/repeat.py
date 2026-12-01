import sys

from project_example import repeat


def main(args: list[str]) -> int:
    if len(args) != 2:
        print("Usage: repeat <value> <count>", file=sys.stderr)
        return 1
    try:
        count = int(args[1])
    except ValueError:
        print("Error: count must be an integer", file=sys.stderr)
        return 1
    try:
        result = repeat(args[0], count)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
