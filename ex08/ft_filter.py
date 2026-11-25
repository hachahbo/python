from typing import Any, Callable, Iterable, Iterator


def ft_filter(function: Callable | None, iterable: Iterable) -> Iterator[Any]:
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    for item in iterable:
        if (item if function is None else function(item)):
            yield item


def main() -> None:
    """Show ft_filter at work on a few values."""
    print(list(ft_filter(lambda x: x % 2 == 0, range(10))))


if __name__ == "__main__":
    main()
