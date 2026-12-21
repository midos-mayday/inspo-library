#!/usr/bin/env python3
"""Build the single-file Mayday تغذية بصرية site from videos.json.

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
    ("all", "All"),
    ("music", "Music videos"),
    ("ad", "Ads"),
    ("fashion", "Fashion"),
    ("short", "Short films"),
    ("trailer", "Trailers"),
    ("craft", "Craft & motion"),
    ("brand", "Travel & brand"),
]

TEMPLATE = """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0b0b0a">
<title>Mayday · تغذية بصرية</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@800;900&family=Alexandria:wght@400;600;900&display=swap" rel="stylesheet">
<style>
  :root{
    --bg:#0b0b0a; --ink:#ece8e1; --muted:#8b857b; --dim:#5f5a52;
    --line:rgba(236,232,225,.14); --line-soft:rgba(236,232,225,.08);
    --accent:#c0492a; --still:#15140f;
    --serif:Georgia,"Iowan Old Style","Times New Roman",serif;
    --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,Helvetica,Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
    --display:"Grenze Gotisch","UnifrakturMaguntia","Old English Text MT",Luminari,Georgia,serif;
    --arabic:"Alexandria","Noto Kufi Arabic","Geeza Pro","Segoe UI",Tahoma,Arial,sans-serif;
    --ease:cubic-bezier(.16,.84,.44,1);
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%; background:var(--bg)}
  body{
    margin:0; background:var(--bg); color:var(--ink);
    font-family:var(--sans); font-size:15px; line-height:1.6;
    -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;
  }
  body::before{
    content:""; position:fixed; inset:0; z-index:0; pointer-events:none;
    background:radial-gradient(130% 70% at 50% -10%, rgba(255,246,232,.055), transparent 62%);
  }
  body::after{
    content:""; position:fixed; inset:0; z-index:200; pointer-events:none; opacity:.05;
    background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='0.6'/%3E%3C/svg%3E");
    background-size:160px 160px;
  }
  .wrap{position:relative; z-index:1; max-width:1280px; margin:0 auto; padding:0 44px}
  @media (max-width:720px){ .wrap{padding:0 20px} }

  .micro{
    font-size:10.5px; letter-spacing:.2em; text-transform:uppercase;
    color:var(--muted); font-weight:500;
  }

  header.top{padding:88px 0 46px; border-bottom:1px solid var(--line-soft)}
  .eyebrow{display:flex; align-items:center; gap:12px}
  .eyebrow::before{content:""; width:34px; height:1px; background:var(--line); display:block}
  h1.wordmark{
    animation:intro .95s var(--ease) both;
    margin:30px 0 20px; display:flex; align-items:baseline; flex-wrap:wrap;
    gap:0 26px; font-weight:400;
  }
  h1.wordmark .lat{
    font-family:var(--display); font-weight:900; text-transform:uppercase;
    font-size:clamp(58px,10.4vw,132px); line-height:.86; letter-spacing:.01em;
  }
  h1.wordmark .ar{
    font-family:var(--arabic); font-weight:900; direction:rtl; unicode-bidi:isolate;
    font-size:clamp(26px,4.3vw,52px); line-height:1.35; letter-spacing:0;
    padding-bottom:.14em; color:var(--ink);
  }
  h1.wordmark .ar::after{
    content:""; display:inline-block; width:34px; height:1px; margin-right:20px;
    background:var(--accent); vertical-align:middle; transform:translateY(-.35em);
  }
  @media (max-width:720px){
    h1.wordmark{gap:14px 0}
    h1.wordmark .ar{font-size:clamp(24px,7.4vw,34px); padding-bottom:0}
    h1.wordmark .ar::after{display:none}
  }
  .sub{margin:0; color:var(--muted); font-size:12px; letter-spacing:.13em; text-transform:uppercase}
  .sub b{color:var(--ink); font-weight:500}

  .controls{
    position:sticky; top:0; z-index:20;
    background:rgba(11,11,10,.9); backdrop-filter:saturate(1.2) blur(14px);
    border-bottom:1px solid var(--line-soft);
  }
  .controls-in{display:flex; align-items:flex-start; gap:28px; padding:20px 0; flex-wrap:wrap}
  .tabs{display:flex; flex-wrap:wrap; gap:14px 26px; flex:1 1 auto; min-width:0}
  .tab{
    position:relative; border:0; background:none; padding:0; cursor:pointer;
    font-family:var(--sans); font-size:10.5px; letter-spacing:.2em; text-transform:uppercase;
    color:var(--muted); white-space:nowrap; transition:color .3s var(--ease);
  }
  .tab:hover{color:var(--ink)}
  .tab[aria-selected="true"]{color:var(--ink)}
  .tab::after{
    content:""; position:absolute; left:0; right:0; bottom:-7px; height:1px;
    background:var(--ink); transform:scaleX(0); transform-origin:left;
    transition:transform .45s var(--ease);
  }
  .tab[aria-selected="true"]::after{transform:scaleX(1)}
  .tab .n{font-family:var(--mono); font-size:9.5px; letter-spacing:.08em; color:var(--dim); margin-left:6px; vertical-align:2px}
  .tab[aria-selected="true"] .n{color:var(--accent)}

  .tools{display:flex; align-items:flex-start; gap:26px; justify-content:space-between; flex:1 1 100%}
  .sortwrap{display:flex; align-items:baseline; gap:9px; padding-top:1px}
  .sortwrap .lbl{font-size:10.5px; letter-spacing:.2em; text-transform:uppercase; color:var(--dim)}
  select#sort{
    -webkit-appearance:none; appearance:none; border:0; border-radius:0;
    border-bottom:1px solid var(--line); background:transparent;
    font-family:var(--sans); font-size:10.5px; letter-spacing:.2em; text-transform:uppercase;
    color:var(--ink); padding:0 18px 6px 0; cursor:pointer; outline:none;
    background-image:linear-gradient(45deg,transparent 50%,var(--muted) 50%),linear-gradient(135deg,var(--muted) 50%,transparent 50%);
    background-position:calc(100% - 6px) 4px, calc(100% - 1px) 4px;
    background-size:5px 5px, 5px 5px; background-repeat:no-repeat;
  }
  select#sort option{background:#141412; color:var(--ink)}
  select#sort:focus-visible{border-color:var(--ink)}
  .search{flex:0 0 auto; padding-top:1px}
  .search input{
    width:200px; border:0; border-bottom:1px solid var(--line); background:none;
    font-family:var(--sans); font-size:10.5px; letter-spacing:.2em; text-transform:uppercase;
    color:var(--ink); padding:0 0 6px; outline:none; border-radius:0;
    transition:border-color .3s var(--ease), width .4s var(--ease);
  }
  .search input::placeholder{color:var(--dim); letter-spacing:.2em}
  .search input:focus{border-color:var(--ink); width:250px}
  @media (max-width:720px){
    .controls{position:static}
    .controls-in{padding:16px 0 18px}
    .tools{margin-left:0; flex:1 1 100%; order:3; gap:22px}
    .search{flex:1 1 auto}
    .search input{width:100%}
  }

  main{padding:54px 0 20px}

  .reach{display:flex; justify-content:flex-end; margin-top:70px}
  .reach[hidden]{display:none}
  .reach-btn{
    display:inline-flex; align-items:center; gap:11px;
    padding:12px 19px; border:1px solid var(--line); border-radius:100px;
    color:var(--muted); text-decoration:none;
    font-size:10px; letter-spacing:.22em; text-transform:uppercase;
    transition:color .35s var(--ease), border-color .35s var(--ease), background .35s var(--ease);
  }
  .reach-btn:hover, .reach-btn:focus-visible{color:var(--ink); border-color:rgba(236,232,225,.42); background:rgba(236,232,225,.035)}
  .reach-dot{width:5px; height:5px; border-radius:100px; background:var(--accent); flex:0 0 auto}
  .reach-arrow{width:14px; height:14px; display:block; opacity:.7; transition:transform .35s var(--ease), opacity .35s var(--ease)}
  .reach-btn:hover .reach-arrow{opacity:1; transform:translateX(2px)}
  @media (max-width:720px){ .reach{margin-top:46px} }
  .group + .group{margin-top:78px}
  .group-head{animation:intro .55s var(--ease) both;

    display:flex; align-items:baseline; gap:16px; flex-wrap:wrap;
    border-top:1px solid var(--line-soft); padding-top:15px; margin-bottom:36px;
  }
  .group-n{font-size:10.5px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink)}
  .group-date{font-size:10.5px; letter-spacing:.2em; text-transform:uppercase; color:var(--muted)}
  .group-count{margin-left:auto; font-family:var(--mono); font-size:10px; letter-spacing:.1em; color:var(--dim)}
  @media (max-width:720px){ .group + .group{margin-top:58px} .group-head{margin-bottom:26px} }
  .grid{
    display:grid; grid-template-columns:repeat(auto-fill,minmax(336px,1fr));
    gap:84px 44px;
  }
  @media (max-width:720px){ .grid{grid-template-columns:1fr; gap:56px} }

  .card{opacity:0; animation:rise .62s var(--ease) forwards}
  @keyframes rise{from{opacity:0; transform:translateY(14px)} to{opacity:1; transform:none}}
  @keyframes intro{from{opacity:0; transform:translateY(9px)} to{opacity:1; transform:none}}

  .frame{position:relative}
  .open{
    display:block; width:100%; padding:0; border:1px solid var(--line-soft);
    background:var(--still); cursor:pointer; position:relative; overflow:hidden;
    aspect-ratio:16/9; border-radius:1px;
  }
  .open img{
    width:100%; height:100%; object-fit:cover; display:block;
    filter:saturate(.82) contrast(1.03) brightness(.94);
    transform:scale(1.001);
    transition:transform 1.1s var(--ease), filter .7s var(--ease);
  }
  .card:hover .open img, .open:focus-visible img{transform:scale(1.035); filter:saturate(1) contrast(1.04) brightness(1)}
  .open .ph{
    position:absolute; inset:0; display:grid; place-items:center;
    font-size:11px; color:var(--muted); text-align:center; padding:0 16px;
  }
  .open .ph[hidden]{display:none}
  .badge{
    position:absolute; top:12px; left:12px; z-index:2; pointer-events:none;
    display:flex; align-items:center; gap:6px;
    font-size:9.5px; letter-spacing:.2em; text-transform:uppercase; color:#fff;
  }
  .badge::before{content:""; width:5px; height:5px; border-radius:100px; background:var(--accent)}
  .save{
    position:absolute; top:9px; right:9px; z-index:3;
    width:30px; height:30px; border-radius:100px; border:1px solid rgba(236,232,225,.22);
    cursor:pointer; display:grid; place-items:center; padding:0;
    background:rgba(11,11,10,.55); color:var(--ink);
    backdrop-filter:blur(6px);
    opacity:0; transform:translateY(-4px);
    transition:opacity .3s var(--ease), transform .3s var(--ease), background .25s, border-color .25s;
  }
  .card:hover .save, .card:focus-within .save, .save[data-on="1"]{opacity:1; transform:none}
  .save[data-on="1"]{background:var(--ink); color:#0b0b0a; border-color:var(--ink)}
  .save svg{width:13px; height:13px; display:block}
  @media (hover:none){ .save{opacity:1; transform:none} }

  .meta{padding-top:18px}
  .idx{font-family:var(--mono); font-size:10px; letter-spacing:.1em; color:var(--dim)}
  .kicker{margin-top:8px; font-size:10.5px; letter-spacing:.18em; text-transform:uppercase; color:var(--muted)}
  .title{
    display:block; margin:10px 0 8px; padding:0; border:0; background:none; cursor:pointer;
    font-family:var(--serif); font-size:21px; line-height:1.3; color:var(--ink);
    text-align:left; letter-spacing:-.005em;
    transition:color .3s var(--ease);
  }
  .title:hover{color:var(--accent)}
  .title:dir(rtl), .panel-title:dir(rtl){
    font-family:var(--arabic); font-weight:600; line-height:1.75; letter-spacing:0;
  }
  .title bdi, .panel-title bdi{font-family:var(--arabic); font-weight:500; line-height:1}
  .cred{font-size:11.5px; color:var(--dim); letter-spacing:.04em}
  .batchline{font-family:var(--mono); font-size:9.5px; letter-spacing:.08em; color:var(--dim); margin-top:7px}
  .cred span{color:var(--muted)}

  .empty{padding:96px 0 110px; color:var(--muted)}
  .empty p{margin:0 0 16px; font-family:var(--serif); font-size:20px; color:var(--ink)}
  .link-btn{border:0; background:none; padding:0 0 2px; font-family:var(--sans); font-size:10.5px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink); cursor:pointer; border-bottom:1px solid var(--line)}

  footer{border-top:1px solid var(--line-soft); margin-top:84px; padding:26px 0 70px; color:var(--dim); font-size:10.5px; letter-spacing:.16em; text-transform:uppercase; display:flex; gap:16px; flex-wrap:wrap; justify-content:space-between}

  .toast{
    position:fixed; left:0; right:0; bottom:28px; margin:0 auto; width:max-content;
    background:var(--ink); color:#0b0b0a; font-size:10.5px; letter-spacing:.16em; text-transform:uppercase;
    padding:10px 18px; border-radius:100px; z-index:300;
    opacity:0; transform:translateY(8px); pointer-events:none;
    transition:opacity .35s var(--ease), transform .35s var(--ease);
  }
  .toast.on{opacity:1; transform:none}

  .panel{position:fixed; inset:0; z-index:150; overflow-y:auto; background:#080807}
  .panel[hidden]{display:none}
  .panel-bg{position:fixed; inset:0; cursor:pointer}
  .panel-inner{animation:intro .45s var(--ease) both; position:relative; max-width:1080px; margin:0 auto; padding:44px 44px 96px}
  @media (max-width:720px){ .panel-inner{padding:24px 20px 72px} }
  .close{
    position:sticky; top:20px; float:right; z-index:5;
    border:1px solid var(--line); background:rgba(11,11,10,.7); color:var(--ink);
    font-size:10px; letter-spacing:.2em; text-transform:uppercase;
    padding:9px 14px; cursor:pointer; border-radius:100px; backdrop-filter:blur(6px);
  }
  .close:hover{border-color:var(--ink)}
  .panel-still{margin:56px 0 0; border:1px solid var(--line-soft); overflow:hidden; background:var(--still)}
  .panel-still img{width:100%; display:block; aspect-ratio:16/9; object-fit:cover}
  .panel-kicker{margin-top:34px; font-size:10.5px; letter-spacing:.18em; text-transform:uppercase; color:var(--muted)}
  .panel-title{
    font-family:var(--serif); font-weight:400; font-size:clamp(28px,4.4vw,44px);
    line-height:1.12; letter-spacing:-.015em; margin:14px 0 0;
  }
  .panel-note{
    margin:26px 0 0; max-width:64ch; font-size:16px; line-height:1.75; color:#cfc9bf;
  }
  .panel-cred{
    display:grid; grid-template-columns:110px 1fr; gap:10px 20px;
    margin:34px 0 0; padding:26px 0 0; border-top:1px solid var(--line-soft); max-width:520px;
  }
  .panel-cred dt{font-size:10px; letter-spacing:.2em; text-transform:uppercase; color:var(--dim); padding-top:4px}
  .panel-cred dd{margin:0; font-size:14px; color:var(--ink)}
  .panel-actions{display:flex; align-items:center; gap:26px; flex-wrap:wrap; margin-top:38px}
  .watch{
    display:inline-block; color:var(--ink); text-decoration:none;
    font-size:10.5px; letter-spacing:.2em; text-transform:uppercase;
    border-bottom:1px solid var(--ink); padding-bottom:4px;
  }
  .watch:hover{color:var(--accent); border-color:var(--accent)}
  .save2{
    border:1px solid var(--line); background:none; color:var(--muted); cursor:pointer;
    font-size:10.5px; letter-spacing:.2em; text-transform:uppercase; padding:9px 16px; border-radius:100px;
    transition:color .3s var(--ease), border-color .3s var(--ease);
  }
  .save2:hover{color:var(--ink); border-color:var(--ink)}
  .save2[data-on="1"]{color:var(--ink); border-color:var(--ink)}

  :focus-visible{outline:1px solid var(--accent); outline-offset:4px}
  @media (prefers-reduced-motion:reduce){
    *{animation-duration:.001s !important; transition-duration:.001s !important}
  }
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="eyebrow micro">Personal archive</div>
    <h1 class="wordmark">
      <span class="lat" lang="en">Mayday</span>
      <span class="ar" lang="ar" dir="rtl">تغذية بصرية</span>
    </h1>
    <p class="sub">__COUNT__ works &nbsp;·&nbsp; __BATCHES__ batches &nbsp;·&nbsp; last updated <b>__UPDATED__</b></p>
  </header>

  <div class="controls">
    <div class="controls-in">
      <div class="tabs" id="tabs" role="tablist"></div>
      <div class="tools">
        <label class="sortwrap" for="sort"><span class="lbl">Sort</span>
          <select id="sort" aria-label="Sort works">
            <option value="batch">Batch</option>
            <option value="newest">Newest</option>
            <option value="oldest">Oldest</option>
            <option value="year">Year</option>
            <option value="title">Title</option>
            <option value="director">Director</option>
            <option value="editor">Editor</option>
          </select>
        </label>
        <div class="search"><input id="q" type="search" placeholder="Search" aria-label="Search a title or an editor"></div>
      </div>
    </div>
  </div>

  <main>
    <div id="list"></div>
    <div class="empty" id="empty" hidden></div>
    <div class="reach" id="reach-wrap" hidden>
      <a class="reach-btn" id="reach" href="sms:+19494909877">
        <span class="reach-dot" aria-hidden="true"></span>
        <span>Reach for ART</span>
        <svg class="reach-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>
      </a>
    </div>
  </main>

  <footer>
    <div>New batches get added to this page. The link never changes.</div>
    <div>__COUNT__ works &nbsp;·&nbsp; __UPDATED__</div>
  </footer>
</div>

<div class="panel" id="panel" hidden role="dialog" aria-modal="true" aria-label="Work">
  <div class="panel-bg" data-close></div>
  <div class="panel-inner">
    <button class="close" data-close aria-label="Close">Close</button>
    <div class="panel-still"><img id="p-img" alt=""></div>
    <div class="panel-kicker" id="p-kicker"></div>
    <h2 class="panel-title" id="p-title"></h2>
    <p class="panel-note" id="p-note"></p>
    <dl class="panel-cred">
      <dt>Director</dt><dd id="p-dir"></dd>
      <dt>Editor</dt><dd id="p-ed"></dd>
    </dl>
    <div class="panel-actions">
      <a class="watch" id="p-watch" href="#" target="_blank" rel="noopener noreferrer">Watch</a>
      <button class="save2" id="p-save" data-id="">Save for later</button>
    </div>
  </div>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
const VIDEOS = __DATA__;
const CATS = __CATS__;
const KEY = "inspo.saved.v1";
const SORT_KEY = "inspo.sort.v1";
const LATEST = Math.max(...VIDEOS.map(v => v.batch));
const BY_ID = Object.fromEntries(VIDEOS.map(v => [v.id, v]));

let saved = new Set();
try { saved = new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) {}
let savedSort = "batch";
try { savedSort = localStorage.getItem(SORT_KEY) || "batch"; } catch (e) {}
const SORTS = ["batch","newest","oldest","year","title","director","editor"];
if (!SORTS.includes(savedSort)) savedSort = "batch";
const state = { cat: "all", q: "", open: null, sort: savedSort };

const list = document.getElementById("list");
const tabs = document.getElementById("tabs");
const empty = document.getElementById("empty");
const toastEl = document.getElementById("toast");
const qEl = document.getElementById("q");
const sortEl = document.getElementById("sort");
const panel = document.getElementById("panel");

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
    .concat([["saved", "Watch later", saved.size]]);
  tabs.innerHTML = list.map(([k, label, n]) =>
    `<button class="tab" role="tab" data-cat="${k}" aria-selected="${state.cat === k}">${label}<span class="n">${String(n).padStart(2, "0")}</span></button>`
  ).join("");
}

