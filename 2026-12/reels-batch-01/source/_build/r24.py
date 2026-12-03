from lib import *
R = 'r24'
DUR = 31.4
L = lambda i: lt(R, i)

css = """
body{background:#FFFFFF}
#bg{position:absolute;inset:0;background:#FFFFFF}
.h{position:absolute;color:#111}
.mute{color:#62666D}
.blue{color:#3867FF}
#sbar{position:absolute;left:100px;top:650px;width:880px;height:110px;border-radius:55px;background:#fff;border:2px solid #E3E5E9;box-shadow:0 14px 40px rgba(17,17,17,.10);display:flex;align-items:center;gap:22px;padding:0 36px;font:500 40px Inter;color:#111}
.res{position:absolute;left:100px;width:880px;border-radius:26px;background:#fff;border:2px solid #E3E5E9;overflow:hidden;padding:14px 30px}
.rn{font:700 32px Inter;color:#111;line-height:1.2}
.ru{font:500 28px Inter;color:#62666D;margin-top:2px;line-height:1.2}
.rph{position:absolute;right:30px;top:32px;display:flex;align-items:center;gap:10px;font:600 28px Inter;color:#62666D;opacity:0}
.xrow{display:flex;gap:16px;align-items:center;font:700 30px Inter;color:#111;padding:12px 18px;border-radius:14px}
.thumb{width:140px;height:96px;border-radius:12px;background:#E3E5E9}
.mini{position:absolute;width:250px;height:170px;border-radius:18px;background:#fff;border:2px solid #E3E5E9;padding:14px}
.mini i{display:block;height:22px;border-radius:6px;background:#EEF0F3;margin-bottom:10px}
.mini i.on{height:56px;background:#DCE4FF;border:2px solid #3867FF}
.portal{position:absolute;width:250px;height:250px;border-radius:50%;overflow:hidden;background:#F3F4F6;border:6px solid #fff;box-shadow:0 20px 50px rgba(17,17,17,.16)}
.portal img{position:absolute;left:-10px;top:10px;width:270px}
.mcard{position:absolute;top:360px;width:400px;height:360px;border-radius:30px;border:2px solid #E3E5E9;background:#fff;padding:34px;box-shadow:0 20px 50px rgba(17,17,17,.08)}
"""

body = ['<div id="bg"></div>']
js = []
S = lambda *a, **k: body.append(scene(*a, **k))

# ---------- A: hook + search (0 - 3.35)
aE = 3.35
S('sa', 0, aE, f"""
<div class="h disp" id="a1" style="left:100px;top:300px;width:880px;font-size:78px;line-height:1.02">Customers mee business ni <span class="blue">compare</span> chesthunnaru.</div>
<div id="sbar">{icon('search',46,'#111',2.2)}<span id="q"></span><span id="qc" style="width:3px;height:46px;background:#3867FF;display:inline-block"></span></div>
<div class="h" id="a2" style="left:140px;top:680px;font:600 30px Inter;color:#62666D;opacity:0">Search results for "interior designer near me"</div>
""")
q = 'interior designer near me'
t0 = 0.5
for k in range(1, len(q) + 1):
    js.append(f'tl.set("#q",{{textContent:"{q[:k]}"}},{round(t0 + k * 0.05, 3)});')
tq = t0 + len(q) * 0.05
js += [
 'tl.fromTo("#a1",{opacity:1,y:0},{opacity:1,y:0,duration:.01},0);',
 f'tl.fromTo("#qc",{{opacity:1}},{{opacity:0,duration:.01,repeat:5,yoyo:true,repeatDelay:.3}},{tq});',
 f'tl.fromTo("#sbar",{{scale:1}},{{scale:.97,duration:.08,yoyo:true,repeat:1}},{wt(R,"search")});',
 f'tl.to("#a1",{{opacity:0,y:-60,filter:"blur(8px)",duration:.3,ease:"power3.in"}},{aE-0.4});',
 f'tl.to("#sbar",{{y:-240,scale:.8,opacity:0,duration:.35,ease:"power3.in"}},{aE-0.35});',
]

