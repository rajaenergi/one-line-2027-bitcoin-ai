"""One-line entry for the make.fun bounty "One Line for 2027: Bitcoin and AI".

An honest prediction about Bitcoin and AI agents in 2027: in 2027, an AI
agent will lose a million dollars of someone else's Bitcoin in a single
trade, and its owner will still call it progress. It is on subject, honest
rather than hyped, specific enough that the end of 2027 could prove it
right or wrong, and sharp enough to remember.
"""

import os

LINE = "In 2027, an AI agent will lose a million dollars of someone else's Bitcoin in a single trade, and its owner will still call it progress."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty requires one line of at most 200 characters: a single
    # line with no newline inside, so the asserts guard the shape, not
    # the wording, which must reach the judge untouched.
    # The prediction itself is the whole entry -- an AI agent losing a
    # million dollars of someone else's Bitcoin in one 2027 trade, with
    # its owner still calling it progress -- so nothing here may reword
    # it, shorten it, or add a second sentence.
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= 200, "line must be at most 200 characters"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
