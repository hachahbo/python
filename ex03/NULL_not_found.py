from typing import Any


def NULL_not_found(object: Any) -> int:
    """Print the label, value and type of a null-like value.

    Return 0 if the value is recognised, 1 otherwise.
    """
    kind = type(object)
    if object is None:
        label = "Nothing"
    elif kind is float and object != object:
        label = "Cheese"
    elif kind is int and object == 0:
        label = "Zero"
    elif kind is str and object == "":
        label = "Empty"
    elif kind is bool and object is False:
        label = "Fake"
    else:
        print("Type not Found")
        return 1
    value = f"{object} " if str(object) else ""
    print(f"{label}: {value}{kind}")
    return 0


def main() -> None:
    """Running this file alone does nothing."""


if __name__ == "__main__":
    main()
