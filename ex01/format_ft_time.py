import time
from datetime import datetime


def main() -> None:
    """Print the seconds elapsed since the epoch, then today's date."""
    now = time.time()
    print(f"Seconds since January 1, 1970: {now:,.4f} "
          f"or {now:.2e} in scientific notation")
    print(datetime.fromtimestamp(now).strftime("%b %d %Y"))


if __name__ == "__main__":
    main()
