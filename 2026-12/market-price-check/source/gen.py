"""VCreate 'market price check' explainer reel. Editorial cream look, V as guide."""
import os, re
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, 'proj')
END = 47.9
H, J = [], []
r = lambda x: round(x, 2)

def fx(line): J.append(line)
def rise(sel, at, y=60, dur=.6, blur=8, ease='expo.out', stagger=0):
    st = f',stagger:{stagger}' if stagger else ''
    fx(f'tl.fromTo("{sel}",{{opacity:0,y:{y},filter:"blur({blur}px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:{dur},ease:"{ease}"{st}}},{r(at)});')
def pop(sel, at, dur=.5, s0=.6):
    fx(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0}}},{{opacity:1,scale:1,duration:{dur},ease:"back.out(2.2)"}},{r(at)});')
def mask(sel, at, dur=.7, stagger=.06):
    fx(f'tl.fromTo("{sel}",{{y:0,yPercent:115}},{{y:0,yPercent:0,duration:{dur},ease:"expo.out",stagger:{stagger}}},{r(at)});')
def show(sel, at): fx(f'tl.to("{sel}",{{opacity:1,duration:.18}},{r(at)});')
def hide(sel, at, dur=.22): fx(f'tl.to("{sel}",{{opacity:0,duration:{dur}}},{r(at)});')

def scene(sid, a, b, inner):
    H.append(f'<section class="grp" id="{sid}">{inner}</section>')
    show(f'#{sid}', a - .01)
    if b < END: hide(f'#{sid}', b - .2)

def ml(text, cls=''):  # masked line
    return f'<span class="ml {cls}"><span>{text}</span></span>'

# ---------------------------------------------------------------- V (one at a time)
VS = []
def V(name, a, b, bust=False):
    vid = f'v{len(VS)}'; VS.append(vid)
    cls = 'vb' if bust else 'vf'
    H.append(f'<img class="v {cls}" id="{vid}" src="assets/{name}.png">')
    fx(f'tl.fromTo("#{vid}",{{opacity:0,y:70,scale:.94}},{{opacity:1,y:0,scale:1,duration:.45,ease:"back.out(1.8)"}},{r(a)});')
    if b < END: hide(f'#{vid}', b, .14)

V('v-pose-waving', 0, 1.5)
V('v-pose-phone', 1.5, 9.0)
V('v-surprised', 9.0, 12.7, bust=True)
V('v-pose-arms-crossed', 12.7, 17.0)
V('v-worried', 17.0, 19.6, bust=True)
V('v-thinking', 19.6, 23.25, bust=True)
V('v-mind-blown', 23.25, 25.6, bust=True)
V('v-pose-shrug', 25.6, 29.05)
V('v-pose-welcome', 29.05, 37.0)
V('v-pose-thumbs-up', 37.0, 39.5)
V('v-pose-celebrating', 39.5, 41.6)
V('v-pose-pointing-you', 41.6, END + 1)
fx(f'tl.fromTo("#vstage",{{y:0}},{{y:-12,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:{int(END/1.6)-1}}},0);')

# ---------------------------------------------------------------- scenes
# S1 hook 0-1.52
scene('s1', 0, 1.62, f'''
<div class="kick" style="top:300px">Market price check</div>
<h1 class="hd" style="top:370px">{ml('Website price')}{ml('<em>bayata enta?</em>')}</h1>
<div class="ticker" style="top:640px"><span>₹</span><b id="tk">? ? ? ? ?</b></div>''')
fx('tl.fromTo("#tk",{opacity:.35},{opacity:1,duration:.12,repeat:11,yoyo:true,ease:"none"},0);')

# S2 calls 1.52-8.9
rows = ''.join(f'''<div class="row" id="cr{i}"><i class="ic">{PHONE}</i><div><b>Website company {i}</b>
<small><span class="st1">Calling&hellip;</span><span class="st2">Pricing adigaa</span></small></div><em class="dur">&#9679;</em></div>'''
               for i in (1, 2, 3)) if (PHONE := '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>') else ''
