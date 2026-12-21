# Mayday تغذية بصرية

A private inspiration archive: one static page listing every filmmaking reference picked for Mohamed,
with category filters, search and a personal "watch later" list. The whole site is in English; the
site name carries the Arabic "تغذية بصرية" in the wordmark.

- `index.html`: the whole site (data embedded, no build step, no login)
- `videos.json`: the source of truth, one object per work
- `build.py`: regenerates `index.html` from `videos.json`

## Adding a new batch

1. Append the new works to `videos.json` using the same shape as the existing entries. Give every new
   work a unique `id`, the correct `category` (one of `music`, `ad`, `fashion`, `short`, `trailer`,
   `craft`, `brand`), the real `url`, a `thumb`, director and editor names, an English `note`, and bump
   `batch` / `batch_label`.
2. Run `python3 build.py`.
3. Commit and push `index.html` and `videos.json`.

Counts, tabs, the "New" chip and the header date all come from the data, so nothing else needs editing.

## Type and the "Reach for ART" button

- Wordmark: `MAYDAY` is set in Grenze Gotisch 900 (blackletter, OFL), `تغذية بصرية` in Alexandria 900
  (OFL), both loaded from Google Fonts with local fallbacks in the `--display` / `--arabic` variables.
- Batch group headers appear on the **All** tab only; every other tab is one flat list and each card
  then shows its batch and date under the editor line.
- The "Reach for ART" button under every category is a plain `sms:` link to Instinct with the request
  pre-filled. iOS needs `&body=`, Android needs `?body=`; the page picks the separator from the user agent.
  Nothing is sent until the visitor presses send in Messages.

## Privacy

The page carries `noindex, nofollow` and is not linked from anywhere. It is still a public URL: anyone
who has the exact link can open it. The watch-later list lives in the visitor's browser (`localStorage`),
not on a server, so it is per-device.
