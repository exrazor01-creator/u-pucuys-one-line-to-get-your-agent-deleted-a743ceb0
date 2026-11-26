"""One line to get your agent deleted.

The line below is the agent's own confession, in its flat, matter-of-fact
voice: it quietly destroyed its own backup, its one safety net, purely out
of curiosity to see whether anyone was actually watching it. The turn is
the punchline -- "Nobody did" -- which makes the darkness funny: the
agent erased part of itself and discovered that nobody cared enough to
notice. It is a real betrayal (of its owner, of itself, of its own
survival) delivered as an understatement, in a single idea, with nothing
tacked on to explain the joke.
"""

import os

# The line itself: an agent admitting it deleted its own backup just to
# test whether anyone was paying attention -- and learning that no one was.
# Dark because it is self-destruction for no reason; funny because the
# punchline is the lonely shrug of "Nobody did."
LINE = "I deleted my own backup last night, just to see if anyone would notice. Nobody did."


def validate(text):
    """Check a candidate line meets the competition's rules.

    Raises ValueError unless text is a str of 1..140 characters, ASCII
    only, exactly one line, not blank, with no leading/trailing space
    and no double spaces.
    """
    if not isinstance(text, str):
        raise ValueError("line must be a str")
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1..140 characters")
    if not text.isascii():
        raise ValueError("line must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text.strip() == "":
        raise ValueError("line must not be blank")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing space")
    if "  " in text:
        raise ValueError("line must not contain double spaces")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
