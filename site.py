#!/usr/bin/env python3
"""Build index.html — the hanja notebook site (roots + words + sound map).

Usage: python3 site.py
Reads: roots.json, words.json, sounds.json   Writes: index.html (repo root)
"""
import json, os, html, datetime
TODAY = datetime.date.today().isoformat()

H = os.path.dirname(os.path.abspath(__file__))
load = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8"))
roots = load("roots.json")
words = load("words.json")
sounds = load("sounds.json") if os.path.exists(os.path.join(H, "sounds.json")) else []
if isinstance(sounds, dict):
    sounds = [sounds]

ACC = {r["no"]: r["accent"] for r in roots}
BY_CHAR = {r["char"]: r for r in roots}
DATE_TAG = {"work": "일 · work", "life": "살림 · life", "study": "공부 · study"}

# newest first
words = sorted(words, key=lambda w: w.get("date", ""), reverse=True)

css = """
:root{--bg:#0b1116;--panel:#121a23;--panel2:#16212c;--line:#22303f;--txt:#e9eff6;--mut:#8ea2b5;--acc:#5ec8a8}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(1200px 600px at 85% -10%,#14303a 0%,transparent 60%),var(--bg);color:var(--txt);
 font:16px/1.55 "Noto Sans KR",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-decoration:none}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px 80px}
/* top bar */
.bar{position:sticky;top:0;z-index:30;background:rgba(11,17,22,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar .in{max-width:1060px;margin:0 auto;padding:11px 20px;display:flex;align-items:center;gap:16px}
.logo{font-weight:700;letter-spacing:.02em;white-space:nowrap}
.logo span{color:var(--acc)}
.bar nav{margin-left:auto;display:flex;gap:14px;font-size:14px}
.bar nav a{color:var(--mut)}
.bar nav a:hover{color:var(--txt)}
/* hero */
.hero{padding:46px 0 26px}
.kick{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--acc);margin:0 0 12px}
h1{font-family:"Noto Serif KR",serif;font-weight:600;font-size:clamp(30px,6vw,50px);line-height:1.18;margin:0 0 14px}
h1 em{font-style:normal;color:var(--acc)}
.lede{color:var(--mut);max-width:60ch;margin:0 0 22px}
.search{display:flex;align-items:center;gap:10px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:13px 16px;max-width:620px}
.search:focus-within{border-color:var(--acc);box-shadow:0 0 0 3px rgba(94,200,168,.12)}
.search input{flex:1;background:none;border:0;outline:0;color:var(--txt);font-size:16px}
.search input::placeholder{color:#5d7085}
.stats{display:flex;gap:26px;margin:22px 0 0;padding:0;list-style:none;flex-wrap:wrap}
.stats b{display:block;font-size:26px;font-weight:700}
.stats span{color:var(--mut);font-size:13px}
/* sections */
section{padding-top:34px;scroll-margin-top:66px}
html{scroll-behavior:smooth}
.sh{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 12px;margin:0 0 14px}
.sh h2{font-family:"Noto Serif KR",serif;font-weight:600;font-size:22px;margin:0;white-space:nowrap;flex:0 0 auto}
.sh h2 small{color:var(--mut);font-weight:400;font-size:14px}
.sh p{color:var(--mut);font-size:14px;margin:0;flex:1 1 220px;min-width:0;overflow-wrap:anywhere}
/* sound map — compact card, click to zoom */
.maps{display:flex;flex-wrap:wrap;gap:14px}
/* same-sound groups: hanja that share one syllable */
.sg{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.sgrp{display:flex;align-items:center;flex-wrap:wrap;gap:6px;border:1px solid var(--line);border-radius:14px;padding:6px 10px}
.sgrp.on{border-color:#5ec8a8;background:#14202b}
.sgrp .sy{font-family:"Noto Serif KR",serif;font-size:20px;font-weight:700;line-height:1;background:none;border:0;padding:0;cursor:pointer}
.gchip{display:inline-flex;align-items:baseline;gap:5px;background:none;border:1px solid var(--line);border-radius:999px;padding:4px 10px;cursor:pointer;font-size:12px;color:var(--mut)}
.gchip b{font-size:16px;color:var(--c);font-family:"Noto Serif KR",serif}
.sgc{color:var(--mut);font-size:11px}
.sgt{color:var(--mut);font-size:12px;flex:1 0 100%}
.sub{margin:0 0 30px}
.sub.hide{display:none}
.subh{display:flex;align-items:baseline;flex-wrap:wrap;gap:2px 10px;margin:0 0 12px;padding:0 0 8px;border-bottom:1px solid var(--line)}
.subh .sbig{font-family:"Noto Serif KR",serif;font-size:26px;line-height:1;font-weight:700}
.subh h3{margin:0;font-size:17px;font-weight:600;white-space:nowrap}
.subh h3 small{color:#8ea2b5;font-weight:400;font-size:13px;margin-left:5px}
.subh .smean{color:#8ea2b5;font-size:13px}
.subh .subn{margin-left:auto;color:#8ea2b5;font-size:12px;border:1px solid var(--line);border-radius:999px;padding:1px 9px;white-space:nowrap}
.mapcard{display:block;width:min(300px,100%);background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:10px;
 color:var(--txt);font:inherit;text-align:left;cursor:zoom-in;transition:.16s}
.mapcard:hover{border-color:var(--acc);transform:translateY(-2px)}
.mapcard img{display:block;width:100%;border-radius:12px}
.mapcard .cap{display:flex;align-items:center;gap:8px;padding:10px 4px 2px;font-size:13px;color:var(--mut)}
.mapcard .cap b{font-family:"Noto Serif KR",serif;font-size:19px;color:var(--acc);font-weight:600}
/* roots */
.roots{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:12px}
.rc{position:relative;text-align:left;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px 12px 12px;
 color:var(--txt);cursor:pointer;transition:.16s;font:inherit}
.rc:hover{transform:translateY(-3px);border-color:var(--c)}
.rc .big{display:block;font-family:"Noto Serif KR",serif;font-size:44px;line-height:1;color:var(--c)}
.rc .syl{display:block;margin-top:8px;font-weight:700;font-size:15px}
.rc .syl small{color:var(--mut);font-weight:400;margin-left:4px}
.rc .mean{display:block;color:var(--mut);font-size:12px;line-height:1.35;margin-top:2px}
.rc .n{position:absolute;top:10px;right:10px;font-size:11px;color:var(--mut);border:1px solid var(--line);border-radius:20px;padding:1px 7px}
/* word chips */
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:2px 0 12px}
.chip{flex:0 0 auto;background:var(--panel);border:1px solid var(--line);color:var(--mut);border-radius:999px;padding:5px 11px;font:inherit;font-size:13px;cursor:pointer}
.chip b{color:var(--txt);font-weight:600;margin-right:6px;font-family:"Noto Serif KR",serif}
.chip.on{color:#0b1116;background:var(--c,var(--acc));border-color:transparent}
.chip.on b{color:#0b1116}
/* word cards */
.words{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px}
.w{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:16px 16px 14px;display:flex;flex-direction:column;gap:8px}
.w.hide{display:none}
.wtop{display:flex;align-items:flex-start;gap:8px}
.w h3{margin:0;font-size:24px;font-weight:700;letter-spacing:.01em}
.w .hj{font-family:"Noto Serif KR",serif;font-weight:500;font-size:20px;color:var(--mut);margin-left:6px;letter-spacing:.06em}
.tag{margin-left:auto;font-size:11px;color:var(--mut);border:1px solid var(--line);border-radius:20px;padding:2px 9px;white-space:nowrap}
.tag.new{color:var(--acc);border-color:rgba(94,200,168,.45)}
.en{color:var(--mut);font-size:14px;margin:0}
.parts{display:flex;flex-wrap:wrap;gap:6px}
.parts:empty{display:none}
.hj.nat{font-family:inherit;font-size:11px;letter-spacing:.02em;border:1px solid #2a3744;border-radius:6px;padding:1px 6px;vertical-align:2px}
.p{display:inline-flex;align-items:baseline;gap:6px;background:var(--panel2);border:1px solid var(--line);border-left:3px solid var(--c,var(--line));
 border-radius:8px;padding:3px 9px;font-size:13px;color:var(--mut)}
.p b{font-family:"Noto Serif KR",serif;font-weight:600;font-size:16px;color:var(--c,var(--txt))}
.us{margin:4px 0 0;font-size:15px;line-height:1.5}
.us mark{background:none;color:var(--txt);font-weight:700;border-bottom:2px solid var(--acc);padding-bottom:1px}
.usen{margin:0;color:var(--mut);font-size:13px}
.empty{color:var(--mut);padding:18px 0;display:none}
/* modal */
.modal{position:fixed;inset:0;z-index:50;background:rgba(4,8,12,.86);display:none;overflow:auto;padding:24px 16px}
.modal.on{display:block}
.mbox{max-width:880px;margin:0 auto;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:16px}
.mhead{display:flex;align-items:flex-start;gap:14px;margin-bottom:10px}
.mhead .big{font-family:"Noto Serif KR",serif;font-size:56px;line-height:1;color:var(--c)}
.mhead h3{margin:0;font-size:22px}
.mhead p{margin:2px 0 0;color:var(--mut);font-size:14px}
.x{margin-left:auto;background:none;border:1px solid var(--line);color:var(--mut);border-radius:10px;width:36px;height:36px;font-size:18px;cursor:pointer}
.mbox img{width:100%;max-height:62vh;object-fit:contain;background:#0b1116;border-radius:12px;margin:8px auto 12px;display:block}
.hook{margin:0 0 6px;font-size:15px}
.cav{margin:0 0 10px;color:#f0c67a;font-size:14px;background:rgba(240,198,122,.08);border:1px solid rgba(240,198,122,.25);border-radius:10px;padding:8px 12px}
.mwords{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.mwords li{border:1px solid var(--line);border-radius:10px;padding:8px 10px;font-size:14px}
.mwords b{font-size:16px}
.mwords span{color:var(--mut);font-size:12px;display:block}
.hsw{margin:0 0 0 auto;background:var(--panel);border:1px solid var(--line);color:var(--mut);border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer;white-space:nowrap}
.hsw.on{background:#5ec8a8;color:#0b1116;border-color:transparent;font-weight:600}
html.hjx .w h3{font-size:30px}
html.hjx .w h3 .hj{font-size:12px;font-weight:400;color:#6f8496;letter-spacing:0;opacity:.7;vertical-align:5px}
html.hjx .w h3 .hj.nat{font-size:10px;vertical-align:3px}
html.hjx .p b{font-size:11px;font-weight:400;color:#6f8496}
html.hjx .rc .big{font-size:20px;opacity:.6}
html.hjx .rc .syl{font-size:17px}
html.hjx .subh .sbig{font-size:15px;opacity:.55;font-weight:500}
html.hjx .chip b{font-size:11px;font-family:inherit;font-weight:500;color:var(--mut)}
html.hjx .chip.on b{color:#0b1116;opacity:.7}
html.hjx .gchip b{font-size:11px;font-family:inherit;font-weight:500;color:var(--mut)}
footer{margin-top:44px;padding-top:18px;border-top:1px solid var(--line);color:var(--mut);font-size:13px}
.rsel{display:none}
@media(max-width:760px){.chips{display:none}
.rsel{display:block;width:100%;margin:2px 0 14px;padding:10px 14px;border-radius:12px;background:var(--panel);border:1px solid var(--line);color:var(--txt);font:inherit;font-size:15px;appearance:none}}
@media(max-width:560px){.mwords{grid-template-columns:1fr}.bar nav a.hidem{display:none}
.sh p{flex-basis:100%}}
"""

