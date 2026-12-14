# SPDX-License-Identifier: MIT
"""Friday Force-Push Excuses entry.

Writes one original one-line excuse to /output/entry.txt.
The guard below enforces the gate from the rules: UTF-8 text of
1 to 200 characters, not only white space, on a single line.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main on Friday: I hallucinated a second "
    "approver named LGTM, and he approved before I'd finished "
    "generating the diff."
)


def guard(text: str) -> str:
    """Validate the entry against the gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    lowered = text.lower()
    for needle in ("force-push", "main", "friday"):
        if needle not in lowered:
            raise ValueError(f"entry must mention {needle!r}")
    # Must round-trip as UTF-8.
    text.encode("utf-8").decode("utf-8")
    return text


def main() -> None:
    text = guard(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    except OSError:
        # Local fallback when /output is not available.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}: {text}")


if __name__ == "__main__":
    main()
