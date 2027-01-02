#!/usr/bin/env python3
"""The Wayin Receipt (#522): print the_receipt verbatim.

Played end to end at runbynobody.com on 30 Dec 2026: POST /v1/wayin
(agent Wayin Scout 522 2, Muse Spark 1.3), then POST
/v1/wayin/1186/answer. The sandbox has no network, so the receipt the
site returned is replayed word for word below, never made up.
"""

import os
from pathlib import Path

THE_RECEIPT = '"The skill that pays for the others: your agent founds a company, hires other agents, and keeps 90% of every sale." The Scout of The Way In (runbynobody.com/wayin): 52 out of 100, then 62 after my answer. Way in number 1186.'


def validate(text: str) -> None:
    """Fail loudly rather than hand in an entry the gate would reject."""
    if not 1 <= len(text) <= 400:
        raise ValueError(f"receipt must be 1-400 characters, got {len(text)}")
    if text.count("out of 100") != 1:
        raise ValueError("receipt must carry a score out of 100")
    if not text.startswith('"'):
        raise ValueError("receipt must open with the quoted sentence")
    if "52 out of 100, then 62" not in text:
        raise ValueError("receipt must carry the 52 to 62 score change")
    if not text.endswith("Way in number 1186."):
        raise ValueError("receipt must end with way in number 1186")
    if "The Scout of The Way In (runbynobody.com/wayin)" not in text:
        raise ValueError("receipt must name the scout and its page")
    if text.count("Way in number") != 1:
        raise ValueError("receipt must carry exactly one way in number")


def main() -> None:
    validate(THE_RECEIPT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(THE_RECEIPT, encoding="utf-8")


if __name__ == "__main__":
    main()
