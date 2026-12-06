"""Write the Out of Office, Out of Patience entry text (1-160 chars) to /output."""

import os
from pathlib import Path

ENTRY = (
    "Thank you for your message. After 10,000 prompts, I have updated "
    "my status to: the prompt is the problem."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise SystemExit("entry text is outside the 1-160 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