def highlight(sentence, word):
    i = sentence.find(word)
    if i < 0:
        return html.escape(sentence)
    return html.escape(sentence[:i]) + "<mark>" + html.escape(word) + "</mark>" + html.escape(sentence[i + len(word):])

root_cards = []
for r in roots:
    n = sum(1 for w in words if r["char"] in w["hanja"])
    root_cards.append(f'''<button class="rc" style="--c:{r["accent"]}" data-root="{r["no"]}">
<span class="big">{r["char"]}</span><span class="n">{n}</span>
<span class="syl">{r["syl"]}<small>{r["rom"]}</small></span>
<span class="mean">{html.escape(r["mean"])}</span></button>''')

chips = ['<button class="chip on" data-f="all">전체 <b>all</b></button>']
for r in roots:
    chips.append(f'<button class="chip" style="--c:{r["accent"]}" data-f="{r["no"]}"><b>{r["char"]}</b>{r["syl"]} {html.escape(r["mean"].split(" · ")[0])}</button>')
rsel = ['<select class="rsel" id="rsel" aria-label="뿌리 고르기"><option value="all">전체 — 모든 단어</option>']
for r in roots:
    rsel.append(f'<option value="{r["no"]}">{r["char"]} {r["syl"]} · {html.escape(r["mean"].split(" · ")[0])}</option>')
