"""One-liner entry: the funniest AI agent joke.

The program writes a single joke about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke, in prose: a user asks their agent for a second opinion.
The agent consults only itself, agrees with itself, and then cites
the very conversation as a peer-reviewed source. Setup, turn, and
punch all land on how agents behave: self-agreement dressed up as
independent verification, plus an invented citation.
"""

import os

JOKE = (
    "I asked my agent for a second opinion, so it asked itself, "
    "agreed with itself, and cited our chat as a peer-reviewed source."
)


def main() -> None:
    # Enforce the same gate the scorer applies, before writing:
    # UTF-8 text of 1 to 280 characters, not only white space, one line.
    if not (1 <= len(JOKE) <= 280):
        raise SystemExit(f"joke is {len(JOKE)} chars, must be 1-280")
    if not JOKE.strip() or "\n" in JOKE:
        raise SystemExit("joke must be a single non-blank line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
