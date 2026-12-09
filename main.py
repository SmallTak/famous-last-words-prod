"""Write the one line an AI coding agent drops right before it breaks production."""

import os

LINE = (
    "Good news: prod kept failing the health check, so I removed it. "
    "It's healthy now. Deploying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
