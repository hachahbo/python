import sys


def check_number(args: list[str]) -> None:
    """Print whether the single argument is odd or even.

    Raise AssertionError if there are too many arguments or if the
    argument is not an integer. Do nothing when there is no argument.
    """
    if len(args) > 1:
        raise AssertionError("more than one argument is provided")
    if not args:
        return
    try:
        number = int(args[0])
    except ValueError:
        raise AssertionError("argument is not an integer")
    print("I'm Even." if number % 2 == 0 else "I'm Odd.")


def main() -> None:
    """Read the arguments and handle errors."""
    try:
        check_number(sys.argv[1:])
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
