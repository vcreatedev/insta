import json, os, re, html
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, 'proj')
W = []
for w in json.load(open(os.path.join(D, 'words.json'))):
    if W and w['w'].startswith('-'): W[-1]['w'] += w['w']; W[-1]['e'] = w['e']
    else: W.append(w)
LINES = open(os.path.join(D, 'script.txt')).read().strip().split('\n')
END = 45.0
esc = lambda s: html.escape(s, quote=True)

def t(word, n=0):
    c = 0
    for w in W:
        if re.sub(r'[^a-z0-9]', '', w['w'].lower()).startswith(word.lower()):
            if c == n: return w['s']
            c += 1
    raise KeyError(word)

# ---------- footage cuts: (start, end, clip, media_start, zoom_from, zoom_to)
CUTS = [
 (0.00, 1.75, 'rlselfdrive', 0.25, 1.12, 1.0),
 (1.75, 3.60, 'vsnvastraa', 2.2, 1.0, 1.1),
 (3.60, 6.10, 'mayurigold', 0.20, 1.1, 1.0),
 (6.10, 7.00, 'gadiride', 0.30, 1.0, 1.08),
 (7.00, 7.60, 'jacobtrends', 1.10, 1.08, 1.0),
 (7.60, 8.80, 'aarvi', 0.60, 1.0, 1.08),
 (8.80, 10.10, 'sravsboutique', 3.60, 1.08, 1.0),
 (10.10, 11.35, 'wa-rl', 6.10, 1.0, 1.06),
 (11.35, 12.05, 'lead-careerroots', 4.00, 1.06, 1.0),
 (12.05, 12.85, 'inkspire', 1.00, 1.0, 1.06),
 (12.85, 14.05, 'yt-mccricket', 3.20, 1.06, 1.0),
 (14.05, 15.05, 'wa-gvs', 5.00, 1.0, 1.06),
 (15.05, 16.45, 'adhyatmik', 0.20, 1.1, 1.0),
 (16.45, 17.75, 'kravingo', 1.00, 1.0, 1.08),
 (17.75, 18.85, 'nutira', 1.00, 1.08, 1.0),
 (18.85, 20.85, 'emrs', 1.00, 1.0, 1.08),
 (20.85, 22.10, 'skylimit', 1.00, 1.08, 1.0),
 (22.10, 24.50, 'rcadda', 1.00, 1.0, 1.08),
]
# fast montage under "Idantha just aaru vela rupayalake"
mont = ['leadsspire', 'tarokem', 'saixagri', 'tais', 'wavebite', 'ffh', 'aadith', 'askus']
s = 30.70
for i, c in enumerate(mont):
    e = round(s + 0.30, 2) if i < len(mont) - 1 else 33.10
    CUTS.append((s, e, c, 1.5, 1.06, 1.0)); s = e
CUTS.append((33.10, 35.80, 'rkv', 1.0, 1.0, 1.08))

H, J = [], []
z = 1
for i, (s, e, c, ms, z0, z1) in enumerate(CUTS):
    H.append(f'<div class="vw" id="vw{i}"><video id="v{i}" class="clip full" src="assets/clips/{c}.mp4" data-start="{s}" data-duration="{round(e-s,2)}" data-media-start="{ms}" data-track-index="1" muted playsinline></video></div>')
    J.append(f'tl.fromTo("#vw{i}",{{scale:{z0}}},{{scale:{z1},duration:{round(e-s,2)},ease:"none"}},{s});')
LIGHT = {'lead-careerroots':.62,'wa-gvs':.62,'kravingo':.55,'nutira':.6,'skylimit':.62,'aadith':.55,'askus':.6,'inkspire':.3,'sravsboutique':.35,'emrs':.3,'ffh':.6,'leadsspire':.35,'saixagri':.4,'tais':.3,'wavebite':.3}
for (s_, e_, c, *_r) in CUTS:
    J.append(f'tl.set("#tint",{{opacity:{LIGHT.get(c,0)}}},{s_ if s_>0 else 0.01});')
# flash on every cut (blue edge flash)
for i, (s, e, c, *_ ) in enumerate(CUTS[1:], 1):
    if s in (30.7,) or 30.7 < s < 33.1: continue
    J.append(f'tl.fromTo("#flash",{{opacity:.35}},{{opacity:0,duration:.22,ease:"power2.out"}},{s});')

def ov(oid, s, e, inner, cls='ov', track=3):
    H.append(f'<div id="{oid}" class="clip {cls}" data-start="{round(s,2)}" data-duration="{round(e-s,2)}" data-track-index="{track}">{inner}</div>')

