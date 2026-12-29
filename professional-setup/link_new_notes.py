"""Links every loose note (no link in or out) from the nearest hub above it, under "## New notes".
It only adds lines, and only to hubs: Index.md, else Start here.md, else Home.md, in the note's folder or the closest one above.
Run: python link_new_notes.py "C:/path/to/vault"    Test: python test_link_new_notes.py"""
import os, re, sys, time
from collections import defaultdict
from pathlib import Path

HUBS = ("Index.md", "Start here.md", "Home.md")
NOTE_QUIET, HUB_QUIET = 600, 120  # seconds without an edit: a chat may still be writing
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
LINK = re.compile(r"\[\[([^\]|#^]+?)\\?(?:[|#^][^\]]*)?\]\]")


def run(root):
    """Adds the missing links and returns them as (note, hub) pairs."""
    files = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
        files += [(Path(folder) / n).relative_to(root).as_posix() for n in names]
    text = {f: (root / f).read_bytes().decode("utf-8", "replace") for f in files if f.lower().endswith(".md")}

    by_name = defaultdict(list)
    for f in files:
        by_name[f.rsplit("/", 1)[-1].lower()].append(f)
    connected = set()
    for f, t in text.items():
        for target in LINK.findall(CODE.sub("", t)):
            target = target.strip().lower()
            for want in (target + ".md", target):
                hits = [h for h in by_name[want.rsplit("/", 1)[-1]] if h.lower() == want or h.lower().endswith("/" + want)]
                if hits:
                    if hits != [f]:
                        connected.update(hits + [f])
                    break

    now = time.time()
    quiet = lambda f, seconds: now - (root / f).stat().st_mtime >= seconds
    todo = defaultdict(list)
    for f, t in sorted(text.items()):
        # Obsidian cannot link a name that holds # ^ [ ] or |
        if f in connected or f.split("/")[-1] in HUBS or not t.strip() or re.search(r"[#^\[\]|]", f) or not quiet(f, NOTE_QUIET):
            continue
        folders = [p.as_posix() + "/" if p.name else "" for p in Path(f).parents]
        hub = next((p + h for p in folders for h in HUBS if p + h in text), None)
        if hub and quiet(hub, HUB_QUIET):
            todo[hub].append(f)

    for hub, notes in todo.items():
        t = (root / hub).read_bytes().decode("utf-8")
        nl = "\r\n" if "\r\n" in t else "\n"
        new = "".join(f"- [[{n[:-3]}|{n[:-3].split('/')[-1]}]]{nl}" for n in notes)
        head = re.search(r"^## New notes[ \t]*\r?\n", t, re.M)
        if head:
            after = re.search(r"^#", t[head.end():], re.M)
            end = head.end() + after.start() if after else len(t)
            t = t[:end].rstrip() + nl + new + (nl + t[end:] if after else "")
        else:
            t = t.rstrip() + nl * 2 + "## New notes" + nl * 2 + new
        temp = root / (hub + ".tmp")
        temp.write_bytes(t.encode("utf-8"))
        os.replace(temp, root / hub)  # never leaves half a hub behind
    return [(n, hub) for hub, notes in todo.items() for n in notes]


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit('Usage: python link_new_notes.py "path/to/vault"')
    for note, hub in run(Path(sys.argv[1])):
        print(f"{note} -> {hub}")