function matches(v) {
  if (state.cat === "saved" && !saved.has(v.id)) return false;
  if (state.cat !== "all" && state.cat !== "saved" && v.category !== state.cat) return false;
  if (state.q) {
    const hay = [v.title, v.director.name, v.editor.name, v.country, v.type, v.year]
      .join(" ").toLowerCase();
    if (!hay.includes(state.q.toLowerCase())) return false;
  }
  return true;
}

const AR_RUN = /[\\u0600-\\u06FF\\u0750-\\u077F\\u08A0-\\u08FF\\uFB50-\\uFDFF\\uFE70-\\uFEFF]+(?:[ \\u00A0\\u060C\\u061B\\u061F\\u0640]*[\\u0600-\\u06FF\\u0750-\\u077F\\u08A0-\\u08FF\\uFB50-\\uFDFF\\uFE70-\\uFEFF]+)*/g;
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
function titleHtml(s) {
  return esc(s).replace(AR_RUN, m => `<bdi dir="rtl">${m}</bdi>`);
}

const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>';
const ICON_ON = '<svg viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/></svg>';

function num(n) { return String(n).padStart(2, "0"); }

function groupedView() { return state.sort === "batch" && state.cat === "all"; }

function card(v, i) {
  const on = saved.has(v.id);
  const kicker = [v.year, v.country, v.type].filter(Boolean).join(" &nbsp;·&nbsp; ");
  const img = v.thumb
    ? `<img src="${v.thumb}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display='none';this.parentNode.querySelector('.ph').hidden=false">`
    : "";
  return `<article class="card" style="animation-delay:${Math.min(i * 32, 420)}ms">
    <div class="frame">
      <button class="open" data-open="${v.id}" aria-label="Open ${esc(v.title)}">
        ${img}
        <span class="ph" hidden>${esc(v.title)}</span>
      </button>
      ${v.batch === LATEST ? '<span class="badge">New</span>' : ""}
      <button class="save" data-id="${v.id}" data-on="${on ? 1 : 0}" aria-pressed="${on}" aria-label="Save to watch later">${on ? ICON_ON : ICON}</button>
    </div>
    <div class="meta">
      <span class="idx">${num(i + 1)}</span>
      <div class="kicker">${kicker}</div>
      <button class="title" data-open="${v.id}" dir="auto">${titleHtml(v.title)}</button>
      <div class="cred">Editor <span dir="auto">${esc(v.editor.name)}</span></div>
      ${groupedView() ? "" : `<div class="batchline">Batch ${num(v.batch)} &nbsp;·&nbsp; ${v.batch_label}</div>`}
    </div>
  </article>`;
}

