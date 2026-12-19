"""Builds proj/index.html: Three.js reel + DOM overlay (karaoke captions, V busts, end logo)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'proj')
END = 25.4
W = json.load(open(os.path.join(D, 'words.json')))
KEY = {('aaru', 0), ('vela', 0), ('six', 0), ('bookings', 0), ('four', 0), ('websites', 0)}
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
<title>VCreate 6000 offer update</title>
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

#scrim{{position:absolute;inset:0;background:#0e0f12;opacity:0;z-index:12}}
.pill{{position:absolute;left:50%;top:410px;transform:translateX(-50%);white-space:nowrap;padding:18px 40px;border-radius:999px;font-family:'IDisp';font-weight:800;font-size:58px;color:#fff;opacity:0;z-index:25;box-shadow:0 18px 40px -16px #000}}
.pill.blue{{background:#3867FF}} .pill.dark{{background:#24262c;border:3px solid #3867FF}} .pill b{{color:#9fb4ff}}
.cnt{{position:absolute;top:1300px;width:420px;height:230px;border-radius:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;z-index:25;font-family:'IDisp'}}
.cnt b{{font-size:130px;font-weight:900;line-height:1}} .cnt span{{font-size:44px;font-weight:800;letter-spacing:.06em;margin-top:6px}}
.cnt.green{{left:85px;background:#22B573;color:#fff}} .cnt.orange{{left:575px;background:#1d1f24;border:5px solid #FF8A3D;color:#fff}} .cnt.orange b{{color:#FF8A3D}}
#num{{position:absolute;left:56px;right:56px;top:600px;height:260px;border-radius:44px;background:#1b1d22;border:4px solid #3867FF;display:flex;align-items:center;gap:34px;padding:0 44px;opacity:0;z-index:26;box-shadow:0 30px 70px -20px #000,0 0 60px -10px #3867FF88}}
#num .ic{{width:130px;height:130px;border-radius:50%;background:#22B573;display:grid;place-items:center;flex:none}} #num .ic svg{{width:80px;height:80px;fill:#fff}}
#num small{{display:block;font-family:'ISemi';font-size:44px;color:#9fb4ff}} #num b{{display:block;font-family:'IDisp';font-weight:900;font-size:76px;color:#fff;letter-spacing:0;white-space:nowrap;font-variant-numeric:tabular-nums}}
#thanks{{position:absolute;left:0;right:0;top:420px;text-align:center;font-family:'IDisp';font-weight:800;font-size:66px;color:#fff;opacity:0;z-index:26}}
#thanks em{{font-style:normal;color:#9fb4ff}}
#logo{{position:absolute;left:300px;width:480px;top:395px;opacity:0;z-index:31}}
#endrow{{position:absolute;left:0;right:0;top:925px;display:flex;justify-content:center;gap:22px;opacity:0;z-index:26}}
.pill2{{padding:14px 30px;border-radius:999px;font-family:'IDisp';font-weight:800;font-size:46px;color:#fff;white-space:nowrap}} .pill2.blue{{background:#3867FF}} .pill2.orange{{background:#1d1f24;border:4px solid #FF8A3D}}
</style>
<script type="importmap">{{"imports":{{"three":"./assets/lib/three.module.js"}}}}</script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<canvas id="c" width="1080" height="1920"></canvas>
<div id="shade"></div>
<div id="cap"></div>
<div id="scrim"></div>
<img class="bust" id="b-happy" src="assets/v-happy.png">
<img class="bust" id="b-excited" src="assets/v-excited.png">
<img class="bust" id="b-heart" src="assets/v-heart-hands.png">
<div class="pill blue" id="p-offer">₹6,000 Website Offer</div>
<div class="pill dark" id="p-ten">First <b>10</b> bookings only</div>
<div class="pill blue" id="p-prem">Premium website • ₹6,000</div>
<div class="cnt green" id="c-six"><b>6</b><span>BOOKED</span></div>
<div class="cnt orange" id="c-four"><b>4</b><span>SLOTS LEFT</span></div>
<div id="num"><div class="ic"><svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg></div>
 <div class="tx"><small>Call now</small><b>+91 63636 04062</b></div></div>
<div id="thanks">Thank you for <em>trusting us</em> ♥</div>
<img id="logo" src="assets/logo-white.png">
<div id="endrow"><span class="pill2 blue">₹6,000 Website Offer</span><span class="pill2 orange">4 slots left</span></div>
</div>
<script>window.REEL_END={END};window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};</script>
<script type="module">
import {{ build }} from './assets/offer.js';
const W={json.dumps([[w['w'], w['s'], w['e'], w['k']] for w in W])};
const G={json.dumps(G)};
const cap=document.getElementById('cap');
const cl=x=>Math.min(1,Math.max(0,x)), bo=x=>{{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);}};
let gi=-1, spans=[];
function caption(t){{
  let g=-1; for(let i=0;i<G.length;i++) if(G[i].s-0.06<=t) g=i;
  if(t>23.15) g=-1;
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
function fadeEl(id,t,a,b,dy=14){{ const e=document.getElementById(id); const i=cl((t-a)/.2), o=1-cl((t-b)/.15); const v=(t>=a&&t<b+.15)?i*o:0; e.style.opacity=v; return [e,i]; }}
function overlay(t){{
  caption(t); bust('b-happy',t,0,3.68); bust('b-excited',t,3.68,5.45); bust('b-heart',t,19.04,99);
  for(const [id,a,b] of [['p-offer',1.7,5.45],['p-ten',5.9,12.45],['p-prem',12.6,16.05]]){{ const [e,i]=fadeEl(id,t,a,b); e.style.transform=`translateX(-50%) scale(${{.85+.15*bo(i)}})`; }}
  for(const [id,a] of [['c-six',9.55],['c-four',10.45]]){{ const [e,i]=fadeEl(id,t,a,12.45); e.style.transform=`translateY(${{(1-i)*40}}px) scale(${{.9+.1*bo(i)}})`; }}
  {{ const [e,i]=fadeEl('num',t,16.2,99); e.style.transform=`scale(${{.92+.08*bo(i)}})`; }}
  {{ const [e,i]=fadeEl('thanks',t,19.1,22.15); e.style.transform=`translateY(${{(1-i)*20}}px)`; }}
  {{ const [e,i]=fadeEl('logo',t,22.25,99); e.style.transform=`scale(${{.9+.1*bo(i)}})`; }}
  {{ const [e,i]=fadeEl('endrow',t,22.45,99); e.style.transform=`translateY(${{(1-i)*20}}px)`; }}
  document.getElementById('scrim').style.opacity=.5*cl((t-19.0)/.25);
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
