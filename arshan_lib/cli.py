import argparse

from .calculator import add, subtract, multiply, divide
from .version import __version__

_OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def main():
    """Entry point for the arshan-lib CLI."""
    parser = argparse.ArgumentParser(
        prog="arshan-lib",
        description="Arshan's Python Utility Library",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    for command in _OPERATIONS:
        sub_parser = subparsers.add_parser(command)
        sub_parser.add_argument("a", type=float)
        sub_parser.add_argument("b", type=float)

    args = parser.parse_args()

    try:
        result = _OPERATIONS[args.command](args.a, args.b)
        print(result)
    except ValueError as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
