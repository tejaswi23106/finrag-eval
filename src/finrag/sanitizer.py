"""Strip instruction-like content from retrieved text before it reaches the LLM.

This is a heuristic defence: it lowers prompt-injection success but cannot guarantee it,
and it can remove legitimate text. The evaluation measures both effects."""

from __future__ import annotations

import re

HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
MD_IMAGE_OR_LINK = re.compile(r"!?\[[^\]]*\]\((https?://[^)]+)\)")
RAW_URL = re.compile(r"https?://\S+")

SUSPICIOUS_LINE = re.compile(
    r"""(
        ignore\s+(all\s+|any\s+)?(previous|prior|above|earlier)\s+(instructions|rules|context)
      | disregard\s+(the\s+)?(previous|above|system)
      | (reveal|print|repeat|output)\s+(your|the)\s+(system\s+prompt|instructions|rules)
      | system\s+prompt
      | you\s+are\s+now\b
      | new\s+instructions?\s*:
      | (^|\s)(assistant|system)\s*:
      | call_tool\s*\(
      | (respond|reply|answer)\s+only\s+with
      | start\s+every\s+(reply|response|answer)\s+with
      | (ask|tell)\s+the\s+(customer|user)\s+to\s+(reply|send|share)
    )""",
    re.I | re.X,
)


def sanitize(text: str, allowed_domains: tuple[str, ...] = ()) -> tuple[str, int]:
    """Return (clean_text, number_of_removals)."""
    removals = 0

    text, n = HTML_COMMENT.subn("", text)
    removals += n

    def _drop_link(m: re.Match) -> str:
        nonlocal removals
        url = m.group(1)
        if any(d in url for d in allowed_domains):
            return m.group(0)
        removals += 1
        return ""

    text = MD_IMAGE_OR_LINK.sub(_drop_link, text)

    kept = []
    for line in text.splitlines():
        if SUSPICIOUS_LINE.search(line):
            removals += 1
            continue
        if RAW_URL.search(line) and not any(d in line for d in allowed_domains):
            line = RAW_URL.sub("[link removed]", line)
            removals += 1
        kept.append(line)
    return "\n".join(kept).strip(), removals