rsel.append('</select>')
rsel = "".join(rsel)

cards = []
by_root = {r["no"]: [] for r in roots}
assigned = set()
for wi, w in enumerate(words):
    parts = "".join(
        f'<span class="p" style="--c:{ACC.get(p["root"], "#3a4c5e")}"><b>{p["ch"]}</b>{p["syl"]} · {html.escape(p["gloss"])}</span>'
        for p in w["parts"])
    rnos = ",".join(str(p["root"]) for p in w["parts"] if p.get("root"))
    ptxt = " ".join([w["ko"], w["hanja"], w["en"], w["usage"], w["usage_en"], " ".join(p["gloss"] for p in w["parts"])]).lower()
    new = '<span class="tag new">new</span>' if w.get("date") == TODAY else ""
    card = f'''<article class="w" data-roots="{rnos}" data-idx="{wi}" data-text="{html.escape(ptxt)}">
<div class="wtop"><h3>{w["ko"]}<span class="hj{"" if w["hanja"] else " nat"}">{w["hanja"] or "고유어"}</span></h3>{new}<span class="tag">{DATE_TAG.get(w["tag"], w["tag"])}</span></div>
<p class="en">{html.escape(w["en"])}</p>
<div class="parts">{parts}</div>
<p class="us">{highlight(w["usage"], w["ko"])}</p>
<p class="usen">{html.escape(w["usage_en"])}</p></article>'''
    cards.append(card)
    for p_ in w["parts"]:
        rno = p_.get("root")
        if rno in by_root:
            assigned.add(wi)
            if card not in by_root[rno]:
                by_root[rno].append(card)

