"""Read Markdown directly. Build an offline reader or check for upstream changes."""

import argparse
import json
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

BASE = Path(__file__).resolve().parent
WATCH = json.loads((BASE / "watch.json").read_text())
TOPICS = {
    "2d-pixel": "2D pixel art",
    "2d": "2D maps and kits",
    "2.5d": "2.5D interaction and depth",
    "3d": "3D assets, animation and worlds",
    "rendering": "Rendering, shaders and VFX",
    "gameplay": "Gameplay and architecture",
    "ui": "UI and accessibility",
    "audio": "Audio and music",
    "agents": "Agent retrieval and upkeep",
}
KINDS = ["Workflow", "Architecture", "Prompt", "Test", "Reading", "Guide", "Resource"]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def slug(s):
    return re.sub("[^a-z0-9]+", "-", norm(s)).strip("-")


def note(path):
    raw = path.read_text(encoding="utf-8")
    header, body = raw.removeprefix("---\n").split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in header.splitlines())
    if set(meta) != {"kind", "status", "checked", "days", "tech", "tags"}:
        raise ValueError(f"Check metadata in {path}")
    if meta["kind"] not in KINDS[:-1] or not body.startswith("# ") or int(meta["days"]) <= 0:
        raise ValueError(f"Invalid kind, heading or review interval in {path}")
    title, summary, detail = body.strip().split("\n\n", 2)
    prompt = ""
    if meta["kind"] == "Prompt":
        (prompt,) = re.findall(r"^```text\n(.*?)\n```$", detail, re.MULTILINE | re.DOTALL)
    return dict(
        id=path.stem,
        title=title[2:],
        summary=summary,
        prompt=prompt,
        markdown=body.strip(),
        detail=detail,
        path=str(path.relative_to(BASE)),
        **meta,
    )


def resources(path):
    raw = path.read_text(encoding="utf-8")
    sources = dict(re.findall(r"^\[([\w-]+)\]: (https?://\S+)$", raw, re.MULTILINE))
    group = ""
    for no, line in enumerate(raw.splitlines(), 1):
        if line.startswith("## "):
            group = line[3:]
        if not line.startswith("|") or line.startswith(("| Resource |", "| ---")):
            continue
        location = f"{path.relative_to(BASE)}:{no}"
        link, tech, summary, check, code, checked, via = map(str.strip, line.strip("|").split("|"))
        match = re.fullmatch(r"\[(.+?)\]\((https?://[^)]+)\)", link)
        if not match or not group or not re.fullmatch(r"\d{3}|-", code):
            raise ValueError(f"Invalid resource at {location}")
        title, url = match.groups()
        source = "" if via == "-" else f" · [Discovery source]({sources[via.strip('[]')]})"
        detail = (
            f"## Before use\n\n{check}\n\n[Open {title}]({url})\n\n"
            f"## Source\n\n{group}{source}\n\nHTTP {code} on {checked}. Verify the file and terms."
        )
        yield {
            "id": slug(title),
            "title": title,
            "path": location,
            "kind": "Resource",
            "tech": tech,
            "status": "Lead",
            "checked": checked,
            "days": "90",
            "tags": group,
            "summary": summary,
            "url": url,
            "detail": detail,
            "prompt": "",
            "markdown": f"# {title}\n\n{summary}\n\n{detail}",
        }


def load():
    data = {}
    for path in sorted((BASE / "topics").glob("*/*.md")):
        topic = path.parent.name
        if topic not in TOPICS:
            raise ValueError(f"Add {topic} to TOPICS")
        for item in resources(path) if path.name == "resources.md" else [note(path)]:
            uid = item["id"]
            if not uid or uid != slug(uid) or uid in data or uid == "index":
                raise ValueError(f"Duplicate or invalid ID {uid} in {path}")
            item["topic"] = topic
            item["tech"] = [] if item["tech"] == "-" else [t.strip() for t in item["tech"].split(",")]
            item["due"] = str(date.fromisoformat(item["checked"]) + timedelta(days=int(item.pop("days"))))
            detail = item["detail"].split("## Source")[0] if "url" in item else item["detail"]
            item["search"] = re.sub(r"\]\([^)]+\)", "]", detail)
            data[uid] = item
    return dict(
        sorted(
            data.items(),
            key=lambda pair: (list(TOPICS).index(pair[1]["topic"]), KINDS.index(pair[1]["kind"])),
        )
    )