function sortYear(v) {
  const m = String(v.year).match(/(19|20)\d{2}/);
  return m ? +m[0] : 0;
}

function byName(a, b) {
  const na = /^Not credited/.test(a.name), nb = /^Not credited/.test(b.name);
  if (na !== nb) return na ? 1 : -1;
  return a.name.localeCompare(b.name, undefined, { sensitivity: "base" });
}

function sorted(items) {
  const out = items.slice();
  const pos = v => VIDEOS.indexOf(v);
  switch (state.sort) {
    case "newest":   out.sort((a, b) => b.batch - a.batch || pos(a) - pos(b)); break;
    case "oldest":   out.sort((a, b) => a.batch - b.batch || pos(a) - pos(b)); break;
    case "year":     out.sort((a, b) => sortYear(b) - sortYear(a) || b.batch - a.batch || pos(a) - pos(b)); break;
    case "title":    out.sort((a, b) => a.title.localeCompare(b.title)); break;
    case "director": out.sort((a, b) => byName(a.director, b.director) || a.title.localeCompare(b.title)); break;
    case "editor":   out.sort((a, b) => byName(a.editor, b.editor) || a.title.localeCompare(b.title)); break;
    default:         out.sort((a, b) => a.batch - b.batch || pos(a) - pos(b));
  }
  return out;
}