def pop(sel, at, y=60, dur=.45, ease='expo.out', blur=True):
    f = f'opacity:0,y:{y}' + (',filter:"blur(14px)"' if blur else '')
    tt = f'opacity:1,y:0' + (',filter:"blur(0px)"' if blur else '')
    J.append(f'tl.fromTo("{sel}",{{{f}}},{{{tt},duration:{dur},ease:"{ease}"}},{round(at,2)});')

def slam(sel, at, s0=2.2):
    J.append(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0}}},{{opacity:1,scale:1,duration:.38,ease:"expo.out"}},{round(at,2)});')

def out(sel, at, dur=.2):
    J.append(f'tl.to("{sel}",{{opacity:0,y:-30,duration:{dur},ease:"power2.in"}},{round(at,2)});')

# ---------- B1 hook  0 - 3.6
ov('b1', 0, 3.55, '''
<div class="tag" id="b1tag">LIMITED OFFER</div>
<div class="price" id="b1p"><span class="rs">₹</span>6,000</div>
<div class="stack"><div id="b1w1">COMPLETE</div><div id="b1w2" class="blue">BUSINESS</div><div id="b1w3">WEBSITE</div></div>''', 'ov top')
pop('#b1tag', 0.05, 30, .35)
slam('#b1p', t('aaru'))
J.append(f'tl.fromTo("#b1p .rs",{{color:"#FFFFFF"}},{{color:"#3867FF",duration:.3}},{t("aaru")+.3});')
for k, w in enumerate(['complete', 'business', 'website']):
    pop(f'#b1w{k+1}', t(w) - .05, 80, .4)

# ---------- B2 first ten  3.6 - 6.1
dots = ''.join(f'<i id="d{k}"></i>' for k in range(10))
ov('b2', 3.6, 6.05, f'''
<div class="tag" id="b2tag">OFFER</div>
<div class="kicker" id="b2k">FIRST</div>
<div class="mega" id="b2n">10</div>
<div class="dots" id="b2d">{dots}</div>
<div class="sub" id="b2s">MEMBERS ONLY</div>''', 'ov top')
pop('#b2tag', t('offer'), 30, .3)
pop('#b2k', t('first'), 40, .3)
slam('#b2n', t('ten'), 2.6)
for k in range(10):
    J.append(f'tl.fromTo("#d{k}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"back.out(3)"}},{round(t("ten")+.1+k*.06,2)});')
for k in range(7):  # 7 of 10 slots taken feel -> fill blue
    J.append(f'tl.to("#d{k}",{{backgroundColor:"#3867FF",borderColor:"#3867FF",duration:.12}},{round(t("maathrame")-.3+k*.05,2)});')
pop('#b2s', t('maathrame'), 40, .35)

# ---------- B3 premium design + pages 6.1 - 10.1
ov('b3', 6.1, 10.05, '''
<div class="kicker" id="b3k">MEE BUSINESS KI TAGGATTU</div>
<div class="h1"><span id="b3a">PREMIUM</span><br><span id="b3b" class="blue">DESIGN</span></div>
<div class="pages" id="b3p"><span class="pn" id="b3n">5</span><span class="pd">to</span><span class="pn" id="b3m">8</span><span class="pl">PAGES</span></div>''', 'ov top')
pop('#b3k', t('mee'), 30, .35)
pop('#b3a', t('premium'), 90, .45)
pop('#b3b', t('design'), 90, .45)
J.append(f'tl.to("#b3k, #b3a, #b3b",{{opacity:.0,y:-40,duration:.25,ease:"power2.in"}},{t("five")-.25});')
pop('#b3p', t('five'), 60, .4)
J.append(f'tl.fromTo("#b3m",{{textContent:5}},{{textContent:8,duration:.45,snap:{{textContent:1}},ease:"none"}},{t("eight")});')

