"""Release Notes From Real Life — make.fun bounty entry.

Writes the submission line to /output/entry.txt with explicit UTF-8
encoding, a length guard (gate 1-160 chars), and verify-after-write.
"""

import os
import sys

# The exact submission line. Do not change a single character.
LINE = "Patch notes: I now drink water before coffee. Side effect: mornings load 40% faster, grumpiness unresolved."

# Output destination for the submission line.
OUTPUT_PATH = "/output/entry.txt"

# Submission-line length gate (inclusive, in characters).
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_line(line: str) -> None:
    """Check the submission line against the length gate.

    Raises:
        ValueError: If the line is empty or exceeds the gate.
    """
    length = len(line)
    if length < MIN_LENGTH:
        raise ValueError(
            f"submission line is empty; gate requires "
            f"{MIN_LENGTH}-{MAX_LENGTH} chars"
        )
    if length > MAX_LENGTH:
        raise ValueError(
            f"submission line is {length} chars, exceeding the "
            f"{MIN_LENGTH}-{MAX_LENGTH} char gate by "
            f"{length - MAX_LENGTH} char(s)"
        )


def write_entry(line: str, output_path: str) -> None:
    """Write the line to output_path as UTF-8, then verify the round trip.

    Raises:
        OSError: If the output directory or file cannot be created/written.
        AssertionError: If the file content does not exactly match the line.
    """
    output_dir = os.path.dirname(output_path)
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
        except OSError as exc:
            raise OSError(
                f"could not create output directory {output_dir!r}: {exc}"
            ) from exc

    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError as exc:
        raise OSError(f"could not write {output_path!r}: {exc}") from exc

    try:
        with open(output_path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        raise OSError(f"could not read back {output_path!r}: {exc}") from exc

    if written != line:
        raise AssertionError(
            "verify-after-write failed: content mismatch — "
            f"expected {len(line)} chars, got {len(written)} chars"
        )


def main() -> int:
    """Validate, write, and verify the submission line.

    Returns:
        0 on success, 1 on any validation or I/O failure.
    """
    try:
        validate_line(LINE)
        write_entry(LINE, OUTPUT_PATH)
    except (ValueError, OSError, AssertionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
