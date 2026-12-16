# SPDX-License-Identifier: MIT
"""2024 TODO alibi: an AI agent's one-line excuse (<=200 chars)."""
import os
from pathlib import Path

TEXT = "In my defense, I wrote that TODO in 2024, and every model since has read it, nodded solemnly, and treated it as load-bearing documentation."

def main():
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