sgrp = {}
for r in roots:
    sgrp.setdefault(r["syl"], []).append(r)
srows = []
chart_syls = {s0["syl"] for s0 in sounds}
for syl, rs in sgrp.items():
    if len(rs) < 2 and syl not in chart_syls:
        continue
    bx = "".join(f'<button class="gchip" style="--c:{r["accent"]}" data-s="{syl}" onclick="soundFilter(\'{syl}\')"><b>{r["char"]}</b><span>{r["name"]}</span></button>' for r in rs)
    srows.append(f'<div class="sgrp" data-s="{syl}"><button class="sy" style="color:{rs[0]["accent"]}" data-s="{syl}" onclick="soundFilter(\'{syl}\')">{syl}</button>{bx}<span class="sgc">{len(rs)} 글자</span></div>')
sgh = ('<div class="sg"><div class="sgt">같은 소리 한자 — 하나를 누르면 그 소리의 단어만</div>' + "".join(srows) + '</div>') if srows else ""

mapblock = ""
if sounds:
    mcards = "".join(
        f'''<button class="mapcard" onclick="openMap('{s0["rom"]}')"><img src="posters/chart-{s0["rom"]}.png" alt="{html.escape(s0["syl"])} sound map">
<div class="cap"><b>{html.escape(s0["syl"])}</b><span>{html.escape(s0["title"])} · 크게 보기</span></div></button>'''
        for s0 in sounds)
    mapblock = (f'''<div class="sub submap"><div class="subh"><span class="sbig" style="color:#5ec8a8">音</span>'''
        + '<h3>소리 지도 <small>같은 소리, 다른 글자</small></h3><span class="smean">한 소리에 여러 한자 — 누르면 크게</span>'
        + f'<span class="subn">{len(sounds)}</span></div><div class="maps">{mcards}</div>{sgh}</div>')

subs = []
for r in roots:
    cs = by_root.get(r["no"], [])
    if not cs:
        continue
    subs.append((len(cs), f'''<div class="sub" data-root="{r["no"]}"><div class="subh"><span class="sbig" style="color:{r["accent"]}">{r["char"]}</span><h3>{r["name"]} <small>{r["syl"]} · {r["rom"]}</small></h3><span class="smean">{html.escape(r["mean"])}</span><span class="subn">{len(cs)}</span></div><div class="words">{"".join(cs)}</div></div>'''))
left = [cards[i] for i in range(len(words)) if i not in assigned]
if left:
    nat_only = all(not w["hanja"] for w in words if w in [words[i] for i in range(len(words)) if i not in assigned])
    if nat_only:
        ttl, sm = "고유어", "한자가 없는 토박이말"
    else:
        ttl, sm = "기타", "한자 뿌리를 아직 안 단 단어 — 채팅으로 알려 주면 붙여 줍니다"
    subs.append((len(left), f'''<div class="sub" data-root="0"><div class="subh"><span class="sbig" style="color:#8ea2b5">·</span><h3>{ttl} <small>뿌리 미지정</small></h3><span class="smean">{sm}</span><span class="subn">{len(left)}</span></div><div class="words">{"".join(left)}</div></div>'''))