# ---------- B/C: results (3.35 - 13.1)
bS, bE = aE, 13.05
names = [('Studio One Interiors', 'studioone.in'), ('Design Nest', 'designnest.in'), ('Home Craft Works', 'homecraft.in'), ('Space Makers', 'spacemakers.in')]
ys = [370, 486, 602, 718]
cards = ''
for i, (n, u) in enumerate(names):
    extra = ''
    if i == 1:
        extra = f"""
  <div id="xp" style="margin-top:22px;display:flex;flex-direction:column;gap:12px">
    <div class="xrow" id="x1">{icon('layout',36,'#111',2)}Services<span style="font:500 26px Inter;color:#62666D;margin-left:auto">Kitchens · Bedrooms · Offices</span></div>
    <div class="xrow" id="x2">{icon('image',36,'#111',2)}Previous work<span style="margin-left:auto;display:flex;gap:10px"><i class="thumb" style="display:block;width:90px;height:60px"></i><i class="thumb" style="display:block;width:90px;height:60px;background:#D5D9E0"></i><i class="thumb" style="display:block;width:90px;height:60px;background:#C9D3F5"></i></span></div>
    <div class="xrow" id="x3">{icon('star',36,'#111',2)}Reviews<span style="margin-left:auto;display:flex;gap:4px;color:#3867FF">{''.join(icon('star',30,'#3867FF',2) for _ in range(5))}</span></div>
  </div>"""
    cards += f'<div class="res" id="rc{i}" style="top:{ys[i]}px;height:106px"><div class="rn">{n}</div><div class="ru">{u}</div><div class="rph" id="rp{i}">{icon("phonecall",28,"#62666D",2)}98XXX XXXXX</div>{extra}</div>'
S('sb', bS, bE, f"""
<div class="h disp" id="b1" style="left:100px;top:300px;font-size:46px;opacity:0"><span class="blue">4</span> businesses</div>
{cards}
<div class="h" id="b2" style="left:600px;width:380px;text-align:right;top:312px;font:700 28px Inter;color:#62666D;opacity:0">Sample results</div>
""")
js.append(f'tl.fromTo("#b1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{L(1)[0]});')
for i in range(4):
    js.append(f'tl.fromTo("#rc{i}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{wt(R,"businesses")-0.3+i*0.14});')
tok = wt(R, 'okari')
js += [
 f'tl.fromTo("#rc1",{{height:106,borderColor:"#E3E5E9"}},{{height:360,borderColor:"#3867FF",duration:.55,ease:"expo.inOut"}},{tok});',
 f'tl.fromTo("#rc2",{{y:0}},{{y:254,duration:.55,ease:"expo.inOut",immediateRender:false}},{tok});',
 f'tl.fromTo("#rc3",{{y:0}},{{y:254,duration:.55,ease:"expo.inOut",immediateRender:false}},{tok});',
 f'tl.fromTo("#b2",{{opacity:0}},{{opacity:1,duration:.3}},{tok+0.3});',
]
for k, key in enumerate(['services', 'previous', 'reviews']):
    t = wt(R, key)
    js.append(f'tl.fromTo("#x{k+1}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{t-0.1});')
    js.append(f'tl.fromTo("#x{k+1}",{{backgroundColor:"rgba(220,228,255,1)"}},{{backgroundColor:"rgba(220,228,255,0)",duration:.9,immediateRender:false}},{t+0.25});')
# others: only a phone number
tmg = wt(R, 'migatha')
for i in (0, 2, 3):
    js.append(f'tl.to("#rc{i} .ru",{{opacity:0,duration:.2}},{tmg});')
    js.append(f'tl.fromTo("#rp{i}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.3,ease:"expo.out"}},{wt(R,"contact")});')
    js.append(f'tl.to("#rc{i}",{{opacity:.55,duration:.3}},{wt(R,"number")});')
js.append(f'tl.to("#rc1",{{scale:1.03,boxShadow:"0 24px 60px rgba(56,103,255,.25)",duration:.4,ease:"expo.out"}},{wt(R,"number")});')
js.append(f'tl.to("#sb .res,#b1,#b2",{{opacity:0,y:-40,filter:"blur(6px)",duration:.3,stagger:.03,ease:"power3.in"}},{bE-0.38});')

