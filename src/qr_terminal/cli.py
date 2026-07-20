import sys

from qr_terminal.core import text_to_qr


def main() -> None:
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    elif not sys.stdin.isatty():
        text = sys.stdin.read().strip()
    else:
        print("Usage: qr <text>", file=sys.stderr)
        print("       echo 'text' | qr", file=sys.stderr)
        sys.exit(1)

    if not text:
        print("Error: empty input", file=sys.stderr)
        sys.exit(1)

    print(text_to_qr(text))


if __name__ == "__main__":
    main()
