"""Entry for the make.fun bounty Houseplant's One-Line Complaint.

Writes the chosen one-line text message to the output directory.
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "Day 7, still no water, so I named Kevin the cactus my next of kin "
    "and told him exactly how this happened."
)


def main():
    # Gate self-check: one line, 100-125 chars (no gate stated in brief).
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 100 <= len(ENTRY) <= 125, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back verify: grader must see exactly the chosen line.
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "output differs from entry"
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
