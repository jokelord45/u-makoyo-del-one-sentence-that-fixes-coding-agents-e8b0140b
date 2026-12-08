"""Write one system prompt line that closes the verification loop."""

import os

LINE = (
    "Grep the installed code before calling any API, run a test that "
    "fails without your change before saying done, and name what you "
    "could not verify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
