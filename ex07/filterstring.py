import sys


def filter_words(text: str, size: int) -> list[str]:
    """Return the words of text whose length is greater than size."""
    words = [word for word in text.split(" ") if word]
    return list(filter(lambda word: len(word) > size, words))


def main() -> None:
    """Parse the arguments (a string and an integer) and print the list."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        try:
            size = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        print(filter_words(sys.argv[1], size))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