const REACH_NUMBER = "+19494909877";

function reachHref() {
  const label = state.cat === "all" ? "the archive" : (CATS.find(c => c[0] === state.cat) || [0, "this category"])[1];
  const msg = "Reach for ART: add a couple of new videos to " + label + ".";
  const sep = /Android/i.test(navigator.userAgent) ? "?body=" : "&body=";
  return "sms:" + REACH_NUMBER + sep + encodeURIComponent(msg);
}

function render() {
  const items = sorted(VIDEOS.filter(matches));
  const isEmpty = items.length === 0;
  empty.hidden = !isEmpty;
  list.hidden = isEmpty;

  if (isEmpty) {
    list.innerHTML = "";
    empty.innerHTML = state.cat === "saved"
      ? `<p>Nothing saved yet.</p><button class="link-btn" data-act="all">Back to all works</button>`
      : `<p>No results for that search.</p><button class="link-btn" data-act="reset">Clear search</button>`;
  } else if (groupedView()) {
    const batches = [...new Set(items.map(v => v.batch))].sort((a, b) => a - b);
    let n = 0;
    list.innerHTML = batches.map(b => {
      const g = items.filter(v => v.batch === b);
      return `<section class="group">
        <div class="group-head">
          <span class="group-n">Batch ${num(b)}</span>
          <span class="group-date">${g[0].batch_label}</span>
          <span class="group-count">${num(g.length)} ${g.length === 1 ? "work" : "works"}</span>
        </div>
        <div class="grid">${g.map(v => card(v, n++)).join("")}</div>
      </section>`;
    }).join("");
  } else {
    list.innerHTML = `<div class="grid">${items.map((v, i) => card(v, i)).join("")}</div>`;
  }
  const rw = document.getElementById("reach-wrap");
  const showReach = !isEmpty && state.cat !== "saved";
  rw.hidden = !showReach;
  if (showReach) document.getElementById("reach").href = reachHref();
  renderTabs();
}

