# Spark Pages

Static site built from Obsidian notes in `~/Documents/Obsidian Vault/Spark Pages/`.

- **Add a page:** create a note in `Spark Pages/` with frontmatter `title`, `lede` (summary), optional `category`,
  and `source_note: "[[Some Note]]"` if the content lives elsewhere in the vault. Notes starting with `_` or with
  `publish: false` are skipped.
- **Publish:** `~/chester-markets/publish.sh "message"`: builds into `out/`, commits, pushes; Vercel redeploys.
- **Preview locally without publishing:** `/usr/bin/python3 ~/chester-markets/build.py`, then open `out/index.html`.

Only `out/` is served (see `vercel.json`); vault notes are never uploaded.
