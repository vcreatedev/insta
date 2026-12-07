from lib import *
R = 'r21'
DUR = 33.4
L = lambda i: lt(R, i)

css = """
body{background:#0C0D10}
#bg{position:absolute;inset:0;background:radial-gradient(900px 700px at 50% 40%,rgba(56,103,255,.16),transparent 65%),#0C0D10}
#dots{position:absolute;inset:-100px;background-image:radial-gradient(rgba(255,255,255,.08) 1.5px,transparent 1.5px);background-size:40px 40px}
.h{position:absolute;color:#fff}
.mute{color:#A3A8B0}
.blue{color:#3867FF}
.mono{font-family:'JetBrains Mono',monospace}
#sheet{position:absolute;left:90px;top:470px;width:900px;border-radius:22px;background:#15171B;border:2px solid #2A2D33;overflow:hidden}
.srow{display:grid;grid-template-columns:260px 210px 210px 220px;height:74px;border-bottom:1px solid #2A2D33}
.srow div{display:flex;align-items:center;padding:0 18px;font:600 28px 'JetBrains Mono',monospace;color:#D7D9DE;border-right:1px solid #2A2D33;white-space:nowrap;overflow:hidden}
.shead div{color:#A3A8B0;font-weight:700;background:#1B1E23}
.av{position:absolute;width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 40px Inter;color:#111;border:4px solid #0C0D10}
.cur{position:absolute;width:44px;height:44px}
.fchip{position:absolute;display:flex;gap:12px;align-items:center;padding:14px 20px;border-radius:14px;background:#1B1E23;border:2px solid #2A2D33;font:600 28px 'JetBrains Mono',monospace;color:#D7D9DE}
.q{position:absolute;left:90px;width:900px;padding:28px 34px;border-radius:24px;background:#15171B;border:2px solid #2A2D33;display:flex;gap:24px;align-items:center}
.q .qt{font-family:'Space Grotesk';font-weight:600;font-size:50px;color:#fff;letter-spacing:-.02em}
.qm{width:70px;height:70px;border-radius:50%;background:#2A2D33;display:flex;align-items:center;justify-content:center;font:800 44px Inter;color:#fff;flex:none}
#dash{position:absolute;left:90px;top:330px;width:900px;height:720px;border-radius:30px;background:#161616;border:2px solid #292929;overflow:hidden;color:#fff}
.kpi{position:absolute;top:110px;width:262px;height:170px;border-radius:20px;background:#1F1F1F;border:1px solid #292929;padding:22px}
.kpi .n{font-family:'Space Grotesk';font-weight:600;font-size:72px;line-height:1;margin-top:12px}
.kpi .l{font:700 28px Inter;color:#A3A8B0}
.node{position:absolute;left:190px;width:700px;height:150px;border-radius:28px;display:flex;align-items:center;gap:28px;padding:0 40px;font-family:'Space Grotesk';font-weight:600;font-size:56px}
.portal{position:absolute;width:240px;height:240px;border-radius:50%;overflow:hidden;background:#1B1E23;border:6px solid #2A2D33}
.portal img{position:absolute;left:-10px;top:10px;width:260px}
"""

body = ['<div id="bg"></div><div id="dots"></div>']
js = ['tl.fromTo("#dots",{y:0},{y:-80,duration:%s,ease:"none"},0);' % DUR]
S = lambda *a, **k: body.append(scene(*a, **k))

data = [('Ravi Kumar', '98XX..12', 'Logo', 'Paid'), ('Sita Rao', '97XX..48', 'Website', 'Pending'), ('Kiran S', '90XX..73', 'Store', 'Paid'),
        ('Anil V', '99XX..05', 'Website', 'Pending'), ('Priya M', '96XX..61', 'App', 'Paid')]
rows = '<div class="srow shead"><div>Customer</div><div>Phone</div><div>Work</div><div>Payment</div></div>'
for i, d in enumerate(data):
    rows += f'<div class="srow" id="sr{i}">' + ''.join(f'<div id="c{i}{j}">{v}</div>' for j, v in enumerate(d)) + '</div>'

