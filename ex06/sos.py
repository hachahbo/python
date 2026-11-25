import sys


def morse_table() -> dict[str, str]:
    """Return the dictionary that maps characters to Morse code."""
    return {
        " ": "/ ",
        "A": ".- ", "B": "-... ", "C": "-.-. ", "D": "-.. ",
        "E": ". ", "F": "..-. ", "G": "--. ", "H": ".... ",
        "I": ".. ", "J": ".--- ", "K": "-.- ", "L": ".-.. ",
        "M": "-- ", "N": "-. ", "O": "--- ", "P": ".--. ",
        "Q": "--.- ", "R": ".-. ", "S": "... ", "T": "- ",
        "U": "..- ", "V": "...- ", "W": ".-- ", "X": "-..- ",
        "Y": "-.-- ", "Z": "--.. ",
        "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
        "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
        "8": "---.. ", "9": "----. ",
    }


def encode(text: str) -> str:
    """Encode text in Morse code, raising AssertionError if impossible."""
    NESTED_MORSE = morse_table()
    assert all(c.upper() in NESTED_MORSE for c in text), \
        "the arguments are bad"
    return "".join(NESTED_MORSE[c.upper()] for c in text).strip()


def main() -> None:
    """Encode the single argument and print it."""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        print(encode(sys.argv[1]))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
