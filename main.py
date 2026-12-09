#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun one-liner entry.

Writes a single sentence (1-180 chars) to entry.txt in the output dir.
No dependencies, no network.
"""

import os

LINE = (
    "Swirl a spoonful of peanut butter and a soft egg into the simmering "
    "broth with lime, and the packet turns into a rich, creamy bowl that "
    "tastes like it took all afternoon."
)


def main() -> None:
    line = LINE
    # Gate: exactly one sentence, no surrounding whitespace, 1-180 chars.
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 180, f"entry length {len(line)} outside 1-180"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