# ---------- B4 integrations 10.1 - 15.05
chips = [('wa', 'WhatsApp', 'enquiries', 'whatsapp'), ('em', 'Email', 'email', 'mail'), ('ig', 'Instagram', 'instagram', 'insta'), ('yt', 'YouTube', 'youtube', 'yt')]
SVG = {
 'whatsapp': '<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 'insta': '<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="#fff"/></svg>',
 'yt': '<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z" fill="#fff"/></svg>',
}
ch = ''.join(f'<div class="chip" id="c{k}"><span class="ci">{SVG[ic]}</span><span>{lab}</span></div>' for k, (cid, lab, w, ic) in enumerate(chips))
ov('b4', 10.1, 15.0, f'''
<div class="kicker" id="b4k">INTEGRATIONS</div>
<div class="chips">{ch}</div>
<div class="h2" id="b4all">ALL <span class="blue">INCLUDED</span></div>''', 'ov top')
pop('#b4k', 10.12, 30, .3)
for k, (cid, lab, w, ic) in enumerate(chips):
    at = t('whatsapp') if k == 0 else t(w)
    J.append(f'tl.fromTo("#c{k}",{{opacity:0,x:-120,scale:.8}},{{opacity:1,x:0,scale:1,duration:.4,ease:"expo.out"}},{round(at,2)});')
    J.append(f'tl.fromTo("#c{k}",{{backgroundColor:"#3867FF"}},{{backgroundColor:"rgba(17,17,17,.78)",duration:.6}},{round(at+.4,2)});')
pop('#b4all', t('anni'), 60, .4)
for k in range(4):
    J.append(f'tl.to("#c{k}",{{backgroundColor:"#3867FF",duration:.15}},{round(t("anni")+k*.06,2)});')

# ---------- B5 features checklist 15.05 - 20.85
feats = [('animations', 'Stylish animations', 'stylish'), ('mobile', 'Mobile-friendly design', 'mobile'), ('seo', 'Google SEO', 'google'), ('ssl', 'SSL security', 'ssl')]
fl = ''.join(f'<div class="feat" id="f{k}"><span class="tick" id="ft{k}"><svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></span><span>{lab}</span></div>' for k, (_, lab, w) in enumerate(feats))
ov('b5', 15.05, 20.8, f'''
<div class="kicker" id="b5k">EVERY WEBSITE GETS</div>
<div class="feats">{fl}</div>
<div class="stamp" id="b5st">INCLUDED</div>''', 'ov top')
pop('#b5k', 15.1, 30, .3)
for k, (_, lab, w) in enumerate(feats):
    at = t(w)
    J.append(f'tl.fromTo("#f{k}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{round(at,2)});')
    J.append(f'tl.fromTo("#ft{k}",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:.35,ease:"back.out(2.5)"}},{round(at+.12,2)});')
J.append(f'tl.fromTo("#b5st",{{opacity:0,scale:2.4,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:.3,ease:"expo.out"}},{t("included")});')

# ---------- B6 hosting + maintenance free 20.85 - 24.5
ov('b6', 20.85, 24.45, '''
<div class="yr" id="y1"><span class="yn">1</span><span class="yt">YEAR<br><b>HOSTING</b></span></div>
<div class="yr" id="y2"><span class="yn">1</span><span class="yt">YEAR<br><b>MAINTENANCE</b></span></div>
<div class="free" id="free">FREE</div>''', 'ov top')
pop('#y1', t('one', 0) - .05, 70, .4)
pop('#y2', t('one', 1) - .05, 70, .4)
slam('#free', t('free'), 3)

# ---------- B7 not just that + promo video 24.5 - 30.7
ov('b7a', 24.5, 26.0, '''<div class="h1 center" id="b7a1">INKA<br><span class="blue">ANTHE KAADU.</span></div>''', 'ov mid')
pop('#b7a1', 24.55, 80, .45)
H.append('<div id="b7bg" class="clip panel" data-start="24.5" data-duration="6.2" data-track-index="2"><div class="glow" id="b7glow"></div><div class="grid"></div></div>')
H.append('<div class="phw" id="phw"><video id="pv" class="clip phv" src="assets/clips/mireajewels.mp4" data-start="26.0" data-duration="4.7" data-media-start="0.3" data-track-index="4" muted playsinline></video></div>')
ov('b7b', 26.0, 30.65, '''
<div class="phframe" id="phf"><div class="notch"></div><div class="rec" id="rec"><i></i>PROMO</div></div>
<div class="tag t2" id="b7tag">BONUS</div>
<div class="h2 low" id="b7h">SPECIAL <span class="blue">PROMO VIDEO</span><br><small>for your business</small></div>''', 'ov', 5)
J.append('tl.fromTo("#phw",{opacity:0,y:300,rotation:6,scale:.85},{opacity:1,y:0,rotation:0,scale:1,duration:.7,ease:"expo.out"},26.0);')
J.append('tl.fromTo("#phf",{opacity:0,y:300,rotation:6,scale:.85},{opacity:1,y:0,rotation:0,scale:1,duration:.7,ease:"expo.out"},26.0);')
J.append('tl.to("#phw, #phf",{y:-20,rotation:-1.5,duration:3.9,ease:"sine.inOut"},26.7);')
J.append('tl.fromTo("#rec i",{opacity:1},{opacity:.2,duration:.5,repeat:8,yoyo:true,ease:"none"},26.2);')
pop('#b7tag', 26.2, 30, .35)
pop('#b7h', t('special'), 60, .45)

