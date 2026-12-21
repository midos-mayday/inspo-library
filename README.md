# فيديوهات الإلهام — private inspiration library

A single static page listing every filmmaking inspiration video recommended to Mohamed, with
category filters, search and a personal "watch later" list.

- `index.html` — the whole site (data embedded, no build step, no login)
- `videos.json` — the source of truth: one object per work
- `build.py` — regenerates `index.html` from `videos.json`

## Adding a new batch

1. Append the new works to `videos.json` using the same shape as the existing entries.
   Give every new work a unique `id`, the correct `category` (one of `music`, `ad`, `fashion`,
   `short`, `trailer`, `craft`, `brand`), the real `url`, a `thumb`, director/editor names,
   `reason_ar` (and `reason_en` if you have one), and bump `batch` / `batch_label`.
2. Run `python3 build.py`.
3. Commit and push `index.html` and `videos.json`.

Counts, tabs, the "جديد" chip and the header date all come from the data, so nothing else needs editing.

## Privacy

The page carries `noindex, nofollow` and is not linked from anywhere. It is still a public URL:
anyone who has the exact link can open it. The watch-later list lives in the visitor's browser
(`localStorage`), not on a server, so it is per-device.