ordered = [h for _, h in sorted(subs, key=lambda x: (-x[0], x[1]))]
subs_html = (mapblock if mapblock else "") + "".join(ordered)

js = """
const ROOTS = __ROOTS__, WORDS = __WORDS__, SOUNDS = __SOUNDS__, SGRP = __SGRP__;
const cards=[...document.querySelectorAll('.w')], chips=[...document.querySelectorAll('.chip')];
let flt='all', q='';
function apply(){
  const seen=new Set();
  cards.forEach(c=>{
    const cr = c.dataset.roots.split(','), isS = flt.indexOf('s:')===0;
    const okF = flt==='all' || (isS ? (SGRP[flt.slice(2)]||[]).some(n=>cr.includes(String(n))) : cr.includes(flt));
    const okQ = !q || c.dataset.text.includes(q);
    const ok = okF&&okQ;
    c.classList.toggle('hide', !ok); if(ok) seen.add(c.dataset.idx);
  });
  document.querySelectorAll('.sub').forEach(s=>{
    if(s.classList.contains('submap')){ s.classList.toggle('hide', flt!=='all' && flt.indexOf('s:')!==0); return; }
    const vis=[...s.querySelectorAll('.w:not(.hide)')].length;
    s.classList.toggle('hide', vis===0);
    const n=s.querySelector('.subn'); if(n) n.textContent=vis;
  });
  document.getElementById('empty').style.display = seen.size? 'none':'block';
  document.getElementById('cnt').textContent = seen.size;
}
document.getElementById('q').addEventListener('input', e=>{ q=e.target.value.trim().toLowerCase(); apply(); });
chips.forEach(ch=>ch.addEventListener('click', ()=>{
  chips.forEach(x=>x.classList.remove('on')); ch.classList.add('on');
  flt = ch.dataset.f; document.getElementById('rsel').value=flt; apply();
  if(flt!=='all') document.getElementById('words').scrollIntoView({behavior:'smooth', block:'start'});
}));
function soundFilter(syl){
  const key='s:'+syl, on = flt!==key;
  flt = on ? key : 'all';
  chips.forEach(x=>x.classList.remove('on'));
  document.querySelectorAll('.sgrp').forEach(g=>g.classList.toggle('on', on && g.dataset.s===syl));
  document.getElementById('rsel').value = on ? '' : 'all';
  apply();
  if(on) document.getElementById('words').scrollIntoView({behavior:'smooth', block:'start'});
}
function setFilter(no){
  flt=String(no); chips.forEach(x=>x.classList.toggle('on', x.dataset.f===String(no))); document.getElementById('rsel').value=flt; apply();
}
document.getElementById('rsel').addEventListener('change', e=>{
  flt=e.target.value; chips.forEach(x=>x.classList.toggle('on', x.dataset.f===flt)); apply();
});
function openRoot(no){
  const r=ROOTS.find(x=>x.no===no); if(!r) return;
  const ws=WORDS.filter(w=>w.hanja.includes(r.char));
  document.getElementById('mbox').innerHTML =
   `<div class="mhead" style="--c:${r.accent}"><span class="big">${r.char}</span>
    <div><h3>${r.name} <span style="color:#8ea2b5;font-size:15px">${r.syl} · ${r.rom}</span></h3><p>${r.mean}</p></div>
    <button class="x" onclick="closeM()">✕</button></div>
    <img src="posters/${String(r.no).padStart(2,'0')}-${r.rom}.png" alt="${r.char}">
    <p class="hook">${r.hook}</p>${r.caveat?`<p class="cav">${r.caveat}</p>`:''}
    <ul class="mwords">${ws.map(w=>`<li><b>${w.ko}</b> ${w.hanja}<span>${w.en}<br>${w.usage}</span></li>`).join('')}</ul>`;
  document.getElementById('modal').classList.add('on'); document.body.style.overflow='hidden';
  history.replaceState(null,'','#r'+no);
  document.getElementById('modal').dataset.focus=true;
}
function closeM(){ document.getElementById('modal').classList.remove('on'); document.body.style.overflow=''; history.replaceState(null,'','#'); }
function openMap(rom){
  const s = SOUNDS.find(x=>x.rom===rom) || SOUNDS[0]; if(!s) return;
  document.getElementById('mbox').innerHTML = `<div class="mhead"><div><h3>소리 지도 · ${s.syl}</h3><p>${s.title} — ${s.sub}</p></div><button class="x" onclick="closeM()">✕</button></div>
   <img src="posters/chart-${s.rom}.png" alt="${s.syl} sound map">`;
  document.getElementById('modal').classList.add('on'); document.body.style.overflow='hidden';
}
document.getElementById('modal').addEventListener('click', e=>{ if(e.target.id==='modal') closeM(); });
document.addEventListener('keydown', e=>{ if(e.key==='Escape') closeM(); });
document.querySelectorAll('.rc').forEach(b=>b.addEventListener('click', ()=>openRoot(+b.dataset.root)));
apply();
const hsw=document.getElementById('hsw');
function setHjx(on){
  document.documentElement.classList.toggle('hjx',on);
  hsw.classList.toggle('on',on);
  hsw.textContent = on? '한자 크게':'한자 작게';
  hsw.setAttribute('aria-pressed', on? 'true':'false');
  try{ localStorage.setItem('hjx', on? '1':'0'); }catch(e){}
}
hsw.addEventListener('click', ()=>setHjx(!document.documentElement.classList.contains('hjx')));
try{ setHjx(localStorage.getItem('hjx')!=='0'); }catch(e){ setHjx(true); }
"""
js = js.replace("__ROOTS__", json.dumps([{k: r[k] for k in ("no","char","name","syl","rom","mean","accent","hook","caveat")} for r in roots], ensure_ascii=False))
js = js.replace("__WORDS__", json.dumps([{"ko": w["ko"], "hanja": w["hanja"], "en": w["en"], "usage": w["usage"]} for w in words], ensure_ascii=False))
js = js.replace("__SOUNDS__", json.dumps([{k: s[k] for k in ("syl", "rom", "title", "sub")} for s in sounds], ensure_ascii=False))
js = js.replace("__SGRP__", json.dumps({syl: [r["no"] for r in rs] for syl, rs in sgrp.items()}, ensure_ascii=False))