# ---------- B8 recap price over montage 30.7 - 33.1
ov('b8', 30.7, 33.05, '''
<div class="kicker c" id="b8k">IDANTHA JUST</div>
<div class="price big" id="b8p"><span class="rs">₹</span>6,000</div>''', 'ov mid')
pop('#b8k', t('idantha'), 30, .3)
slam('#b8p', t('aaru', 1), 2.8)
J.append(f'tl.fromTo("#b8p",{{textShadow:"0 0 0px rgba(56,103,255,0)"}},{{textShadow:"0 0 80px rgba(56,103,255,.9)",duration:.4,yoyo:true,repeat:1}},{t("aaru",1)+.3});')

# ---------- B9 one week live 33.1 - 35.8
days = ''.join(f'<div class="day" id="dy{k}"><span>D{k+1}</span></div>' for k in range(7))
ov('b9', 33.1, 35.75, f'''
<div class="kicker" id="b9k">KEVALAM</div>
<div class="h1"><span id="b9a">ONE WEEK</span></div>
<div class="days">{days}</div>
<div class="live" id="b9l"><i></i>WEBSITE LIVE</div>''', 'ov top')
pop('#b9k', t('kevalam'), 30, .3)
pop('#b9a', t('one', 2), 80, .4)
for k in range(7):
    J.append(f'tl.fromTo("#dy{k}",{{backgroundColor:"rgba(26,26,26,.85)"}},{{backgroundColor:"#3867FF",duration:.1}},{round(t("week")+.15+k*.13,2)});')
J.append(f'tl.fromTo("#b9l",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.5)"}},{t("live")});')

# ---------- B10 portfolio wall 35.8 - 39.0 ("we are in the market")
SITES = ['vsnvastraa','rlselfdrive','mayurigold','gadiride','jacobtrends','sravsboutique','adhyatmik','aarvi','mccricket','noonioils',
 'kravingo','gvs','careerroots','inkspire','rcadda','nutira','emrs','skylimit','tarokem','nexora','rkv','saipriya','saixagri','tais',
 'wavebite','leadsspire','aadith','askus','alankar','mireajewels','ffh','trika','bhavyasree','mistyagro','ventura']
cols = [SITES[k::5] for k in range(5)]
wall = ''.join(f'<div class="col" id="col{k}">' + ''.join(f'<div class="wi" style="background-image:url(assets/wall/{n}.jpg)"></div>' for n in c + c[:3]) + '</div>' for k, c in enumerate(cols))
H.append(f'<div id="wall" class="clip panel" data-start="35.8" data-duration="3.2" data-track-index="2"><div class="wallin" id="wallin">{wall}</div><div class="wallshade"></div></div>')
J.append('tl.fromTo("#wallin",{scale:1.25,rotation:-8},{scale:1.05,rotation:-8,duration:3.2,ease:"power2.out"},35.8);')
for k in range(5):
    a, b = (-200, -900) if k % 2 == 0 else (-900, -200)
    J.append(f'tl.fromTo("#col{k}",{{y:{a}}},{{y:{b},duration:3.2,ease:"none"}},35.8);')
ov('b10', 35.8, 38.95, '''
<div class="num" id="b10n"><span id="b10c">0</span>+</div>
<div class="h2 center" id="b10h">BUSINESS WEBSITES<br><span class="blue">ALREADY LIVE</span></div>
<div class="sub c" id="b10s">Yours is next.</div>''', 'ov mid', 5)
pop('#b10n', 35.85, 60, .4)
J.append('tl.fromTo("#b10c",{textContent:0},{textContent:30,duration:1.1,snap:{textContent:1},ease:"power3.out"},35.9);')
pop('#b10h', 36.3, 50, .4)
pop('#b10s', t('miss'), 40, .35)

