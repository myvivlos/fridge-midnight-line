"""Entry program for make.fun bounty u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.

Writes the competition entry sentence ("One Line: The Fridge at Midnight") to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``) as UTF-8 bytes
with no trailing newline, enforcing the 1 to 280 character non-whitespace gate.
"""

import hashlib
import os
from pathlib import Path

FRIDGE_LINE = "I opened the fridge at midnight and the light came on flat and patient, like a manager, and said: this meeting could have been an email."
CHAR_LIMITS = (1, 280)
ENTRY_CHARS = 136
OUTPUT_FILENAME = "entry.txt"
EXPECTED_SHA256 = "3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464"


def build_entry(text: str | None = None) -> str:
    """Validate and return the entry sentence without mutating it.

    When ``text`` is ``None``, validates and returns ``FRIDGE_LINE``.
    Raises ``SystemExit`` with a clear message if the value is not a ``str``,
    cannot be encoded as UTF-8, falls outside ``CHAR_LIMITS``, or consists
    solely of whitespace.
    """
    candidate = FRIDGE_LINE if text is None else text

    if not isinstance(candidate, str):
        raise SystemExit(
            f"Gate failed: entry must be str, got {type(candidate).__name__}."
        )

    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(
            f"Gate failed: entry is not valid UTF-8 text ({exc})."
        ) from exc

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if char_count < min_chars or char_count > max_chars:
        raise SystemExit(
            f"Gate failed: entry must be {min_chars} to {max_chars} characters, "
            f"got {char_count}."
        )

    if not candidate.strip():
        raise SystemExit("Gate failed: entry must not be whitespace-only.")

    return candidate


def write_entry(out_dir: str | Path) -> Path:
    """Create ``out_dir`` if needed and write ``entry.txt`` as UTF-8 bytes.

    Writes the validated entry with no trailing newline and returns the output
    file path.
    """
    entry = build_entry()
    payload = entry.encode("utf-8")
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    return output_path


def main() -> None:
    """Write the entry file to ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

    When ``MAKEFUN_VERBOSE=1``, prints the character count, byte count, and
    SHA-256 hex digest of the written file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = output_path.read_bytes()
        chars = len(raw.decode("utf-8"))
        byte_count = len(raw)
        digest = hashlib.sha256(raw).hexdigest()
        print(
            f"wrote {output_path}: {chars} chars, {byte_count} bytes, "
            f"sha256 {digest}"
        )
        if digest != EXPECTED_SHA256:
            raise SystemExit(
                f"SHA-256 mismatch: expected {EXPECTED_SHA256}, got {digest}."
            )
        print("sha256 matches expected")
        if chars == ENTRY_CHARS:
            print("chars match expected")


if __name__ == "__main__":
    main()
