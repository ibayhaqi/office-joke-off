"""Entry program for The One-Sentence Office Joke-Off.

This module holds the submitted one-sentence office joke and writes it
to the scorer's entry file. The joke is the tightened fridge version:
the padded word from the earlier draft is gone, so the punch lands
with fewer words while keeping the same final turn.

Running the module validates the joke first. Only a joke that passes
every guard below is written to disk, which keeps a malformed edit
from silently replacing a good entry.
"""

import os
import sys


# The counted entry. One sentence, under two hundred characters.
JOKE = (
    "The office fridge has a cleaning rota, a sign-up sheet, "
    "and one container so old it has direct reports."
)

# The scorer reads entry.txt from this directory. The environment
# variable lets the harness point the program at its own output
# folder without changing the code.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
ENTRY_NAME = "entry.txt"


def validate_joke(text):
    """Check that ``text`` is a well-formed single-sentence entry.

    Raises ValueError with a short reason when a rule is broken.
    Returns the text unchanged when every rule passes, so callers
    can validate and use the result in one step.
    """
    if not text or not text.strip():
        raise ValueError("joke must not be empty or whitespace only")
    if text != text.strip():
        raise ValueError(
            "joke must not have leading or trailing whitespace; "
            "trim the text before submitting"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must fit on a single line, without line breaks")
    if "  " in text:
        raise ValueError("joke must use single spaces between words")
    if "?" in text or "!" in text:
        raise ValueError(
            "joke must be one plain sentence; question and "
            "exclamation marks break the one-sentence shape"
        )
    if len(text) >= 200:
        raise ValueError(
            f"joke must stay under 200 characters, got {len(text)}"
        )
    if not text.endswith("."):
        raise ValueError("joke must end with a full stop")
    if text.count(".") != 1:
        raise ValueError(
            "joke must be exactly one sentence with a single full stop"
        )
    if not text[0].isupper():
        raise ValueError("joke must start with a capital letter")
    lowered = text.lower()
    if "fridge" not in lowered:
        raise ValueError("joke must mention the fridge")
    if "direct reports" not in lowered:
        raise ValueError("joke must keep the direct reports turn")
    if " now " in lowered:
        raise ValueError("tightened joke must not use the padded word now")
    return text


def write_entry(text, output_dir=OUTPUT_DIR):
    """Write ``text`` plus a trailing newline to the entry file.

    Creates the output directory when it does not exist yet and
    makes the file readable by everyone, matching what the scorer
    expects to find on disk.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    """Validate the joke, write the entry file, and print the joke."""
    joke = validate_joke(JOKE)
    write_entry(joke)
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