# ---------- B11 CTA 39.0 - 45
H.append('<div id="cta" class="clip panel" data-start="39.0" data-duration="6.0" data-track-index="2"><div class="glow" id="ctaglow"></div><div class="grid"></div></div>')
ov('b11', 39.0, END, '''
<img class="logo" id="lg" src="assets/logo-white.png"><img class="vchar" id="vc" src="assets/v-pose-pointing-up.png">
<div class="kicker c" id="ck">CALL NOW</div>
<div class="phone" id="ph">+91 63636 04062</div>
<div class="ctaline" id="cl"></div>
<div class="offerpill" id="op"><span class="rs">₹</span>6,000 &nbsp;·&nbsp; First 10 only &nbsp;·&nbsp; Live in 1 week</div>
<div class="tagline" id="tg">We Build. You Grow.</div>''', 'ov mid', 5)
J.append('tl.fromTo("#ctaglow",{scale:.6,opacity:0},{scale:1.2,opacity:1,duration:2,ease:"power2.out"},39.0);')
pop('#ck', 39.05, 30, .35)
J.append(f'tl.fromTo("#ph",{{opacity:0,scale:.7,filter:"blur(20px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.55,ease:"expo.out"}},{t("number")});')
J.append(f'tl.fromTo("#cl",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"expo.inOut"}},{t("number")+.3});')
J.append(f'tl.fromTo("#ph",{{scale:1}},{{scale:1.06,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut"}},{t("call",0)});')
pop('#op', 41.6, 40, .45)
pop('#lg', 42.1, 30, .5)
pop('#tg', 42.5, 30, .5)
J.append('tl.fromTo("#vc",{opacity:0,y:300},{opacity:1,y:0,duration:.7,ease:"back.out(1.6)"},41.75);')

J.append('tl.to(".brandbug",{opacity:0,duration:.3},38.7);')
# ---------- captions (word synced)
toks = [(li, w) for li, l in enumerate(LINES) for w in l.split()]
assert len(toks) == len(W), (len(toks), len(W))
groups, cur = [], []
for i, (li, w) in enumerate(toks):
    if cur and (toks[cur[-1]][0] != li or len(cur) >= 4 or re.search(r'[,.!?]$', toks[cur[-1]][1])):
        groups.append(cur); cur = []
    cur.append(i)
groups.append(cur)
KW = {'aaru','vela','rupayalake','rupayalake!','ten','premium','whatsapp','email,','instagram,','youtube','free!','one','week','live','call','special','video','seo,','ssl'}
for gi, g in enumerate(groups):
    s = W[g[0]]['s']; e = W[groups[gi+1][0]]['s'] if gi + 1 < len(groups) else min(W[g[-1]]['e'] + .6, 41.9)
    e = min(e, W[g[-1]]['e'] + .7)
    sp = ''.join(f'<span class="cw{" kw" if toks[i][1].lower().strip(".!?,") in {k.strip(".!?,") for k in KW} else ""}" id="g{gi}w{j}">{esc(toks[i][1])}</span> ' for j, i in enumerate(g))
    H.append(f'<div id="g{gi}" class="clip cap" data-start="{round(s-.04,2)}" data-duration="{round(e-s+.04,2)}" data-track-index="9"><div class="capin">{sp}</div></div>')
    for j, i in enumerate(g):
        ws = W[i]['s']
        J.append(f'tl.fromTo("#g{gi}w{j}",{{opacity:.35,y:10}},{{opacity:1,y:0,duration:.14,ease:"power2.out"}},{round(max(ws, s-.04),2)});')
        J.append(f'tl.fromTo("#g{gi}w{j}",{{backgroundColor:"rgba(56,103,255,0)"}},{{backgroundColor:"rgba(56,103,255,1)",duration:.06}},{round(ws,2)});')
        J.append(f'tl.to("#g{gi}w{j}",{{backgroundColor:"rgba(56,103,255,0)",duration:.1}},{round(min(W[i]["e"], s+(e-s)-.12),2)});')

seen = set(); J2 = []
for line in J:
    m = re.match(r'tl\.fromTo\("([^"]+)",(\{.*?\}),\{', line)
    if m:
        if m.group(1) in seen:
            line = line.replace('},{', '},{immediateRender:false,', 1)
        seen.add(m.group(1))
    J2.append(line)
J = J2
CSS = open(os.path.join(D, 'style.css')).read()
doc = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<title>Vee Create 6000 offer</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family:'IDisp'; font-weight:900; src:url('assets/fonts/InterDisplay-Black.otf') format('opentype'); }}
@font-face {{ font-family:'IDisp'; font-weight:700; src:url('assets/fonts/InterDisplay-Bold.otf') format('opentype'); }}
@font-face {{ font-family:'ISemi'; font-weight:600; src:url('assets/fonts/Inter-SemiBold.otf') format('opentype'); }}
{CSS}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div class="bgfill"></div>
{chr(10).join(H)}
<div id="tint"></div>
<div class="scrim"></div>
<div id="flash"></div>
<div class="brandbug"><img src="assets/logo-white.png"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(os.path.join(P, 'index.html'), 'w').write(doc)
print('ok', len(CUTS), 'cuts', len(groups), 'caption groups')
