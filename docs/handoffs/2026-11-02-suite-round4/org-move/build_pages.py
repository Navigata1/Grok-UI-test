#!/usr/bin/env python3
"""Builds the two Signal-enhanced pages from the owner's own shell (JOVRA SOTU v2) with a new theme."""
import re, json, sys, pathlib

SHELL = pathlib.Path(sys.argv[1]).read_text().split("\n")
OUT = pathlib.Path(sys.argv[2])

css = "\n".join(SHELL[4:349])  # <style> ... </style>
js_fail = "\n".join(SHELL[369:376])
js_main = "\n".join(SHELL[376:594])
cut = js_main.index("/* ---- hero:")
js_generic = js_main[:cut]

DARK = """:root,:root[data-mode="dark"]{
  color-scheme:dark;
  --bg:#090d15; --panel:#111827; --panel-2:#1a2436;
  --border:rgba(232,238,248,.1); --border-soft:rgba(232,238,248,.06); --grid:rgba(232,238,248,.035); --tick:rgba(232,238,248,.22);
  --text:#eef2f8; --muted:#b9c3d4; --dim:#a7b2c6;
  --a1:#ffb454; --a2:#7fd1ff;
  --good:#7fe0a8; --warn:#f6ca69; --bad:#ff9296; --info:#8ccdf0;
  --neutral:#6b7385; --cell-off:#273042; --dot-off:#364056;
  --hue-1:#3987e5; --hue-2:#d95926; --hue-3:#199e70; --hue-4:#c98500; --hue-5:#d55181; --hue-6:#008300; --hue-7:#9085e9;
  --tip-bg:#1a2436; --shadow:rgba(0,0,0,.5);
}"""
LIGHT = """:root[data-mode="light"]{
  color-scheme:light;
  --bg:#f2f4f8; --panel:#ffffff; --panel-2:#e2e7f0;
  --border:rgba(19,28,44,.13); --border-soft:rgba(19,28,44,.08); --grid:rgba(19,28,44,.045); --tick:rgba(19,28,44,.28);
  --text:#131c2c; --muted:#35425a; --dim:#44526b;
  --a1:#8a4a00; --a2:#1c5b82;
  --good:#1d6b40; --warn:#785000; --bad:#a32636; --info:#195f7d;
  --neutral:#838a98; --cell-off:#d7dce6; --dot-off:#c8cedb;
  --hue-1:#2a78d6; --hue-2:#eb6834; --hue-3:#1baf7a; --hue-4:#eda100; --hue-5:#e87ba4; --hue-6:#008300; --hue-7:#4a3aa7;
  --tip-bg:#ffffff; --shadow:rgba(30,35,50,.14);
}"""
css, n1 = re.subn(r':root,:root\[data-mode="dark"\]\{.*?\n\}', lambda m: DARK, css, count=1, flags=re.S)
css, n2 = re.subn(r':root\[data-mode="light"\]\{.*?\n\}', lambda m: LIGHT, css, count=1, flags=re.S)
# texture: timeline tracks (wide horizontal lanes, fine frame ticks)
css, n3 = re.subn(r'body::before\{[^}]*\}', lambda m: 'body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:100% 64px,24px 64px}', css, count=1)
assert n1 == n2 == n3 == 1, (n1, n2, n3)
css = css.replace("/* Signal enhanced shell · flagship-report", '/* Signal enhanced shell · flagship-report · theme "Edit Bay Signal"', 1)
css = css.replace("</style>", """
/* page additions */
.own-list{list-style:none;display:grid;gap:10px;margin-top:22px}
.own-list li{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:start;border:1px solid var(--border);border-radius:12px;padding:14px 16px;background:var(--panel)}
.own-list input{width:20px;height:20px;margin-top:3px;accent-color:var(--a1)}
.own-list label{font-size:14.5px;color:var(--muted);min-width:0}
.own-list label b{color:var(--text)}
.who{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--a1)}
td .mono,.card .mono,li .mono{overflow-wrap:anywhere}
.keep3{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));margin-top:26px}
.keep3 ul{margin:10px 0 0 18px;font-size:14.5px;color:var(--muted)}
.keep3 li{margin-bottom:8px}
.keep3 li b{color:var(--text)}
a.ref{color:var(--a1)}
.hero-content{padding-bottom:330px}
.hero .scroll-cue{display:none}
@media (max-width:700px){.hero-content{padding-bottom:270px}}
</style>""", 1)

