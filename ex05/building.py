import string
import sys


def count_chars(text: str) -> None:
    """Print the number of characters of each kind found in text."""
    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    punctuation = sum(c in string.punctuation for c in text)
    spaces = sum(c.isspace() for c in text)
    digits = sum(c.isdigit() for c in text)
    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main() -> None:
    """Read the text from argv (or stdin) and count its characters."""
    args = sys.argv[1:]
    try:
        assert len(args) <= 1, "more than one argument is provided"
        if args and args[0]:
            text = args[0]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()
        count_chars(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