def words(text):
    text = norm(text).replace("a*", "astar").replace("three.js", "threejs")
    return set(re.findall(r"\w+(?:\.\w+)*", text))


def search(items, query):
    terms = words(query) - {
        "a",
        "an",
        "the",
        "to",
        "how",
        "for",
        "in",
        "i",
        "of",
        "and",
        "my",
        "is",
        "on",
        "with",
    }
    if not terms:
        return [] if query.strip() else list(items)
    if norm(query.strip()) in TOPICS:
        return [item for item in items if item["topic"] == norm(query.strip())]

    def score(item):
        fields = [
            (item["id"], 12),
            (item["title"], 9),
            (" ".join(item["tech"]), 8),
            (item["tags"], 6),
            (item["summary"], 8 if "url" in item else 4),
            (item["topic"], 4),
            (item["kind"], 3),
            (item["search"], 1),
        ]
        tokens = [(words(value), weight) for value, weight in fields]

        def weight(term):
            return max(
                (
                    w if term in ts else 1
                    for ts, w in tokens
                    if term in ts or (len(term) >= 3 and any(term in t for t in ts))
                ),
                default=0,
            )

        phrase = norm(query.strip())
        bonus = 8 if len(terms) > 1 and any(phrase in norm(item[k]) for k in ("title", "tags")) else 0
        return bonus + sum(10 + w for term in terms if (w := weight(term)))

    ranked = [(score(item), item) for item in items]
    return [item for n, item in sorted(ranked, key=lambda pair: -pair[0]) if n]


def indexes(data):
    topics = [
        "# Game development by topic",
        "",
        'Choose one note or search `python3 kb.py find "task"`. See also [by technology](TECH.md).',
        "",
        "| Topic | Notes | Resources |",
        "| --- | --- | --- |",
    ]
    for key, label in TOPICS.items():
        items = [d for d in data.values() if d["topic"] == key]
        if not items:
            continue
        notes = [f"[{d['title']}]({d['path']})" for d in items if "url" not in d]
        leads = len(items) - len(notes)
        label_count = "1 lead" if leads == 1 else f"{leads} leads"
        link = f"[{label_count}](topics/{key}/resources.md)" if leads else "—"
        topics.append(f"| {label} | {' · '.join(notes) or '—'} | {link} |")

    tech = [
        "# Technology index",
        "",
        "Open a note or use `python3 kb.py get ID` for one lead. Filter with `python3 kb.py find --tech Godot`.",
        "",
        "| Technology | Notes | Resource IDs |",
        "| --- | --- | --- |",
    ]
    for name in sorted({t for d in data.values() for t in d["tech"]}, key=str.lower):
        items = [d for d in data.values() if name in d["tech"]]
        notes = [f"[{d['id']}]({d['path']})" for d in items if "url" not in d]
        ids = [f"`{d['id']}`" for d in items if "url" in d]
        tech.append(f"| {name} | {' · '.join(notes) or '—'} | {', '.join(ids) or '—'} |")
    return {"INDEX.md": "\n".join(topics) + "\n", "TECH.md": "\n".join(tech) + "\n"}


def build(data, check):
    from reader import render

    output = indexes(data)
    output["Field-guide.html"] = render((BASE / "reader.template").read_text(), data.values(), TOPICS)
    paths = set(BASE.glob("*.md")) | set((BASE / "topics").glob("*/*.md")) | {BASE / name for name in output}
    for path in paths:
        if path.suffix != ".md":
            continue
        content = output[path.name] if path.parent == BASE and path.name in output else path.read_text()
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if not link.startswith(("http:", "https:", "#")):
                target = (path.parent / link.split("#")[0]).resolve()
                if target not in paths and not target.is_file():
                    raise ValueError(f"{path} links to missing file {link}")
    for repo, w in WATCH.items():
        if not (
            re.fullmatch(r"[\w.-]+/[\w.-]+", repo)
            and re.fullmatch("[0-9a-f]{40}", w["commit"])
            and set(w["notes"]) <= data.keys()
        ):
            raise ValueError(f"Invalid repository or note ID for {repo}")
    for name, content in output.items():
        path = BASE / name
        if check:
            if not path.exists() or path.read_text() != content:
                raise ValueError(f"{name} is stale. Run python3 kb.py build")
        else:
            path.write_text(content, encoding="utf-8")
    print("Checked" if check else "Built", len(data), "entries, two indexes and offline reader.")