HERO_JS = r"""
  /* ---- hero: one lane per repo, one clip per open pull request. Counts come from #hero-data; colors from the theme. ---- */
  var canvas = document.getElementById("hero-canvas"), hero = document.querySelector(".hero");
  var data = null;
  try { data = JSON.parse(document.getElementById("hero-data").textContent); } catch(e) { data = null; }
  if(!canvas || !canvas.getContext || !data || !data.tracks) return;
  var ctx = canvas.getContext("2d"), dpr = Math.min(window.devicePixelRatio || 1, 2);
  var W = 0, H = 0, t = 0, paused = still, visible = true, raf = 0;
  function size(){ W = canvas.clientWidth; H = canvas.clientHeight; canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  function rr(x, y, w, h, r){ ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  function draw(){
    ctx.clearRect(0, 0, W, H);
    var narrow = W < 700, n = data.tracks.length;
    var bottom = H - (narrow ? 118 : 100), laneH = narrow ? 22 : 34, top = bottom - n * laneH;
    var x0 = narrow ? 16 : 28, x1 = W - (narrow ? 16 : 28), span = x1 - x0;
    var maxClips = 1; data.tracks.forEach(function(tr){ maxClips = Math.max(maxClips, tr.clips.length); });
    var split = data.transfer ? x0 + span * 0.5 : x1, room = (data.transfer ? span * 0.5 : span) - 8;
    var cw = Math.min(narrow ? 30 : 64, room / maxClips - 6), ch = Math.min(laneH - 8, 26);
    ctx.lineWidth = 1;
    for(var i = 0; i < n; i++){
      var tr = data.tracks[i], y = top + i * laneH;
      ctx.strokeStyle = "rgba(" + palette.text + ",.10)"; ctx.beginPath(); ctx.moveTo(x0, y + laneH - 0.5); ctx.lineTo(x1, y + laneH - 0.5); ctx.stroke();
      for(var k = 0; k < tr.clips.length; k++){
        var kind = tr.clips[k], cx = x0 + k * (cw + 6), cy = y + (laneH - ch) / 2;
        var places = data.transfer ? [cx, split + 8 + k * (cw + 6)] : [cx];
        for(var p = 0; p < places.length; p++){
          var ghost = p === 1;
          rr(places[p], cy, cw, ch, 4);
          if(ghost){ ctx.setLineDash([3, 3]); ctx.strokeStyle = "rgba(" + palette.a2 + ",.55)"; ctx.stroke(); ctx.setLineDash([]); continue; }
          if(kind === "slice"){ ctx.fillStyle = "rgba(" + palette.a1 + ",.9)"; ctx.fill(); }
          else if(kind === "go"){ var pulse = paused ? 0.85 : 0.6 + 0.3 * Math.sin(t * 2.2); ctx.fillStyle = "rgba(" + palette.a2 + "," + pulse + ")"; ctx.fill(); }
          else if(kind === "prep"){ ctx.strokeStyle = "rgba(" + palette.a2 + ",.9)"; ctx.lineWidth = 1.5; ctx.stroke(); ctx.lineWidth = 1; }
          else if(kind === "hub"){ ctx.setLineDash([3, 3]); ctx.strokeStyle = "rgba(" + palette.a1 + ",.8)"; ctx.stroke(); ctx.setLineDash([]); }
          else { ctx.strokeStyle = "rgba(" + palette.text + ",.28)"; ctx.stroke(); }
        }
      }
    }
    if(data.transfer){
      ctx.setLineDash([6, 6]); ctx.strokeStyle = "rgba(" + palette.a1 + ",.7)"; ctx.beginPath(); ctx.moveTo(split, top - 10); ctx.lineTo(split, bottom + 6); ctx.stroke(); ctx.setLineDash([]);
    }
    var ph = x0 + ((paused ? 0.62 : (t * 0.035) % 1)) * span;
    ctx.strokeStyle = "rgba(" + palette.a1 + ",.85)"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(ph, top - 14); ctx.lineTo(ph, bottom + 6); ctx.stroke();
    ctx.fillStyle = "rgba(" + palette.a1 + ",.95)"; ctx.beginPath(); ctx.moveTo(ph - 6, top - 20); ctx.lineTo(ph + 6, top - 20); ctx.lineTo(ph, top - 10); ctx.closePath(); ctx.fill();
    ctx.lineWidth = 1;
  }
  var last = 0;
  function frame(now){ raf = 0; if(!last) last = now; t += Math.min(0.05, (now - last) / 1000); last = now; draw(); if(!paused && visible) raf = requestAnimationFrame(frame); }
  function kick(){ last = 0; if(!raf && !paused && visible) raf = requestAnimationFrame(frame); else draw(); }
  readPalette(); size(); draw(); kick();
  window.addEventListener("resize", function(){ size(); draw(); });
  window.addEventListener("signal-mode", function(){ readPalette(); draw(); });
  window.addEventListener("enhanced-report-motion", function(e){ paused = still || !!(e.detail && e.detail.paused); kick(); });
  document.addEventListener("visibilitychange", function(){ visible = !document.hidden; kick(); });
  if("IntersectionObserver" in window){ new IntersectionObserver(function(en){ visible = en[0].isIntersecting && !document.hidden; kick(); }).observe(canvas); }

  /* ---- owner checklist: remembered in this browser only ---- */
  Array.prototype.forEach.call(document.querySelectorAll(".own-list input[type=checkbox]"), function(box){
    var key = "signal-move:" + location.pathname + ":" + box.id;
    try { if(localStorage.getItem(key) === "1") box.checked = true; } catch(e) {}
    box.addEventListener("change", function(){ try { localStorage.setItem(key, box.checked ? "1" : "0"); } catch(e) {} });
  });
})();</script>"""