scene('s2', 1.52, 9.0, f'''
<div class="kick" style="top:300px">Eeroju saradaga&hellip;</div>
<div class="card calls" style="top:350px"><div class="ch">Recent calls</div>{rows}</div>''')
rise('#s2 .kick', 1.55); rise('#s2 .calls', 1.7, y=90)
for i, (t0, t1) in enumerate([(3.2, 5.0), (5.0, 6.5), (6.5, 8.3)], 1):
    rise(f'#cr{i}', t0, y=30, dur=.45)
    fx(f'tl.fromTo("#cr{i} .ic",{{rotation:-14}},{{rotation:14,duration:.09,repeat:7,yoyo:true,ease:"sine.inOut"}},{r(t0+.1)});')
    fx(f'tl.to("#cr{i} .st1",{{opacity:0,duration:.15}},{r(t1)});')
    fx(f'tl.to("#cr{i} .st2",{{opacity:1,duration:.15}},{r(t1)});')
    fx(f'tl.to("#cr{i} .dur",{{color:"#12805C",duration:.15}},{r(t1)});')

# S3 surprise 9.0-12.7
scene('s3', 9.0, 12.7, f'''
<div class="kick" style="top:300px">Vaalla pricing vinna tarvatha&hellip;</div>
<div class="bill card" style="top:370px"><div class="ch">Website quote</div>
<div class="ln"><span>Design</span><i></i></div><div class="ln"><span>Development</span><i></i></div><div class="ln"><span>Total</span><i class="red"></i></div></div>
<h1 class="hd big red" id="sp" style="top:560px">{ml('<em>Surprise!</em>')}</h1>''')
rise('#s3 .kick', 9.05); rise('#s3 .bill', 9.15, y=90)
fx('tl.fromTo("#s3 .ln i",{scaleX:0},{scaleX:1,duration:.5,ease:"power3.out",stagger:.3},9.5);')
fx('tl.to("#s3 .bill",{opacity:0,y:-30,filter:"blur(8px)",duration:.3},10.75);')
mask('#sp .ml > span', 10.95)
fx('tl.fromTo("#sp",{x:0},{x:12,duration:.05,repeat:7,yoyo:true,ease:"none"},11.35);')
fx('tl.set("#sp",{x:0},11.8);')

# S4 comparison 12.7-19.6
scene('s4', 12.7, 19.6, f'''
<div class="kick" style="top:300px">Same website. Different rates.</div>
<div class="bars" style="top:360px">
 <div class="bar g" id="bg"><div class="fill"></div><b>Mana budget</b><small>reasonable</small></div>
 <div class="bar rd" id="br"><div class="fill"></div><b>Bayata rates</b><small>antha antha!</small></div>
</div>''')
rise('#s4 .kick', 12.75); rise('#s4 .bar b, #s4 .bar small', 13.0, y=20, stagger=.08)
fx('tl.fromTo("#bg .fill",{height:0},{height:90,duration:.8,ease:"expo.out"},14.3);')
fx('tl.fromTo("#br .fill",{height:0},{height:90,duration:.6,ease:"expo.out"},15.6);')
fx('tl.to("#br .fill",{height:290,duration:1.4,ease:"expo.inOut"},17.0);')
fx('tl.fromTo("#br small",{scale:1},{scale:1.18,duration:.18,yoyo:true,repeat:1},18.3);')

# S5 price tag 19.6-25.6
scene('s5', 19.6, 25.6, f'''
<div class="kick" style="top:300px">Okaraithe mari&hellip;</div>
<div class="tag" id="tag" style="top:380px"><i class="hole"></i><small>Luxurious website</small>
<div class="amt"><span class="rs">₹</span><b id="amt">0</b></div></div>
<div class="stamp" id="stamp">Antha?!</div>''')
rise('#s5 .kick', 19.65)
fx('tl.fromTo("#tag",{opacity:0,y:-260,rotation:-18},{opacity:1,y:0,rotation:-4,duration:1,ease:"elastic.out(1,.55)"},21.3);')
fx('const C={v:0};tl.to(C,{v:300000,duration:1.1,ease:"power2.in",onUpdate:()=>{document.getElementById("amt").textContent=Math.round(C.v).toLocaleString("en-IN")}},22.15);')
fx('tl.set("#amt",{textContent:"3–4 Lakhs"},23.3);')
fx('tl.fromTo("#stamp",{opacity:0,scale:2.4,rotation:-22},{opacity:1,scale:1,rotation:-10,duration:.35,ease:"power4.in"},23.45);')
fx('tl.fromTo("#tag",{x:0},{x:10,duration:.05,repeat:5,yoyo:true,ease:"none"},23.8);')

