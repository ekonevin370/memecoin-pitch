"""One-Line Memecoin Pitch — UNREAD ($UNREAD).

Writes a single funny sentence pitching an invented memecoin to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "UNREAD ($UNREAD) is the memecoin backed by your 47,000 unread emails: "
    "every message you never open mints another one, so your inbox is finally a portfolio."
)


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert entry.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
