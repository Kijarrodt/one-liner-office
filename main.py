"""One office joke, printed to the terminal and filed away.

The entry is a single sentence about a meeting whose only result is
another meeting. The wording never changes: there is no clock, no
dice roll, no network call and no user input anywhere in here, so
every run produces exactly the same line.
"""

import os
from pathlib import Path

# The bounty gate for the entry: a single line, 1 to 280 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


class MeetingJoke:
    """The joke, kept as three beats that each make sense on their own."""

    setup = "We held a 30-minute meeting about why our meetings run long."
    twist = "It lasted 90 minutes."
    punch = "The only action item was to book another meeting."

    def as_line(self):
        """Stitch the three beats together into the shipped one-liner."""
        return " ".join((self.setup, self.twist, self.punch))


def drop_folder():
    """Decide where entry.txt lands.

    An operator may point the entry somewhere else by setting
    ONE_LINER_OUTPUT_DIR; otherwise the bounty harness folder
    /output is used, created on the spot when it is missing.
    """
    override = os.environ.get("ONE_LINER_OUTPUT_DIR", "").strip()
    chosen = Path(override) if override else Path("/output")
    chosen.mkdir(parents=True, exist_ok=True)
    return chosen


def file_the_line(folder, line):
    """Store the one-liner as the only line of entry.txt, then say so."""
    target = folder.joinpath("entry.txt")
    target.write_text(line + "\n", encoding="utf-8")
    return target


def run():
    """Build the joke, file it, print it, and report where it went."""
    joke = MeetingJoke()
    line = joke.as_line()
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError("one-liner is outside the 1-280 character gate")
    saved_at = file_the_line(drop_folder(), line)
    print(line)
    print(f"Saved to {saved_at}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