# S6 question 25.6-29.05
scene('s6', 25.6, 29.05, f'''
<div class="qbg" id="qbg">?</div>
<div class="kick" style="top:300px">Manchi website undalante&hellip;</div>
<h1 class="hd" style="top:380px">{ml('Antha kharchu')}{ml('pettala <em class="red">enti?</em>')}</h1>''')
rise('#s6 .kick', 25.7); mask('#s6 .ml > span', 26.9, stagger=.12)
fx('tl.fromTo("#qbg",{opacity:0,scale:.6,rotation:-20},{opacity:1,scale:1,rotation:8,duration:1.2,ease:"expo.out"},26.0);')

# S7 VCreate 29.05-37.0
checks = [('Quality lo', 'no compromise', 31.2), ('Affordable', 'budget', 33.85), ('Premium', 'websites', 34.95)]
ck = ''.join(f'<div class="ck" id="ck{i}"><i>&#10003;</i><span><b>{a}</b> {b}</span></div>' for i, (a, b, _) in enumerate(checks))
scene('s7', 29.05, 37.0, f'''
<div class="kick" style="top:300px">Anduke mana</div>
<img class="biglogo" id="bl" src="assets/logo-black.png">
<div class="checks" style="top:520px">{ck}</div>''')
rise('#s7 .kick', 29.1)
fx('tl.fromTo("#bl",{opacity:0,y:40,scale:.92,filter:"blur(10px)"},{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:.8,ease:"expo.out"},29.6);')
for i, (_, _, t) in enumerate(checks):
    rise(f'#ck{i}', t, y=24, dur=.45)
    fx(f'tl.fromTo("#ck{i} i",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(3)"}},{r(t+.1)});')

# S8 every business 37.0-41.6
biz = ['Shop', 'Clinic', 'Restaurant', 'Boutique', 'Institute', 'Real estate']
chips = ''.join(f'<span class="chip">{b}</span>' for b in biz)
scene('s8', 37.0, 41.6, f'''
<div class="kick" style="top:300px">Prathi business ki</div>
<h1 class="hd" id="s8h" style="top:360px">{ml('Oka manchi')}{ml('<em>website</em> undali.')}</h1>
<div class="chips" style="top:610px">{chips}</div>
<div class="barrier" id="bar" style="top:620px"><div class="pole" id="pole"><b>BUDGET</b></div></div>
<h2 class="hd2" id="s8b" style="top:690px">Budget addanki <em class="grn">kaakudadhu.</em></h2>''')
rise('#s8 .kick', 37.05); mask('#s8h .ml > span', 37.2, stagger=.1)
rise('#s8 .chip', 37.7, y=20, dur=.4, stagger=.12)
fx('tl.to("#s8 .chips",{opacity:0,duration:.25},39.4);')
fx('tl.fromTo("#bar",{opacity:0},{opacity:1,duration:.2},39.5);')
fx('tl.fromTo("#pole",{rotation:0},{rotation:-24,duration:.35,ease:"back.out(2)"},40.25);')
fx('tl.to("#bar",{opacity:0,y:30,duration:.3},40.7);')
rise("#s8b", 40.6, y=30)

# S9 CTA 41.6-END
scene('s9', 41.6, END + 1, f'''
<div class="kick" style="top:290px">Budget lo manchi website kavala?</div>
<div class="numcard" id="nc" style="top:340px"><small>Contact avvandi</small>
<div class="num">+91 63636 04062</div><div class="wa">WhatsApp</div></div>
<img class="endlogo" id="el" src="assets/logo-black.png">
<div class="url" id="url">vcreateofficial.com</div>''')
rise('#s9 .kick', 41.7)
fx('tl.fromTo("#nc",{opacity:0,y:80,scale:.9},{opacity:1,y:0,scale:1,duration:.7,ease:"expo.out"},44.2);')
fx('tl.fromTo("#nc .num",{scale:1},{scale:1.07,duration:.22,yoyo:true,repeat:3,ease:"sine.inOut"},45.5);')
rise('#el, #url', 45.0, y=20, stagger=.12)