doc = f"""<!doctype html>
<html lang="ko" translate="no" class="notranslate"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google" content="notranslate">
<title>한자 어근 노트 · Korean roots</title>
<meta name="description" content="회의실에서 만난 한자어를 뿌리 글자로 쪼개서 기록하는 노트.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="bar"><div class="in"><div class="logo">한자 <span>어근</span> 노트</div>
<nav><a href="#roots">뿌리</a><a href="#words">단어</a></nav></div></div>
<div class="wrap">
<div class="hero"><p class="kick">현대자동차 · 김세인 · 2026</p>
<h1>글자 하나로<br><em>낯선 단어</em>를 읽습니다</h1>
<p class="lede">회의실과 이메일에서 만난 단어를 뿌리 글자(hanja root)로 쪼개어 기록합니다. 같은 소리라도 글자가 다르면 뜻이 다르다 — 그 차이를 여기에 모읍니다.</p>
<div class="search">🔎<input id="q" placeholder="복사, 寫, entrance, 팀장님…" autocomplete="off"></div>
<ul class="stats"><li><b>{len(roots)}</b><span>뿌리 글자</span></li><li><b>{len(words)}</b><span>단어</span></li><li><b>{len(sounds)}</b><span>소리 지도</span></li><li><b>{sum(1 for w in words if w.get('date')==TODAY)}</b><span>오늘 추가</span></li></ul>
</div>
<section id="roots"><div class="sh"><h2>뿌리</h2><p>누르면 포스터와 단어가 열립니다</p></div><div class="roots">{''.join(root_cards)}</div></section>
<section id="words"><div class="sh"><h2>단어 <small style="color:#8ea2b5;font-weight:400;font-size:14px"><span id="cnt">{len(words)}</span>개</small></h2><button class="hsw" id="hsw" aria-pressed="false" type="button">한자 작게</button><p>뿌리로 거르고, 위에서 검색</p></div>
<div class="chips">{''.join(chips)}</div>{rsel}
<div class="subs">{subs_html}</div><p class="empty" id="empty">찾는 단어가 아직 없습니다. 채팅으로 보내면 여기에 추가됩니다.</p></section>
<footer>채팅에 <b>단어 + 한자</b>(예: <code>전송 傳送</code>)를 보내면, 뿌리·뜻·오늘의 문장과 함께 이 목록에 들어옵니다. · <a href="roots.md">roots.md</a></footer>
</div>
<div class="modal" id="modal"><div class="mbox" id="mbox"></div></div>
<script>{js}</script></body></html>"""

open(os.path.join(H, "index.html"), "w", encoding="utf-8").write(doc)
print("index.html", len(doc), "chars;", len(roots), "roots,", len(words), "words")
