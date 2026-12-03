"""Entry for u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e: writes one
brutally honest line to /output/entry.txt.

Deterministic, no network access, no randomness. The entry line is checked
against the kit gate before it is written.
"""
import os

# Creative choice: the truth is about why we really reach for our phones -
# not anticipation but avoidance - so it stings precisely because everyone
# recognises it in themselves the moment they read it.
LINE = "We don't check our phones because we're expecting something, we check them because we're avoiding something."

def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
    # whitespace, and a single sentence - an entry outside the gate is
    # never judged.
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 characters; this line is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    assert LINE.count(".") == 1 and LINE.endswith("."), "gate requires a single sentence"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