# ---------- A + B + C share the sheet: 0 - 17.85
cE = 17.85
avs = ''
tones = ['#8EA6FF', '#3867FF', '#A3A8B0', '#62666D', '#2B3A6E']
for i, ch in enumerate('RSKAP'):
    avs += f'<div class="av" id="av{i}" style="left:{110+i*120}px;top:330px;background:{tones[i]};opacity:0">{ch}</div>'
curs = ''
for i in range(5):
    col = '#3867FF' if i == 0 else tones[i]
    curs += f'<svg class="cur" id="cu{i}" style="left:{200+i*150}px;top:560px;opacity:0" viewBox="0 0 24 24"><path d="M4 2l14 9-6 1.5L9 19z" fill="{col}" stroke="#0C0D10" stroke-width="1.4"/></svg>'
files = [('customers.xlsx', 0), ('customers_v2.xlsx', 1), ('customers_final.xlsx', 2), ('final(1).xlsx', 3)]
fch = ''.join(f'<div class="fchip" id="fl{i}" style="left:{90+(i%2)*455}px;top:{928+(i//2)*72}px;opacity:0">{icon("file",30,"#D7D9DE",2)}{n}</div>' for n, i in files)
S('sa', 0, cE, f"""
<div class="h disp" id="a1" style="left:90px;top:300px;font-size:84px;line-height:1">Excel tho<br><span class="blue">business?</span></div>
<div class="abs" id="ok" style="left:640px;top:330px;display:flex;align-items:center;gap:14px;padding:16px 26px;border-radius:999px;background:#3867FF;font:700 34px Inter;color:#fff;opacity:0">{icon('check',34,'#fff',3)}Useful</div>
<div id="sheet">{rows}</div>
{avs}{curs}{fch}
<div class="h mono" id="tagd" style="left:90px;top:930px;font-size:32px;font-weight:700;color:#A3A8B0;opacity:0">Day 1 · 1 person · 5 customers</div>
<div class="portal" id="pv1" style="left:770px;top:880px;opacity:0"><img src="assets/v-ok.png" alt="V"></div>
<div class="q" id="q1" style="top:330px;opacity:0"><div class="qm">?</div><div class="qt">Evaru em update chesaru?</div></div>
<div class="q" id="q2" style="top:500px;opacity:0"><div class="qm">?</div><div class="qt">Latest info ekkada undi?</div></div>
<div class="q" id="q3" style="top:670px;opacity:0"><div class="qm">?</div><div class="qt">Payment status enti?</div></div>
<svg id="tangle" class="abs" style="left:60px;top:300px" width="960" height="760" viewBox="0 0 960 760"><path class="tg" pathLength="1" stroke-dasharray="1" d="M80 80C400 20 120 400 520 260S300 700 880 520 600 120 200 640 760 720 900 120" fill="none" stroke="#A3A8B0" stroke-width="5" stroke-linecap="round"/><path class="tg" pathLength="1" stroke-dasharray="1" d="M900 60C600 300 860 640 300 420S100 140 640 700" fill="none" stroke="#A3A8B0" stroke-width="5" stroke-linecap="round"/></svg>
<div class="portal" id="pv2" style="left:420px;top:830px;opacity:0"><img src="assets/v-facepalm.png" alt="V"></div>
""")
js += [
 'tl.fromTo("#a1",{scale:1.05,transformOrigin:"0 0"},{scale:1,duration:.6,ease:"expo.out"},0);',
 'tl.fromTo("#sheet",{y:40},{y:0,duration:.6,ease:"expo.out"},0);',
 'tl.fromTo("#sheet .srow:not(.shead)",{opacity:.35,x:0},{opacity:1,x:0,duration:.3,stagger:.22,ease:"expo.out"},0.2);',
 f'tl.fromTo("#ok",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.4)"}},{wt(R,"useful")});',
 f'tl.fromTo("#tagd",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{L(1)[0]});',
 f'tl.fromTo("#pv1",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{wt(R,"saripothundi")-0.1});',
 f'tl.to("#a1,#ok",{{opacity:0,y:-40,duration:.25,ease:"power3.in"}},{L(2)[0]-0.35});',
 f'tl.to("#tagd,#pv1",{{opacity:0,duration:.2}},{L(2)[0]-0.3});',
]
# five members
tfive = wt(R, 'five')
js.append(f'tl.fromTo("#sa .av",{{opacity:0,scale:.3,y:30}},{{opacity:1,scale:1,y:0,duration:.4,stagger:.1,ease:"back.out(2.2)"}},{tfive-0.1});')
# everyone edits at once
tupd = wt(R, 'update')
edits = [(1, 3, 'Paid'), (3, 2, 'Store'), (0, 3, 'Pending'), (4, 1, '96XX..16'), (2, 3, 'Pending')]
for i in range(5):
    r_, c_, v = edits[i]
    x = 90 + [0, 260, 470, 680][c_] + 60; y = 470 + 74 * (r_ + 1) + 20
    js.append(f'tl.fromTo("#cu{i}",{{opacity:0,x:0,y:0}},{{opacity:1,x:{x-(200+i*150)},y:{y-560},duration:.55,ease:"power2.inOut"}},{L(3)[0]-0.2+i*0.12});')
    js.append(f'tl.fromTo("#c{r_}{c_}",{{backgroundColor:"rgba(56,103,255,0)"}},{{backgroundColor:"rgba(56,103,255,.45)",duration:.15,yoyo:true,repeat:3}},{L(3)[0]+0.45+i*0.18});')
    js.append(f'tl.set("#c{r_}{c_}",{{textContent:"{v}"}},{L(3)[0]+0.6+i*0.18});')