THEME = {"name": "Edit Bay Signal", "ethos": "An edit bay at night: slate desk, an amber tally light, and a timeline where every open pull request is a clip on its app's lane.",
  "defaultMode": "dark", "modeReason": "The subject is a video suite whose own apps open dark; light mode uses a paper-grey desk with the tally amber darkened to ink.",
  "personality": {"warm_cool": 0.45, "quiet_loud": 0.5, "organic_engineered": 0.8, "luminous_grounded": 0.6},
  "sources": [{"kind": "subject", "ref": "Video Editor timeline and review page", "note": "lanes, clips and a playhead as the unit of progress"},
              {"kind": "reference", "ref": "JOVRA State of the Union V2, Signal Edition", "note": "the owner's approved shell, re-themed rather than copied"}],
  "modes": {"dark": {"bg": "#090d15", "text": "#eef2f8", "a1": "#ffb454"}, "light": {"bg": "#f2f4f8", "text": "#131c2c", "a1": "#8a4a00"}}}

def page(title, kind, palette_id, brand, nav, hero, hero_data, sections, footer):
    navlinks = "".join('<a href="#s%d">%s</a>' % (i, n) for i, n in enumerate(nav))
    return "\n".join([
        '<title>%s</title><meta name="signal-kind" content="%s"><meta name="claude:viewport-fit-sides" content="cover">' % (title, kind),
        '<script>(function(){var DEFAULT_MODE="dark",m=DEFAULT_MODE;try{var v=localStorage.getItem("signal-mode:"+location.pathname);if(v==="dark"||v==="light")m=v;}catch(e){}document.documentElement.setAttribute("data-mode",m);})();</script>',
        css,
        '<noscript><style>.reveal{opacity:1!important;transform:none!important}</style></noscript>',
        '<script>document.documentElement.lang="en";document.body.classList.add("enhanced-report");document.body.setAttribute("data-enhanced-score","18");document.body.setAttribute("data-palette-id","%s");</script>' % palette_id,
        '<a class="skip-link" href="#report">Skip to report</a><div id="progress" aria-hidden="true"></div><nav class="top" aria-label="Report sections"><div class="nav-inner"><div class="brand">%s</div><div class="nav-links">%s</div><button class="mode-toggle" id="mode-toggle" type="button" aria-pressed="true" aria-label="Dark mode on. Switch to light mode"><i aria-hidden="true"></i> DARK</button></div></nav>' % (brand, navlinks),
        hero,
        '<script type="application/json" id="hero-data">%s</script><script type="application/json" id="theme-spec">%s</script><main id="report">' % (json.dumps(hero_data), json.dumps(THEME)),
        "\n".join(sections),
        '</main>', footer, '<div id="tip" role="status" aria-live="polite"></div>',
        js_fail, js_generic + HERO_JS])

def sec(i, label, h2, lede, body):
    return '<section id="s%d" aria-labelledby="h-s%d"><div class="wrap"><div class="sec-num">SECTION %02d / %s</div><h2 id="h-s%d">%s</h2><p class="sec-lede">%s</p>%s</div></section>' % (i, i, i, label, i, h2, lede, body)

exec(pathlib.Path(sys.argv[3]).read_text())
