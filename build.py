#!/usr/bin/env python3
"""Build Spark-styled interactive pages from Obsidian notes.

Content store : ~/Documents/Obsidian Vault/Spark Pages/*.md  (one note = one page)
Template      : ~/chester-markets/template.html                   (design = Spark - Glossary guideline)
Output        : ~/chester-markets/out/{slug}.html + index.html

Pointer pages: a note in Spark Pages/ may set `source_note: "[[Other Note]]"` (or a vault-relative path).
The page body then comes from that note (edit it where it lives), while the pointer's own frontmatter
(title, lede, category, ...) overrides the source's. `updated` defaults to the source file's modified date.

Usage:  /usr/bin/python3 ~/chester-markets/build.py [--src DIR] [--out DIR] [--only NOTE.md]
Stdlib only (no markdown/yaml packages needed): markdown is rendered in the browser by the template.
"""
import argparse, datetime as dt, html, json, re, shutil
from pathlib import Path

HOME = Path.home()
VAULT = HOME / "Documents/Obsidian Vault"
ROOT = Path(__file__).resolve().parent
SITE = "Chester Markets Primer"                     # header wordmark (do not use Spark's asterisk logo)
NAV = [("Index", "index.html")]          # extra header links


def slugify(s):
    return re.sub(r"[^\w]+", "-", s.lower()).strip("-")


def parse_note(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if m:
        body = text[m.end():]
        for line in m.group(1).splitlines():               # flat `key: value` YAML only
            if ":" in line and not line.startswith((" ", "-")):
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    body = re.sub(r"%%.*?%%", "", body, flags=re.S)        # strip Obsidian comments
    body = re.sub(r"^# .*\n", "", body, count=1, flags=re.M)  # H1 comes from frontmatter title
    return meta, body


def resolve_source(ref):
    """`[[Note]]`, `[[Note|alias]]` or `Folder/Note.md` -> Path inside the vault (or None)."""
    ref = re.sub(r"^\[\[|\]\]$", "", ref.strip()).split("|")[0].split("#")[0].strip()
    direct = VAULT / (ref if ref.endswith(".md") else ref + ".md")
    if direct.is_file():
        return direct
    hits = [h for h in VAULT.rglob(Path(ref).name + ("" if ref.endswith(".md") else ".md"))]
    return hits[0] if hits else None


def load_page(p):
    """Returns (meta, body, source_path). Follows `source_note:` pointers."""
    meta, body = parse_note(p)
    ref = meta.get("source_note")
    if not ref:
        return meta, body, p
    src = resolve_source(ref)
    if not src:
        raise SystemExit(f"error: {p.name}: source_note {ref!r} not found in vault")
    smeta, sbody = parse_note(src)
    merged = {**smeta, **{k: v for k, v in meta.items() if v != ""}}
    merged.setdefault("updated", dt.datetime.fromtimestamp(src.stat().st_mtime).strftime("%d %b %Y"))
    return merged, sbody, src


def web_name(name):
    """'Pasted image 20261208.png' -> 'pasted-image-20261208.png' (no spaces/odd chars on the server)."""
    stem, dot, ext = name.rpartition(".")
    return (slugify(stem) or "img") + (dot + ext.lower() if dot else "")


def find_image(name):
    hits = list(VAULT.rglob(name))
    return hits[0] if hits else None


def build(src, out, only=None):
    out.mkdir(parents=True, exist_ok=True)
    if not only:                                     # full build = clean build, so deleted notes/images go offline too
        for old in out.iterdir():
            if old.suffix == ".html" or old.name == "assets":
                shutil.rmtree(old) if old.is_dir() else old.unlink()
    (out / "assets").mkdir(exist_ok=True)
    tpl = (ROOT / "template.html").read_text(encoding="utf-8")
    notes = sorted(p for p in src.glob("*.md") if not p.name.startswith("_"))
    pages = []
    for p in notes:
        meta, body, srcp = load_page(p)
        if meta.get("publish", "true").lower() == "false":
            continue
        pages.append((p, meta, body, slugify(p.stem) + ".html", srcp))
    links = {}
    for p, _, _, href, srcp in pages:              # [[Page]] and [[Source note]] both resolve
        links[p.stem] = href
        links.setdefault(srcp.stem, href)
    kx = ROOT / "vendor/katex"                       # LaTeX renderer, copied so pages work offline
    if kx.is_dir():
        shutil.copytree(kx, out / "assets/katex", dirs_exist_ok=True)
    # "built" = newest edit among notes + template, so rebuilding unchanged notes yields identical files (no empty commits)
    stamp = max([ROOT / "template.html"] + [x for pg in pages for x in (pg[0], pg[4])], key=lambda f: f.stat().st_mtime)
    built = dt.datetime.fromtimestamp(stamp.stat().st_mtime).strftime("%d %b %Y %H:%M")
    nav = "".join(f'<a href="{h}">{html.escape(t)}</a>' for t, h in NAV)

    for p, meta, body, href, srcp in pages:
        if only and p.name != only:
            continue
        images = {}
        for name in re.findall(r"!\[\[([^\]|]+)", body):
            f = find_image(name)
            if f:
                shutil.copy2(f, out / "assets" / web_name(f.name))
                images[name] = "assets/" + web_name(f.name)
        data = {"name": p.stem, "meta": meta, "body": body, "links": links, "images": images,
                "built": built, "path": str(srcp.relative_to(VAULT)) if VAULT in srcp.parents else str(srcp)}
        page = (tpl.replace("{{TITLE}}", html.escape(meta.get("title", p.stem)))
                   .replace("{{SITE}}", SITE).replace("{{NAV}}", nav)
                   .replace("{{DATA}}", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
        (out / href).write_text(page, encoding="utf-8")
        print(f"built  {href:40s} {len(page)/1024:6.1f} KB  ({srcp.relative_to(VAULT) if VAULT in srcp.parents else p.name})")

    # index page = itself a note rendered with the same template
    rows = "\n".join(f"| [[{p.stem}]] | {m.get('lede','').replace('|', '/')} | {m.get('updated','')} |" for p, m, _, _, _ in pages)
    idx = {"name": "Index", "links": links, "images": {}, "built": built, "path": str(src),
           "meta": {"title": SITE, "category": "Index", "lede": f"{len(pages)} pages, rebuilt from Obsidian."},
           "body": f"## All pages\n| Page | Summary | Updated |\n|---|---|---|\n{rows}\n"}
    (out / "index.html").write_text(tpl.replace("{{TITLE}}", SITE).replace("{{SITE}}", SITE).replace("{{NAV}}", nav)
                                    .replace("{{DATA}}", json.dumps(idx, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print(f"built  index.html ({len(pages)} pages)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(VAULT / "Spark Pages"))
    ap.add_argument("--out", default=str(ROOT / "out"))
    ap.add_argument("--only")
    a = ap.parse_args()
    build(Path(a.src).expanduser(), Path(a.out).expanduser(), a.only)