def upstream(repo):
    w = WATCH[repo]
    try:
        url = "https://api.github.com/repos/" + repo + "/commits/" + quote(w["branch"], safe="")
        with urlopen(url, timeout=12) as response:
            latest = json.load(response)["sha"]
        if not re.fullmatch("[0-9a-f]{40}", latest):
            raise ValueError("Invalid commit")
    except (ValueError, OSError, KeyError, TypeError) as e:
        return f"UNKNOWN {repo} · {e}"
    if latest == w["commit"]:
        return f"UNCHANGED {repo} · {latest[:8]}"
    return (
        f"CHANGED {repo} · check {', '.join(w['notes'])}\n"
        f"https://github.com/{repo}/compare/{w['commit']}...{latest}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    find = sub.add_parser("find", help="Return up to three matches by default")
    find.add_argument("query", nargs="?", default="")
    find.add_argument("--topic", "--type", type=str.lower, choices=TOPICS)
    find.add_argument("--tech", help="Engine, tool or format from TECH.md")
    find.add_argument("--kind", type=str.title, choices=KINDS)
    find.add_argument("--limit", type=int, default=3)
    find.add_argument("--json", action="store_true")
    get = sub.add_parser("get", help="Read one entry by ID")
    get.add_argument("id")
    selection = get.add_mutually_exclusive_group()
    selection.add_argument("--prompt", action="store_true")
    selection.add_argument("--section", help="Return one section by a unique part of its heading")
    review = sub.add_parser("review", help="List overdue entries and inbox items")
    review.add_argument("--online", action="store_true")
    sub.add_parser("build", help="Refresh indexes and reader").add_argument("--check", action="store_true")
    opts = parser.parse_args()
    data = load()
    today = date.today().isoformat()
    if opts.cmd == "build":
        build(data, opts.check)
    elif opts.cmd == "find":
        if not (opts.query or opts.topic or opts.tech or opts.kind):
            parser.error("Supply a search term or filter")
        items = [
            d
            for d in data.values()
            if (not opts.topic or d["topic"] == opts.topic)
            and (not opts.tech or words(opts.tech) in map(words, d["tech"]))
            and (not opts.kind or d["kind"] == opts.kind)
        ]
        hits = search(items, opts.query)[: max(0, opts.limit)]
        if opts.json:
            fields = ("id", "topic", "kind", "status", "title", "path", "due")
            print(json.dumps([{k: d[k] for k in fields} for d in hits], ensure_ascii=False))
        else:
            for d in hits:
                title = d["summary"] if "url" in d else d["title"]
                due = " · review due" if d["due"] <= today else ""
                print(f"{d['id']} · {d['topic']} · {d['status']}{due} · {title}")
            if not hits:
                print("No matching entry. Try fewer filters or a shorter term.")
    elif opts.cmd == "review":
        due = [d for d in data.values() if d["due"] <= today]
        print(f"{len(due)} records due for review on {today}")
        for d in due:
            print(d["due"], d["id"], d["path"])
        for line in (BASE / "INBOX.md").read_text().splitlines():
            if line.startswith("- [ ]"):
                print(line)
        if opts.online:
            with ThreadPoolExecutor(4) as pool:
                updates = list(pool.map(upstream, WATCH))
            print(*updates, sep="\n")
            if any(s.startswith("UNKNOWN") for s in updates):
                return 2
    elif opts.cmd == "get":
        if opts.id not in data:
            parser.error("Unknown ID. Use find to locate a record.")
        d = data[opts.id]
        if opts.prompt and not d["prompt"]:
            parser.error("This record is not a prompt.")
        content = d["prompt"] if opts.prompt else d["markdown"]
        if opts.section:
            sections = re.split(r"(?m)(?=^## )", d["detail"])
            headings = [s.splitlines()[0][3:] for s in sections if s.startswith("## ")]
            matches = [
                s for s in sections if s.startswith("## ") and norm(opts.section) in norm(s.splitlines()[0])
            ]
            if len(matches) != 1:
                parser.error("Choose one heading from " + " | ".join(headings))
            content = matches[0].strip()
        if not opts.prompt:
            print(f"{d['path']} · {d['status']} · checked {d['checked']} · review by {d['due']}\n")
        print(content)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyError, ValueError) as e:
        sys.exit(f"Invalid library data. {e}")