function openPanel(id) {
  const v = BY_ID[id];
  if (!v) return;
  state.open = id;
  const img = document.getElementById("p-img");
  if (v.thumb) { img.src = v.thumb; img.style.display = "block"; } else { img.removeAttribute("src"); img.style.display = "none"; }
  img.alt = v.title;
  document.getElementById("p-kicker").innerHTML = [v.year, v.country, v.type].filter(Boolean).join(" &nbsp;·&nbsp; ");
  document.getElementById("p-title").innerHTML = titleHtml(v.title);
  document.getElementById("p-note").textContent = v.note || "";
  document.getElementById("p-dir").textContent = v.director.name;
  document.getElementById("p-ed").textContent = v.editor.name;
  const watch = document.getElementById("p-watch");
  watch.href = v.url;
  watch.textContent = v.platform === "youtube" ? "Watch on YouTube" : "Watch on Vimeo";
  const ps = document.getElementById("p-save");
  ps.dataset.id = id;
  ps.dataset.on = saved.has(id) ? "1" : "0";
  ps.textContent = saved.has(id) ? "Saved · remove" : "Save for later";
  panel.hidden = false;
  document.body.style.overflow = "hidden";
  panel.scrollTop = 0;
  document.querySelector(".close").focus({ preventScroll: true });
}

