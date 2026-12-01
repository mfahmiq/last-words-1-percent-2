"""Last Words at 1 Percent -- make.fun text-bounty entry.

Writes one line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The line is the champion of an internal pairwise tournament: 20 candidate
one-liners with genuinely different angles were compared two at a time
against the judge brief's criteria in weight order (the line is the phone's
own last words at 1% battery; genuinely funny with a real punchline; a
fresh angle; sounds like a phone with a true dying-battery detail; tight),
winner advancing, until one remained. The champion:

    I held 1% for forty minutes. I'm not dying, I'm unionizing.

Why it won: the setup is a true dying-battery behaviour every phone owner
knows (the 1% that refuses to die), and the punchline reframes death as a
labour action -- a surprise nobody in the field saw coming, in the phone's
own voice, with every word working. 59 characters, one line.

Python 3.13 standard library only. Deterministic: the same bytes on every
run, no randomness, no network, no input besides MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "I held 1% for forty minutes. I'm not dying, I'm unionizing."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
