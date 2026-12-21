#!/usr/bin/env python3
"""Build the single-file inspiration site from videos.json.

Adding a new batch later:
  1. append the new objects to videos.json (same shape as the existing ones)
  2. run:  python3 build.py
  3. push index.html (and videos.json) to the GitHub repo
No template or CSS changes needed.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
VIDEOS = json.loads((HERE / "videos.json").read_text(encoding="utf-8"))

CATS = [
    ("all", "الكل"),
    ("music", "فيديو كليب"),
    ("ad", "إعلانات"),
    ("fashion", "موضة"),
    ("short", "أفلام قصيرة"),
    ("trailer", "تريلرات"),
    ("craft", "مؤثرات وموشن"),
    ("brand", "سفر وبراند"),
]

TEMPLATE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#f7f5f1">
<title>فيديوهات الإلهام</title>
<style>
  :root{
    --paper:#f7f5f1; --ink:#16150f; --muted:#7a746a; --line:#e3ded4;
    --card:#fffdfa; --accent:#a8381c; --ease:cubic-bezier(.16,.84,.44,1);
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%}
  body{
    margin:0; background:var(--paper); color:var(--ink);
    font-family:"SF Arabic","Geeza Pro","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
    line-height:1.55; -webkit-font-smoothing:antialiased;
  }
  .wrap{max-width:1140px; margin:0 auto; padding:0 28px}
  @media (max-width:640px){ .wrap{padding:0 18px} }

  header.top{padding:72px 0 34px}
  .eyebrow{
    display:flex; align-items:center; gap:10px;
    font-size:11px; letter-spacing:.16em; color:var(--muted); text-transform:uppercase;
  }
  .eyebrow::before{content:""; width:26px; height:1px; background:var(--line)}
  h1{
    margin:16px 0 10px; font-size:clamp(38px,7.5vw,66px); line-height:1.02;
    letter-spacing:-.025em; font-weight:600;
  }
  .sub{margin:0; color:var(--muted); font-size:14px}
  .sub b{color:var(--ink); font-weight:500}

  .controls{
    position:sticky; top:0; z-index:20; margin-top:26px;
    background:rgba(247,245,241,.93);
    backdrop-filter:saturate(1.4) blur(10px);
    border-bottom:1px solid var(--line);
  }
  .controls-in{display:flex; align-items:center; gap:20px; padding:14px 0 0; flex-wrap:wrap}
  .tabs{display:flex; gap:20px; overflow-x:auto; scrollbar-width:none; flex:1 1 auto; padding-bottom:12px}
  .tabs::-webkit-scrollbar{display:none}
  .tab{
    position:relative; border:0; background:none; padding:0 0 2px; cursor:pointer;
    font:inherit; font-size:14px; color:var(--muted); white-space:nowrap;
    transition:color .3s var(--ease);
  }
  .tab:hover{color:var(--ink)}
  .tab[aria-selected="true"]{color:var(--ink)}
  .tab::after{
    content:""; position:absolute; inset-inline:0; bottom:-11px; height:1px;
    background:var(--ink); transform:scaleX(0); transform-origin:inline-start;
    transition:transform .45s var(--ease);
  }
  .tab[aria-selected="true"]::after{transform:scaleX(1)}
  .tab .n{font-size:11px; color:var(--muted); margin-inline-start:5px}
  .tab[aria-selected="true"] .n{color:var(--accent)}

  .search{flex:0 0 auto; padding-bottom:12px}
  .search input{
    width:210px; border:0; border-bottom:1px solid var(--line); background:none;
    font:inherit; font-size:14px; color:var(--ink); padding:4px 0; outline:none;
    transition:border-color .3s var(--ease), width .4s var(--ease);
  }
  .search input::placeholder{color:var(--muted)}
  .search input:focus{border-color:var(--ink); width:250px}
  @media (max-width:640px){ .search input{width:100%} .search{flex:1 1 100%; order:3} }

  main{padding:36px 0 10px}
  .grid{
    display:grid; grid-template-columns:repeat(auto-fill,minmax(298px,1fr));
    gap:40px 26px;
  }
  @media (max-width:640px){ .grid{grid-template-columns:1fr; gap:34px} }

  .card{opacity:0; animation:rise .62s var(--ease) forwards}
  @keyframes rise{from{opacity:0; transform:translateY(16px)} to{opacity:1; transform:none}}

  .thumb{
    position:relative; display:block; aspect-ratio:16/9; overflow:hidden;
    background:#eae5dc; border-radius:2px;
  }
  .thumb img{
    width:100%; height:100%; object-fit:cover; display:block;
    filter:saturate(.86) contrast(1.02);
    transform:scale(1.001);
    transition:transform .85s var(--ease), filter .6s var(--ease);
  }
  .card:hover .thumb img, .card:focus-within .thumb img{transform:scale(1.05); filter:saturate(1) contrast(1.03)}
  .thumb .ph{
    position:absolute; inset:0; display:grid; place-items:center;
    font-size:12px; color:var(--muted); text-align:center; padding:0 14px;
  }
  .new{
    position:absolute; top:10px; inset-inline-start:10px;
    font-size:10.5px; letter-spacing:.06em; color:#fff; background:rgba(22,21,15,.72);
    padding:3px 8px; border-radius:100px; backdrop-filter:blur(4px);
  }
  .save{
    position:absolute; top:9px; inset-inline-end:9px;
    width:32px; height:32px; border-radius:100px; border:0; cursor:pointer;
    display:grid; place-items:center; padding:0;
    background:rgba(255,253,250,.92); color:var(--ink);
    box-shadow:0 1px 4px rgba(22,21,15,.14);
    opacity:0; transform:translateY(-4px);
    transition:opacity .3s var(--ease), transform .3s var(--ease), background .25s;
  }
  .card:hover .save, .card:focus-within .save, .save[data-on="1"]{opacity:1; transform:none}
  .save[data-on="1"]{background:var(--ink); color:#fff}
  .save svg{width:14px; height:14px; display:block}
  @media (hover:none){ .save{opacity:1; transform:none} }

  .meta{padding-top:13px}
  .kicker{font-size:11.5px; color:var(--muted); letter-spacing:.02em; text-align:right}
  .title{
    display:block; margin:5px 0 4px; font-size:16.5px; line-height:1.35;
    color:var(--ink); text-decoration:none; font-weight:500; text-align:right;
    transition:color .3s var(--ease);
    display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
    overflow:hidden; min-height:2.7em;
  }
  .title:hover{color:var(--accent)}
  .cred{font-size:12.5px; color:var(--muted); text-align:right}
  .cred span{color:var(--ink); font-weight:500}

  .empty{padding:70px 0 90px; color:var(--muted); font-size:15px}
  .empty p{margin:0 0 14px}
  .link-btn{border:0; background:none; padding:0; font:inherit; font-size:14px; color:var(--ink); cursor:pointer; border-bottom:1px solid var(--ink); padding-bottom:1px}

  footer{border-top:1px solid var(--line); margin-top:64px; padding:26px 0 60px; color:var(--muted); font-size:12.5px; display:flex; gap:14px; flex-wrap:wrap; justify-content:space-between}
  footer .r{color:var(--ink)}

  .toast{
    position:fixed; inset-inline:0; bottom:26px; margin:0 auto; width:max-content;
    background:var(--ink); color:#fff; font-size:13px; padding:9px 16px; border-radius:100px;
    opacity:0; transform:translateY(8px); pointer-events:none;
    transition:opacity .35s var(--ease), transform .35s var(--ease);
  }
  .toast.on{opacity:1; transform:none}

  :focus-visible{outline:2px solid var(--accent); outline-offset:3px}
  @media (prefers-reduced-motion:reduce){
    *{animation-duration:.001s !important; transition-duration:.001s !important}
  }
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="eyebrow">أرشيف شخصي</div>
    <h1>فيديوهات الإلهام</h1>
    <p class="sub">__COUNT__ عمل · __BATCHES__ دفعات · آخر تحديث <b>__UPDATED__</b></p>
  </header>

  <div class="controls">
    <div class="controls-in">
      <div class="tabs" id="tabs" role="tablist"></div>
      <div class="search"><input id="q" type="search" placeholder="دوّر على اسم أو مونتير" aria-label="بحث"></div>
    </div>
  </div>

  <main>
    <div class="grid" id="grid"></div>
    <div class="empty" id="empty" hidden></div>
  </main>

  <footer>
    <div>الدفعة الجديدة بتتضاف على نفس الصفحة، واللينك هو هو.</div>
    <div class="r">__COUNT__ عمل · __UPDATED__</div>
  </footer>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
const VIDEOS = __DATA__;
const CATS = __CATS__;
const KEY = "inspo.saved.v1";

const AR = "٠١٢٣٤٥٦٧٨٩";
const ar = n => String(n).replace(/[0-9]/g, d => AR[+d]);

let saved = new Set();
try { saved = new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) {}
const state = { cat: "all", q: "" };

const grid = document.getElementById("grid");
const tabs = document.getElementById("tabs");
const empty = document.getElementById("empty");
const toastEl = document.getElementById("toast");
const qEl = document.getElementById("q");

function persist() {
  try { localStorage.setItem(KEY, JSON.stringify([...saved])); } catch (e) {}
}

function toast(msg) {
  toastEl.textContent = msg;
  toastEl.classList.add("on");
  clearTimeout(toast._t);
  toast._t = setTimeout(() => toastEl.classList.remove("on"), 1900);
}

function counts() {
  const c = {};
  VIDEOS.forEach(v => { c[v.category] = (c[v.category] || 0) + 1; });
  return c;
}

function renderTabs() {
  const c = counts();
  const list = CATS.map(([k, label]) => [k, label, k === "all" ? VIDEOS.length : (c[k] || 0)])
    .concat([["saved", "هشوفه بعدين", saved.size]]);
  tabs.innerHTML = list.map(([k, label, n]) =>
    `<button class="tab" role="tab" data-cat="${k}" aria-selected="${state.cat === k}">${label}<span class="n">${ar(n)}</span></button>`
  ).join("");
}

function matches(v) {
  if (state.cat === "saved" && !saved.has(v.id)) return false;
  if (state.cat !== "all" && state.cat !== "saved" && v.category !== state.cat) return false;
  if (state.q) {
    const hay = [v.title, v.director.name, v.editor.name, v.country, v.type_ar, v.year]
      .join(" ").toLowerCase();
    if (!hay.includes(state.q.toLowerCase())) return false;
  }
  return true;
}

const AR_RUN = /[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]+(?:[ \u00A0\u060C\u061B\u061F\u0640]*[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]+)*/g;
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
function titleHtml(s) {
  const plain = esc(s);
  const first = (String(s).match(/[\p{L}]/u) || [""])[0];
  const startsRtl = /[\u0600-\u06FF]/.test(first);
  if (startsRtl) {
    return plain.replace(/[A-Za-z0-9][A-Za-z0-9 '&.\-\/]*/g, m => `<bdi dir="ltr">${m}</bdi>`);
  }
  return plain.replace(AR_RUN, m => `<bdi dir="rtl">${m}</bdi>`);
}

const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>';
const ICON_ON = '<svg viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>';

function card(v, i) {
  const on = saved.has(v.id);
  const kicker = [v.year, v.country, v.type_ar].filter(Boolean).join(" · ");
  const img = v.thumb
    ? `<img src="${v.thumb}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display='none';this.parentNode.querySelector('.ph').hidden=false">`
    : "";
  return `<article class="card" style="animation-delay:${Math.min(i * 34, 460)}ms">
    <div class="thumb">
      ${img}
      <div class="ph" hidden>${esc(v.title)}</div>
      ${v.batch === LATEST ? '<span class="new">جديد</span>' : ""}
      <button class="save" data-id="${v.id}" data-on="${on ? 1 : 0}" aria-pressed="${on}" aria-label="حفظ في هشوفه بعدين">${on ? ICON_ON : ICON}</button>
    </div>
    <div class="meta">
      <div class="kicker" dir="auto">${kicker}</div>
      <a class="title" dir="auto" href="${v.url}" target="_blank" rel="noopener noreferrer" title="${esc(v.title)}">${titleHtml(v.title)}</a>
      <div class="cred">مونتاج <span dir="auto">${esc(v.editor.name)}</span></div>
    </div>
  </article>`;
}

function render() {
  const list = VIDEOS.filter(matches);
  grid.innerHTML = list.map(card).join("");
  const isEmpty = list.length === 0;
  empty.hidden = !isEmpty;
  grid.hidden = isEmpty;
  if (isEmpty) {
    empty.innerHTML = state.cat === "saved"
      ? `<p>لسه مفيش حاجة محفوظة. دوس على العلامة اللي على أي فيديو وهو هيتحفظ هنا.</p><button class="link-btn" data-act="all">ارجع لكل الفيديوهات</button>`
      : `<p>مفيش نتايج للبحث ده.</p><button class="link-btn" data-act="reset">امسح البحث</button>`;
  }
  renderTabs();
}

tabs.addEventListener("click", e => {
  const b = e.target.closest(".tab");
  if (!b) return;
  state.cat = b.dataset.cat;
  render();
});

qEl.addEventListener("input", () => { state.q = qEl.value.trim(); render(); });

grid.addEventListener("click", e => {
  const b = e.target.closest(".save");
  if (!b) return;
  e.preventDefault();
  const id = b.dataset.id;
  if (saved.has(id)) { saved.delete(id); toast("اتشال من المحفوظات"); }
  else { saved.add(id); toast("اتحفظ في هشوفه بعدين"); }
  persist();
  b.dataset.on = saved.has(id) ? "1" : "0";
  b.setAttribute("aria-pressed", saved.has(id));
  b.innerHTML = saved.has(id) ? ICON_ON : ICON;
  renderTabs();
  if (state.cat === "saved") render();
});

empty.addEventListener("click", e => {
  const b = e.target.closest("[data-act]");
  if (!b) return;
  if (b.dataset.act === "all") state.cat = "all";
  if (b.dataset.act === "reset") { state.q = ""; qEl.value = ""; }
  render();
});

const LATEST = Math.max(...VIDEOS.map(v => v.batch));
render();
</script>
</body>
</html>
"""


AR_DIGITS = "٠١٢٣٤٥٦٧٨٩"


def ar_num(n) -> str:
    return "".join(AR_DIGITS[int(c)] if c.isdigit() else c for c in str(n))


def main() -> None:
    batches = sorted({v["batch"] for v in VIDEOS})
    latest = max(batches)
    updated = next(v["batch_label"] for v in VIDEOS if v["batch"] == latest)
    html = (
        TEMPLATE.replace("__DATA__", json.dumps(VIDEOS, ensure_ascii=False))
        .replace("__CATS__", json.dumps(CATS, ensure_ascii=False))
        .replace("__COUNT__", ar_num(len(VIDEOS)))
        .replace("__BATCHES__", ar_num(len(batches)))
        .replace("__UPDATED__", updated)
    )
    out = HERE / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({len(html) // 1024} KB) - {len(VIDEOS)} works, {len(batches)} batches")


if __name__ == "__main__":
    main()
