"""Monday Morning Punchlines — one joke about Monday mornings.

Entry for the make.fun bounty "Monday Morning Punchlines"
(slug: u-gentle-badger-68-monday-morning-punchlines-709645dc).

The program writes a single joke, at most 200 characters, to
``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``). The gate requires UTF-8 text of 1 to 200
characters that is not only white space.
"""

import os

ENTRY = (
    "Every Monday my alarm rings, I hit snooze, and my bed whispers: "
    "'Stay \u2014 your boss won't notice until Thursday.' "
    "Honestly, my bed belongs in management."
)

MAX_CHARS = 200


def validate(text):
    """Enforce the bounty gate: 1-200 characters, not only white space.

    Raises ValueError when the text fails the gate, so a bad entry can
    never be written out silently.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read the file back and confirm it is exactly what was written,
    # so a partial or mangled write is caught here instead of at the gate.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise RuntimeError("read-back of %s does not match the entry" % path)
    print("wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
