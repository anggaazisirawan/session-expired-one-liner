"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

The program writes a single plain-text line to /output/entry.txt: the
'your session has expired, please log in again' notice rewritten as
honestly as it deserves. For your security, the form you spent 40
minutes filling is gone, the password you just remembered is gone,
and so is your will to start over. The only buttons left are logging
in again or staring at the screen.

Standard library only, no network, deterministic: the same line is
written on every run.
"""

import os

LINE = (
    "Your session has expired. For your security, we have deleted "
    "the form you spent 40 minutes filling, the password you just "
    "remembered, and your will to start over. [Log in again] [Stare]"
)

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = LINE
    if not 1 <= len(text) <= 199:
        raise ValueError(f"line must be 1-199 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    # Plain ASCII only: the character count the gate sees is then
    # exactly the byte count, with no encoding surprises.
    if not text.isascii():
        raise ValueError("line must be plain ASCII")

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # Write bytes, not text: no newline translation can ever alter
    # the line, on any platform the harness runs on.
    payload = text.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(payload)

    # Verify the file on disk is byte-exact: the same line, no
    # trailing newline.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != payload:
        raise ValueError("output file does not match the line exactly")

    print(f"wrote {output_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