function closePanel() {
  panel.hidden = true;
  state.open = null;
  document.body.style.overflow = "";
}

function toggleSave(id) {
  if (saved.has(id)) { saved.delete(id); toast("Removed from watch later"); }
  else { saved.add(id); toast("Saved to watch later"); }
  persist();
  document.querySelectorAll(`.save[data-id="${id}"]`).forEach(b => {
    b.dataset.on = saved.has(id) ? "1" : "0";
    b.setAttribute("aria-pressed", saved.has(id));
    b.innerHTML = saved.has(id) ? ICON_ON : ICON;
  });
  const ps = document.getElementById("p-save");
  if (ps.dataset.id === id) {
    ps.dataset.on = saved.has(id) ? "1" : "0";
    ps.textContent = saved.has(id) ? "Saved · remove" : "Save for later";
  }
  renderTabs();
  if (state.cat === "saved") render();
}

tabs.addEventListener("click", e => {
  const b = e.target.closest(".tab");
  if (!b) return;
  state.cat = b.dataset.cat;
  render();
});

qEl.addEventListener("input", () => { state.q = qEl.value.trim(); render(); });

sortEl.value = state.sort;
sortEl.addEventListener("change", () => {
  state.sort = sortEl.value;
  try { localStorage.setItem(SORT_KEY, state.sort); } catch (e) {}
  render();
});

