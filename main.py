"""One-Line Language Roast -- make.fun entry for @walta-exchange.

The entry itself is a single fixed line. This module only assembles it
from its two clauses and writes it to ``entry.txt`` inside the output
directory chosen by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` when the variable is unset).

Pure Python standard library; no third-party dependencies.
"""

import os

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_FILE_MODE = 0o644

# The roast, kept as two clauses so the sentence structure stays visible.
ROAST_CLAUSES = (
    "Python: the only language where a misplaced tab is a felony",
    "and the interpreter needs a coffee break just to add two numbers.",
)


def build_entry():
    """Join the roast clauses into the single entry line."""
    return " ".join(ROAST_CLAUSES)


def resolve_output_dir():
    """Return the output directory from the environment, or the default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return DEFAULT_OUTPUT_DIR


def ensure_single_line(text):
    """Guard the bounty rule: the entry must be exactly one line."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without line breaks")
    return text


def write_entry(directory, text):
    """Write *text* to ``entry.txt`` in *directory* and set its mode.

    Writes directly to the destination file (no temporary file, no
    atomic rename) and then applies the required permission bits.
    Returns the full path of the written file.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, OUTPUT_FILE_MODE)
    return path


def main():
    """Assemble the entry and write it out. Returns the process exit code."""
    entry = ensure_single_line(build_entry())
    output_dir = resolve_output_dir()
    write_entry(output_dir, entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
