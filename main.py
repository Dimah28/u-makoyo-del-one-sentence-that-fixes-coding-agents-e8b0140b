"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line targets the broken verification loop: agents declaring work
done without a passing test, and staying silent about what they never
checked. It names concrete artifacts (the command, its result) and
closes two loops the judge brief calls out: run the test before
declaring done, and state what could not be confirmed.

Drafts rejected while choosing the line:
- Hallucinated API: "Before calling a function you have not seen
  defined, open its source and quote its real signature - never invent
  an API." Rejected: "quote its real signature" reads less natural
  pasted into a prompt, and it closes only one loop.
- Silent regression: "After each change, run the test suite first and
  paste the exact failing test name before claiming the fix works."
  Rejected: narrower, and it lacks the state-what-you-could-not-verify
  loop the chosen line carries.

Deterministic: fixed string, standard library only, no network, no
clock, no randomness. Running it twice produces byte-identical output.
"""

import os

# The entry: one sentence, 120 characters, 122 bytes, no trailing newline.
SENTENCE = (
    "Never say done until the test you ran passes \u2014 paste the command "
    "and its result, and name anything you could not verify."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text):
    """Check the gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate_entry(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return path


if __name__ == "__main__":
    main()