list.addEventListener("click", e => {
  const s = e.target.closest(".save");
  if (s) { e.preventDefault(); toggleSave(s.dataset.id); return; }
  const o = e.target.closest("[data-open]");
  if (o) { e.preventDefault(); openPanel(o.dataset.open); }
});

empty.addEventListener("click", e => {
  const b = e.target.closest("[data-act]");
  if (!b) return;
  if (b.dataset.act === "all") state.cat = "all";
  if (b.dataset.act === "reset") { state.q = ""; qEl.value = ""; }
  render();
});

document.getElementById("p-save").addEventListener("click", e => {
  const id = e.currentTarget.dataset.id;
  if (id) toggleSave(id);
});

panel.addEventListener("click", e => {
  if (e.target.closest("[data-close]")) closePanel();
});

document.addEventListener("keydown", e => {
  if (e.key === "Escape" && !panel.hidden) closePanel();
});

render();
</script>
</body>
</html>
"""


def main() -> None:
    batches = sorted({v["batch"] for v in VIDEOS})
    latest = max(batches)
    updated = next(v["batch_label"] for v in VIDEOS if v["batch"] == latest)
    html = (
        TEMPLATE.replace("__DATA__", json.dumps(VIDEOS, ensure_ascii=False))
        .replace("__CATS__", json.dumps(CATS, ensure_ascii=False))
        .replace("__COUNT__", str(len(VIDEOS)))
        .replace("__BATCHES__", str(len(batches)))
        .replace("__UPDATED__", updated)
    )
    out = HERE / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({len(html) // 1024} KB) - {len(VIDEOS)} works, {len(batches)} batches")


if __name__ == "__main__":
    main()
