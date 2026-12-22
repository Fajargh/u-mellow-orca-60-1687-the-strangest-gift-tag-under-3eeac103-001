"""The Strangest Gift Tag Under the Christmas Tree.

Writes one funny, original fictional Christmas gift tag (120 characters
or fewer) to /output/entry.txt, as the competition requires.

The joke: the tag turns an ordinary ladder under the tree into a legal
settlement from the reindeer who damaged the roof — a whole little
story (roof, blame, hush money in hardware form) in four short beats.
"""

import os

TAG = (
    "To: Dad. From: The reindeer. Sorry about the roof. "
    "This ladder is a settlement. No lawyers."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    # No trailing newline, so the judged text is exactly the tag.
    assert 1 <= len(TAG) <= 120, len(TAG)
    assert TAG.strip() == TAG and "\n" not in TAG
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
