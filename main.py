"""Write one one-line cat joke to /output/entry.txt.

Deterministic, no network, no dependencies beyond the standard library.
The joke was written fresh in this session for make.fun's
"The One-Line Cat Joke That Lands" bounty.
"""

import os

JOKE = (
    "My cat coughed up a hairball on my white rug at 2 a.m., "
    "stared at me like I'd done it, then fell asleep on my pillow."
)

MAX_LENGTH = 200


def main() -> None:
    text = JOKE
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"joke must be 1-{MAX_LENGTH} characters, got {len(text)}"
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, out_path)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