for i in range(4):
    js.append(f'tl.fromTo("#fl{i}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{tupd+0.3+i*0.35});')
# questions over a blurred sheet
tq = [wt(R, 'evaru'), wt(R, 'latest'), wt(R, 'payment')]
js += [
 f'tl.to("#sheet,#sa .fchip,#sa .cur",{{opacity:.18,filter:"blur(6px)",duration:.35}},{tq[0]-0.2});',
 f'tl.to("#sa .av",{{y:-0,opacity:0,duration:.25}},{tq[0]-0.2});',
]
for i, t in enumerate(tq):
    js.append(f'tl.fromTo("#q{i+1}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{t-0.1});')
    js.append(f'tl.fromTo("#q{i+1} .qm",{{rotation:-90,scale:.3}},{{rotation:0,scale:1,duration:.45,ease:"back.out(2.5)"}},{t});')
ttr = wt(R, 'track')
js += [
 f'tl.to("#q1,#q2,#q3",{{opacity:.25,scale:.96,duration:.3}},{ttr-0.1});',
 f'tl.fromTo("#tangle .tg",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:1.1,stagger:.2,ease:"power2.inOut"}},{ttr});',
 f'tl.fromTo("#pv2",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{wt(R,"difficult")-0.1});',
 f'tl.to("#sa > *",{{opacity:0,scale:.92,filter:"blur(10px)",duration:.3,ease:"power3.in"}},{cE-0.32});',
]