# ---------- D: balance scale (13.05 - 17.4)
dS, dE = bE, 17.4
S('sd', dS, dE, f"""
<div class="h disp" id="d1" style="left:0;width:1080px;text-align:center;top:300px;font-size:64px;line-height:1.05">Ekkuva information<br><span class="blue">= ekkuva trust</span></div>
<svg class="abs" style="left:140px;top:500px" width="800" height="540" viewBox="0 0 800 540">
  <path d="M400 90V480M300 480h200" stroke="#111" stroke-width="10" stroke-linecap="round"/>
  <circle cx="400" cy="90" r="18" fill="#111"/>
  <g id="beam">
    <path d="M100 90H700" stroke="#111" stroke-width="10" stroke-linecap="round"/>
    <g id="panL"><path d="M100 90L40 250M100 90L160 250" stroke="#111" stroke-width="4"/><path d="M20 250h160a80 26 0 0 1-160 0" fill="#111"/>
      <rect x="50" y="150" width="100" height="94" rx="10" fill="#DCE4FF" stroke="#3867FF" stroke-width="4"/><path d="M66 176h68M66 198h52M66 220h60" stroke="#3867FF" stroke-width="6" stroke-linecap="round"/></g>
    <g id="panR"><path d="M700 90L640 250M700 90L760 250" stroke="#111" stroke-width="4"/><path d="M620 250h160a80 26 0 0 1-160 0" fill="#111"/>
      <rect x="672" y="150" width="56" height="94" rx="12" fill="none" stroke="#62666D" stroke-width="5"/><path d="M692 228h16" stroke="#62666D" stroke-width="5" stroke-linecap="round"/></g>
  </g>
</svg>
<div class="h" id="d2" style="left:150px;top:1010px;width:240px;text-align:center;font:700 30px Inter;color:#111;opacity:0">Full website</div>
<div class="h" id="d3" style="left:690px;top:1010px;width:240px;text-align:center;font:700 30px Inter;color:#62666D;opacity:0">Only number</div>
""")
tcons = wt(R, 'consider')
js += [
 f'tl.fromTo("#d1",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25}},{dS});',
 f'tl.fromTo("#d2,#d3",{{opacity:0}},{{opacity:1,duration:.3,stagger:.1}},{dS+0.3});',
 
 f'tl.fromTo("#beam",{{rotation:0}},{{rotation:-12,duration:1.1,ease:"elastic.out(1,0.5)",svgOrigin:"400 90"}},{wt(R,"ekkuva")});',
 f'tl.fromTo("#panL",{{rotation:0}},{{rotation:12,duration:1.1,ease:"elastic.out(1,0.5)",svgOrigin:"100 90"}},{wt(R,"ekkuva")});',
 f'tl.fromTo("#panR",{{rotation:0}},{{rotation:12,duration:1.1,ease:"elastic.out(1,0.5)",svgOrigin:"700 90"}},{wt(R,"ekkuva")});',
 
 f'tl.to("#sd > *",{{opacity:0,scale:.9,duration:.3,ease:"power3.in"}},{dE-0.32});',
]

