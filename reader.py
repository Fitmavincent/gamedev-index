"""Render the self-contained HTML snapshot."""

import json
import re
from html import escape
from pathlib import Path


def inline(line):
    out = []
    end = 0
    for m in re.finditer(r"`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*", line):
        out.append(escape(line[end : m.start()]))
        code, label, url, bold = m.groups()
        if code:
            out.append("<code>" + escape(code) + "</code>")
        elif bold:
            out.append("<strong>" + escape(bold) + "</strong>")
        elif url.startswith(("https://", "http://")):
            out.append(
                f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(label)} ↗</a>'
            )
        elif url.endswith("/INDEX.md"):
            out.append(f'<a href="#index">{escape(label)}</a>')
        elif url.endswith(".md"):
            out.append(f'<a href="#{escape(Path(url).stem)}">{escape(label)}</a>')
        else:
            out.append(escape(m[0]))
        end = m.end()
    return "".join(out) + escape(line[end:])


def markup(s):
    parts = []
    for b in re.split(r"(^```[^\n]*\n.*?^```$)", s, flags=re.MULTILINE | re.DOTALL):
        if b.startswith("```"):
            parts.append("<pre>" + escape(b.split("\n", 1)[1][:-4]) + "</pre>")
            continue
        for chunk in b.strip().split("\n\n"):
            if chunk.startswith("## "):
                parts.append("<h3>" + inline(chunk[3:]) + "</h3>")
            elif chunk.startswith(("- ", "1. ")):
                tag = "ol" if chunk[0] == "1" else "ul"
                rows = [re.sub(r"^(?:-|\d+\.) ", "", row) for row in chunk.splitlines()]
                parts.append(
                    f"<{tag}>" + "".join("<li>" + inline(row) + "</li>" for row in rows) + f"</{tag}>"
                )
            elif chunk:
                parts.append("<p>" + inline(chunk) + "</p>")
    return "".join(parts)


def render(template, entries, topics):
    records = []
    for item in entries:
        record = item.copy()
        record["html"] = markup(record.pop("detail"))
        records.append(record)
    payload = json.dumps(records, ensure_ascii=False).replace("<", r"\u003c")
    return template.replace("__TOPICS__", json.dumps(topics)).replace("__DATA__", payload)