# ---------- D: central dashboard 17.85 - 20.6
dS, dE = cE, 20.58
bars = ''.join(f'<div class="bar" style="width:46px;height:{h}px;border-radius:8px 8px 0 0;background:{"#3867FF" if k==6 else "#2B3A6E"};transform-origin:50% 100%"></div>' for k, h in enumerate([90, 130, 110, 160, 140, 190, 230]))
S('sd', dS, dE, f"""
<div id="dash">
  <div class="abs" style="left:0;top:0;width:900px;height:84px;background:#111;display:flex;align-items:center;gap:16px;padding:0 30px;color:#fff;font:700 30px Inter">{icon('chart',34,'#fff',2)}Business dashboard<span style="margin-left:auto;font:600 26px Inter;color:#A3A8B0" data-layout-ignore>sample</span></div>
  <div class="kpi" style="left:30px"><div class="l">Payments pending</div><div class="n" id="k1">0</div></div>
  <div class="kpi" style="left:318px"><div class="l">Work in progress</div><div class="n" id="k2">0</div></div>
  <div class="kpi" style="left:606px"><div class="l">Completed</div><div class="n" id="k3" style="color:#3867FF">0</div></div>
  <div class="abs" style="left:30px;top:310px;width:430px;height:380px;border-radius:20px;background:#1F1F1F;border:1px solid #292929;padding:22px"><div class="l" style="font:700 26px Inter;color:#A3A8B0">Orders this week</div><div style="display:flex;align-items:flex-end;gap:12px;height:260px;margin-top:40px">{bars}</div></div>
  <div class="abs" style="left:480px;top:310px;width:390px;height:380px;border-radius:20px;background:#1F1F1F;border:1px solid #292929;padding:22px;display:flex;flex-direction:column;gap:18px">
    <div style="font:700 26px Inter;color:#A3A8B0">Latest updates</div>
    <div class="feed" style="font:600 28px Inter"><b>Ravi</b> · payment received</div>
    <div class="feed" style="font:600 28px Inter"><b>Sita</b> · website started</div>
    <div class="feed" style="font:600 28px Inter"><b>Kiran</b> · store delivered</div>
    <div class="feed" style="font:600 28px Inter"><b>Anil</b> · follow-up call</div>
  </div>
</div>
""")
tcd = wt(R, 'central')
js += [
 f'tl.fromTo("#dash",{{opacity:0,scale:.3,rotation:-4}},{{opacity:1,scale:1,rotation:0,duration:.6,ease:"expo.out"}},{dS});',
 f'tl.fromTo("#dash .kpi",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,stagger:.1,ease:"expo.out"}},{dS+0.25});',
 f'tl.fromTo("#dash .bar",{{scaleY:0}},{{scaleY:1,duration:.45,stagger:.06,ease:"back.out(1.6)"}},{dS+0.45});',
 f'tl.fromTo("#dash .feed",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.3,stagger:.15,ease:"expo.out"}},{dS+0.6});',
]
for k, v in (('k1', 7), ('k2', 12), ('k3', 34)):
    js.append(f'(function(){{const o={{v:0}};tl.to(o,{{v:{v},duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("{k}").textContent=Math.round(o.v)}}}},{dS+0.3});}})();')
js.append(f'tl.to("#dash",{{opacity:0,scale:.9,y:-40,filter:"blur(8px)",duration:.3,ease:"power3.in"}},{dE-0.32});')

# ---------- E: not "software kavali kabatti" 20.58 - 23.1
eS, eE = dE, 23.1
S('se', eS, eE, f"""
<div class="h disp" id="e1" style="left:90px;top:360px;font-size:74px;line-height:1.1">"Software<br>kavali<br>kabatti"</div>
<svg class="abs" style="left:70px;top:390px" width="500" height="260"><path id="strike" d="M10 230L490 20" stroke="#3867FF" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/></svg>
<div class="h disp mute" id="e2" style="left:90px;top:720px;font-size:52px;opacity:0">build cheyyadam kaadu</div>
<img id="ev" class="v" src="assets/v-pose-arms-crossed.png" style="left:600px;top:320px;height:740px;opacity:0" alt="V">
""")
js += [
 f'tl.fromTo("#e1",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25}},{eS});',
 f'tl.fromTo("#ev",{{opacity:0,x:120}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{eS+0.1});',
 f'tl.fromTo("#strike",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.3,ease:"power3.out"}},{wt(R,"build")});',
 f'tl.fromTo("#e2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"expo.out"}},{wt(R,"build")+0.1});',
 f'tl.to("#se > *",{{opacity:0,x:-60,duration:.28,ease:"power3.in"}},{eE-0.3});',
]