# ---------- E: many customers comparing (17.4 - 20.05)
eS, eE = dE, 20.05
minis = ''
for i in range(6):
    x = 110 + (i % 3) * 300; y = 330 + (i // 3) * 210
    minis += f'<div class="mini" id="mn{i}" style="left:{x}px;top:{y}px"><i></i><i class="on"></i><i></i><i></i></div>'
S('se', eS, eE, minis + """
<div class="portal" id="ev" style="left:415px;top:790px"><img src="assets/v-thinking.png" alt="V"></div>
""")
js += [
 f'tl.fromTo("#se .mini",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,stagger:.07,ease:"back.out(1.8)"}},{eS});',
 f'tl.fromTo("#se .mini i.on",{{scaleX:.3,transformOrigin:"0 50%"}},{{scaleX:1,duration:.4,stagger:.07,ease:"expo.out"}},{wt(R,"compare")-0.2});',
 f'tl.fromTo("#ev",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{eS+0.4});',
 f'tl.to("#se .mini,#ev",{{opacity:0,y:-40,duration:.28,stagger:.02,ease:"power3.in"}},{eE-0.32});',
]

# ---------- F: offline quality = online quality (20.05 - 24.45)
fS, fE = eE, 24.45
S('sf', fS, fE, f"""
<div class="mcard" id="m1" style="left:90px">
  <svg width="120" height="110" viewBox="0 0 24 22"><path d="M3 9V20h18V9M2 9l2-6h16l2 6M2 9c0 1.5 1.3 2.5 2.5 2.5S7 10.5 7 9c0 1.5 1.3 2.5 2.5 2.5S12 10.5 12 9c0 1.5 1.3 2.5 2.5 2.5S17 10.5 17 9c0 1.5 1.3 2.5 2.5 2.5S22 10.5 22 9M10 20v-5h4v5" fill="none" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>
  <div style="font:700 28px Inter;color:#62666D;letter-spacing:.1em;margin-top:26px">OFFLINE</div>
  <div class="disp" style="font-size:52px;margin-top:8px">Your service</div>
  <div style="display:flex;gap:6px;margin-top:18px">{''.join(icon('star',36,'#111',2) for _ in range(5))}</div>
</div>
<svg class="abs" style="left:500px;top:500px" width="80" height="80" viewBox="0 0 24 24"><path id="arr" d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="#3867FF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/></svg>
<div class="mcard" id="m2" style="left:590px;border-color:#3867FF">
  <div style="height:110px;border-radius:16px;background:#F3F4F6;display:flex;align-items:center;justify-content:center;font:600 26px Inter;color:#62666D" data-layout-ignore>yourbusiness.com</div>
  <div style="font:700 28px Inter;color:#3867FF;letter-spacing:.1em;margin-top:26px">ONLINE</div>
  <div class="disp" style="font-size:52px;margin-top:8px">Same quality</div>
  <div style="display:flex;gap:6px;margin-top:18px">{''.join(icon('star',36,'#3867FF',2) for _ in range(5))}</div>
</div>
<div class="h disp" id="f1" style="left:0;width:1080px;text-align:center;top:800px;font-size:64px;line-height:1.05;opacity:0">Mee quality<br><span class="blue">online lo kuda kanipinchali</span></div>
""")
tq2 = wt(R, 'quality'); ton = wt(R, 'online')
js += [
 f'tl.fromTo("#m1",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{fS});',
 f'tl.fromTo("#arr",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.4}},{tq2-0.3});',
 f'tl.fromTo("#m2",{{opacity:0,x:-120,scale:.9}},{{opacity:1,x:0,scale:1,duration:.5,ease:"expo.out"}},{tq2});',
 f'tl.fromTo("#f1",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25}},{ton});',
 f'tl.to("#m1,#m2,#f1,#arr",{{opacity:0,y:-50,duration:.3,ease:"power3.in"}},{fE-0.32});',
]

# ---------- G: CTA (24.45 - end)
gS = fE
S('sg', gS, DUR, f"""
<img id="gv" class="v" src="assets/v-pose-pointing-you.png" style="left:320px;top:300px;height:620px;opacity:0" alt="V">
<div class="abs" id="gn" style="left:120px;top:940px;width:840px;height:120px;border-radius:24px;background:#111;color:#fff;font-family:'Space Grotesk';font-weight:600;font-size:60px;display:flex;align-items:center;justify-content:center;gap:22px;opacity:0">{icon('phonecall',50,'#fff',2.2)}{PHONE}</div>
<img id="gl" src="assets/logo-black.png" class="abs" style="left:370px;top:1090px;width:340px;opacity:0" alt="vcreate">
<div class="h disp mute" id="gt" style="left:0;width:1080px;text-align:center;top:1170px;font-size:38px;opacity:0">We Build. You Grow.</div>
""")
js += [
 f'tl.fromTo("#gv",{{opacity:0,scale:.85,y:40}},{{opacity:1,scale:1,y:0,duration:.5,ease:"back.out(1.6)"}},{gS});',
 f'tl.fromTo("#gn",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{wt(R,"screen")-0.3});',
 f'tl.fromTo("#gl,#gt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,stagger:.12,ease:"expo.out"}},{L(7)[1]+0.2});',
]

cap_h, cap_j = captions(R, 'marker', keywords=(), top=1085, height=150, fs=52, maxw=4, maxc=26)
body.append(cap_h); js.append(cap_j)

sfx = [('typing', 0.5, 0.25), ('click', wt(R, 'search'), 0.45), ('whoosh-short', aE - 0.35, 0.3)]
sfx += [('pop', wt(R, 'businesses') - 0.3 + i * 0.14, 0.2) for i in range(4)]
sfx += [('whoosh', tok, 0.3)] + [('ping', wt(R, k), 0.22) for k in ('services', 'previous', 'reviews')]
sfx += [('click-soft', wt(R, 'contact'), 0.4), ('whoosh-short', dS, 0.25), ('impact-bass-2', wt(R, 'ekkuva'), 0.3),
        ('pop', eS, 0.25), ('whoosh-short', fS, 0.25), ('sparkle', tq2, 0.25), ('whoosh-short', gS, 0.3), ('ping', wt(R, 'screen') - 0.3, 0.3)]
build(R, 'VCreate · Customers are comparing', '#FFFFFF', css, '\n'.join(body), '\n'.join(js), DUR, sfx=sfx, music_vol=0.12)
