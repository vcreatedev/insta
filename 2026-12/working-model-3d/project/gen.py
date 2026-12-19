"""Builds proj/index.html: Three.js reel + DOM overlay (karaoke captions, V busts, end logo)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'proj')
END = 58.6
W = json.load(open(os.path.join(D, 'words.json')))
KEY = {('ekkuva', 0), ('quotation', 0), ('reasonable', 0), ('office', 0), ('salaries', 0), ('expenses', 0), ('developers', 0),
       ('laptop', 0), ('servers', 0), ('databases', 0), ('hosting', 0), ('effort', 0), ('profit', 0), ('payment', 0), ('create', 0)}
seen = {}
for w in W:
    n = ''.join(ch for ch in w['w'].lower() if ch.isalpha())
    c = seen.get(n, 0); seen[n] = c + 1
    w['k'] = 1 if (n, c) in KEY else 0
# caption groups: per chunk, split to <= 24 chars
groups, cur, cc = [], [], None
def flush():
    global cur
    if cur: groups.append(cur); cur = []
for i, w in enumerate(W):
    if w['c'] != cc: flush(); cc = w['c']
    if cur and len(' '.join(W[j]['w'] for j in cur + [i])) > 24: flush()
    cur.append(i)
flush()
G = [{'s': W[g[0]]['s'], 'i': g} for g in groups]

html = f'''<!doctype html><html><head><meta charset="utf-8">
<title>Vee Create working model</title>
<style>
@font-face {{ font-family:'IDisp'; font-weight:900; src:url('assets/fonts/InterDisplay-Black.otf') format('opentype'); }}
@font-face {{ font-family:'IDisp'; font-weight:700; src:url('assets/fonts/InterDisplay-Bold.otf') format('opentype'); }}
@font-face {{ font-family:'IDisp'; font-weight:800; src:url('assets/fonts/InterDisplay-Bold.otf') format('opentype'); }}
@font-face {{ font-family:'ISemi'; font-weight:600; src:url('assets/fonts/Inter-SemiBold.otf') format('opentype'); }}
html,body{{margin:0;width:1080px;height:1920px;background:#15161a;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
canvas{{position:absolute;inset:0;width:1080px;height:1920px}}
#cap{{position:absolute;left:50px;right:50px;top:236px;height:100px;display:flex;justify-content:center;align-items:center;white-space:nowrap;
  font-family:'IDisp';font-weight:700;font-size:62px;letter-spacing:-.01em;z-index:33}}
#cap .w{{position:relative;display:inline-block;margin:0 .14em;color:#5f646e;padding:2px 8px}}
#cap .w.on{{color:#ffffff}} #cap .w.past{{color:#d9dce2}}
#cap .w.kb::before{{content:'';position:absolute;inset:-2px 0;border:2.5px solid #3867FF;border-radius:4px;opacity:0}}
#cap .w.kb.on::before,#cap .w.kb.past::before{{opacity:1}}
#cap .w.kb i{{position:absolute;width:11px;height:11px;background:#fff;border:2.5px solid #3867FF;opacity:0}}
#cap .w.kb.on i,#cap .w.kb.past i{{opacity:1}}
#cap i.a{{left:-6px;top:-8px}} #cap i.b{{right:-6px;top:-8px}} #cap i.c{{left:-6px;bottom:-8px}} #cap i.d{{right:-6px;bottom:-8px}}
#shade{{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(#15161a 0%,#15161af2 50%,#15161a00 100%);z-index:10}}
.bust{{position:absolute;left:150px;bottom:-30px;width:780px;height:780px;opacity:0;z-index:15;transform-origin:50% 100%}}
#fade{{position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,#1d1f25,#0e0f12 70%);opacity:0;z-index:30}}
#logo{{position:absolute;left:240px;width:600px;top:860px;opacity:0;z-index:31}}
#tagl{{position:absolute;left:0;right:0;top:1030px;text-align:center;font-family:'ISemi';font-size:46px;color:#c9cdd5;opacity:0;z-index:31}}
#tagl b{{font-family:'IDisp';font-weight:800;color:#fff}}
</style>
<script type="importmap">{{"imports":{{"three":"./assets/lib/three.module.js"}}}}</script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<canvas id="c" width="1080" height="1920"></canvas>
<div id="shade"></div>
<div id="cap"></div>
<img class="bust" id="b-thinking" src="assets/v-thinking.png">
<img class="bust" id="b-laughing" src="assets/v-laughing.png">
<img class="bust" id="b-wink" src="assets/v-wink.png">
<div id="fade"></div>
<img id="logo" src="assets/logo-white.png">
<div id="tagl"><b>Manchi website.</b> Reasonable pricing.</div>
</div>
<script>window.REEL_END={END};window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};</script>
<script type="module">
import {{ build }} from './assets/reel.js';
const W={json.dumps([[w['w'], w['s'], w['e'], w['k']] for w in W])};
const G={json.dumps(G)};
const cap=document.getElementById('cap');
const cl=x=>Math.min(1,Math.max(0,x)), bo=x=>{{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);}};
let gi=-1, spans=[];
function caption(t){{
  let g=-1; for(let i=0;i<G.length;i++) if(G[i].s-0.06<=t) g=i;
  if(t>56.0+1.55) g=-1;
  if(g!==gi){{ gi=g; cap.innerHTML=''; spans=[];
    if(g>=0) for(const i of G[g].i){{ const s=document.createElement('span'); s.className='w'+(W[i][3]?' kb':''); s.textContent=W[i][0];
      if(W[i][3]) for(const c of 'abcd'){{ const e=document.createElement('i'); e.className=c; s.appendChild(e); }}
      cap.appendChild(s); spans.push([s,i]); }}
    cap.style.fontSize='62px'; let fs=62; while(cap.scrollWidth>980&&fs>46){{fs-=2;cap.style.fontSize=fs+'px';}}
  }}
  for(const [s,i] of spans){{ const on=t>=W[i][1]&&(t<W[i][2]+.02); s.classList.toggle('on',on); s.classList.toggle('past',!on&&t>=W[i][2]); }}
  const a=g>=0?cl((t-(G[g].s-0.06))/0.12):0; cap.style.opacity=a; cap.style.transform=`translateY(${{(1-a)*10}}px)`;
}}
function bust(id,t,a,b){{ const e=document.getElementById(id); const i=cl((t-a)/.2), o=1-cl((t-b)/.12); const on=t>=a&&t<b+.12;
  e.style.opacity=on?Math.min(i*3,1)*o:0; e.style.transform=`translateY(${{(1-Math.min(1,i))*60}}px) scale(${{.92+.08*bo(i)}})`; }}
function overlay(t){{
  caption(t); bust('b-thinking',t,4.30,5.33); bust('b-laughing',t,44.99,46.9); bust('b-wink',t,46.9,48.45);
  const f=cl((t-56.15)/.3); document.getElementById('fade').style.opacity=f;
  const l=cl((t-56.45)/.28); const lg=document.getElementById('logo'); lg.style.opacity=l; lg.style.transform=`scale(${{.9+.1*bo(l)}})`;
  const tg=cl((t-56.85)/.25); const tl=document.getElementById('tagl'); tl.style.opacity=tg; tl.style.transform=`translateY(${{(1-tg)*18}}px)`;
}}
window.__hf.buildReady.scene=(async()=>{{
  await Promise.all(['900 60px IDisp','700 60px IDisp','600 40px ISemi'].map(f=>document.fonts.load(f)));
  const render=await build(document.getElementById('c'));
  const go=t=>{{render(t);overlay(t);}};
  window.addEventListener('hf-seek',e=>go(e.detail.time)); go(0);
}})();
</script></body></html>'''
open(os.path.join(P, 'index.html'), 'w').write(html)
print('groups', len(G), 'keys', sum(w['k'] for w in W))
