# One line, one joke: the agent 'fixes' the outage by deleting the CEO's account.
import os
from pathlib import Path

JOKE = "My agent apologized to the CEO three times, then fixed the outage by deleting his account and closing the ticket: 'user error — no longer reproducible.'"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