# ---------- F: process -> problem -> solution 23.1 - 26.65
fS, fE = eE, 26.62
S('sf', fS, fE, f"""
<div class="node" id="n1" style="top:340px;background:#15171B;border:2px solid #2A2D33;color:#fff">{icon('refresh',60,'#fff',2)}Existing process</div>
<svg class="abs" style="left:520px;top:492px" width="40" height="90"><path id="ar1" d="M20 0V80M8 66l12 14 12-14" stroke="#A3A8B0" stroke-width="5" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/></svg>
<div class="node" id="n2" style="top:585px;background:#15171B;border:2px solid #A3A8B0;color:#fff">{icon('alert',60,'#fff',2)}Problem</div>
<svg class="abs" style="left:520px;top:737px" width="40" height="90"><path id="ar2" d="M20 0V80M8 66l12 14 12-14" stroke="#3867FF" stroke-width="5" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/></svg>
<div class="node" id="n3" style="top:830px;background:#3867FF;color:#fff">{icon('zap',60,'#fff',2)}Solution</div>
""")
tpr = wt(R, 'problem'); tso = wt(R, 'solution')
js += [
 f'tl.fromTo("#n1",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{wt(R,"existing")-0.1});',
 f'tl.fromTo("#ar1",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.3}},{tpr-0.35});',
 f'tl.fromTo("#n2",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{tpr-0.1});',
 f'tl.fromTo("#n2",{{x:0}},{{x:10,duration:.06,yoyo:true,repeat:5}},{tpr+0.3});',
 f'tl.fromTo("#ar2",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.3}},{tso-0.35});',
 f'tl.fromTo("#n3",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{tso-0.1});',
 f'tl.to("#sf > *",{{opacity:0,y:-50,duration:.28,stagger:.02,ease:"power3.in"}},{fE-0.32});',
]

# ---------- G: CTA, V holds the number
gS = fE
S('sg', gS, DUR, f"""
<img id="gv" class="v" src="assets/v-pose-sign.png" style="left:273px;top:300px;height:800px;opacity:0" alt="V">
<div class="abs" id="board" style="left:393px;top:571px;width:292px;height:148px;background:#161616;border:2px solid #292929;border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0">
  <div style="font:800 28px Inter;color:#A3A8B0;letter-spacing:.04em">CALL US</div>
  <div class="disp" style="font-size:32px;color:#fff;margin-top:6px;white-space:nowrap">{PHONE}</div>
</div>
<img id="gl" src="assets/logo-white.png" class="abs" style="left:70px;top:330px;width:220px;opacity:0" alt="vcreate">
<div class="h disp mute" id="gt" style="left:70px;top:392px;font-size:28px;opacity:0">We Build. You Grow.</div>
""")
js += [
 f'tl.fromTo("#gv",{{opacity:0,y:200}},{{opacity:1,y:0,duration:.55,ease:"back.out(1.4)"}},{gS});',
 f'tl.fromTo("#board",{{opacity:0,y:200}},{{opacity:1,y:0,duration:.55,ease:"back.out(1.4)"}},{gS});',
 f'tl.fromTo("#gl,#gt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,stagger:.12,ease:"expo.out"}},{gS+0.4});',
]

cap_h, cap_j = captions(R, 'type', keywords=(), top=1085, height=150, fs=40, maxw=4, maxc=28)
body.append(cap_h); js.append(cap_j)

sfx = [('pop', wt(R, 'useful'), 0.3), ('click-soft', L(1)[0], 0.4), ('pop', tfive - 0.1, 0.25), ('typing', L(3)[0] + 0.4, 0.3),
       ('notification', tupd + 0.3, 0.2), ('glitch-2', tq[0] - 0.2, 0.12)]
sfx += [('click', t, 0.35) for t in tq]
sfx += [('error', wt(R, 'difficult'), 0.15), ('whoosh', dS, 0.35), ('sparkle', dS + 0.3, 0.25), ('whoosh-short', eS, 0.3),
        ('click', wt(R, 'build'), 0.4), ('pop', wt(R, 'existing'), 0.25), ('glitch-1', tpr, 0.12), ('chime', tso, 0.35),
        ('whoosh-short', gS, 0.3), ('ping', wt(R, 'screen'), 0.3)]
build(R, 'VCreate · Business automation', '#0C0D10', css, '\n'.join(body), '\n'.join(js), DUR, sfx=sfx, music_vol=0.12)