# ---------------------------------------------------------------- captions
CAP = [(0.0, 1.45, 'Hi <b>andi!</b>'), (1.55, 3.3, 'Eeroju saradaga&hellip;'), (3.3, 5.9, 'bayata <b>market</b> ela undho'),
       (5.9, 8.6, 'website companies ki <b>call</b> chesa'), (9.05, 10.85, 'Vaalla <b>pricing</b> vinna tarvatha&hellip;'),
       (10.85, 12.3, 'nijanga <b>surprise</b> ayya!'), (12.86, 15.2, 'Manam <b>reasonable budget</b> lo'),
       (15.2, 17.0, 'chesi isthunna websites ki'), (17.0, 18.95, 'bayata <b>antha antha</b> rates!'),
       (19.9, 21.4, 'Okaraithe mari&hellip;'), (21.4, 23.2, '<b>luxurious</b> website kavali ante'),
       (23.2, 25.3, '<b>3&ndash;4 lakhs</b> avuthundi annaru!'), (25.76, 27.3, 'Manchi website undalante'),
       (27.3, 28.85, 'antha kharchu pettala <b>enti?</b>'), (29.18, 30.85, 'Anduke mana <b>VCreate</b> lo'),
       (31.0, 33.5, 'quality lo <b>compromise</b> lekunda'), (33.79, 36.7, '<b>affordable budget</b> lo premium websites'),
       (37.11, 39.3, 'Prathi business ki oka <b>manchi website</b>'), (39.61, 41.4, 'Budget <b>addanki</b> kaakudadhu'),
       (41.68, 44.3, 'budget lo <b>manchi website</b> kosam chusthunte'), (44.3, 47.85, 'ee <b>number</b> ki contact avvandi!')]
for i, (a, b, txt) in enumerate(CAP):
    H.append(f'<div class="cap" id="c{i}"><span>{txt}</span></div>')
    fx(f'tl.fromTo("#c{i}",{{opacity:0,y:16,scale:.96}},{{opacity:1,y:0,scale:1,duration:.22,ease:"power3.out"}},{r(a)});')
    if b < END - .2: hide(f'#c{i}', b, .12)

fx('tl.to("#bug",{opacity:0,duration:.3},29.3);')
fx('tl.to("#bug",{opacity:1,duration:.3},37.0);')
fx('tl.to("#bug",{opacity:0,duration:.3},44.9);')
fx(f'tl.fromTo("#grain",{{x:0,y:0}},{{x:-40,y:-30,duration:{END},ease:"steps(290)"}},0);')

seen, J2 = set(), []
for line in J:
    m = re.match(r'tl\.fromTo\("([^"]+)"', line)
    if m:
        if m.group(1) in seen: line = line.replace('},{', '},{immediateRender:false,', 1)
        seen.add(m.group(1))
    J2.append(line)

CSS = open(os.path.join(D, 'style.css')).read()
doc = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<title>VCreate market price check</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family:'IDisp'; font-weight:900; src:url('assets/fonts/InterDisplay-Black.otf') format('opentype'); }}
@font-face {{ font-family:'IDisp'; font-weight:700; src:url('assets/fonts/InterDisplay-Bold.otf') format('opentype'); }}
@font-face {{ font-family:'ISemi'; font-weight:600; src:url('assets/fonts/Inter-SemiBold.otf') format('opentype'); }}
@font-face {{ font-family:'ISerif'; font-style:italic; font-weight:400; src:url('assets/fonts/InstrumentSerif-Italic.woff2') format('woff2'); }}
{CSS}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div class="bg"><div class="sun"></div><div class="lines"></div></div>
<div id="vstage">{''.join(h for h in H if h.startswith('<img class="v'))}</div>
{chr(10).join(h for h in H if not h.startswith('<img class="v'))}
<img id="bug" class="bug" src="assets/logo-black.png">
<div class="grain" id="grain"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J2)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(os.path.join(P, 'index.html'), 'w').write(doc)
print('ok')
