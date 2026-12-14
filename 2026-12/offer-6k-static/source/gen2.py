"""Vee Create 6k offer reel, v2: device-led art direction."""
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
            if c == n: return round(w['s'], 2)
            c += 1
    raise KeyError(word)

H, J = [], []
r = lambda x: round(x, 2)
TP = 'transformPerspective:1600'

# ---------------------------------------------------------------- phones
VN = [0]
def phone(pid, Wd, top, clips, z=5, still=None, cls=''):
    """clips: list of (start, end, clip, media_start). Base: centered horizontally."""
    b = round(Wd * 0.034); sw = Wd - 2 * b; sh = round(sw * 16 / 9); Ht = sh + 2 * b
    vids = ''
    for (s, e, c, ms) in clips:
        VN[0] += 1
        vids += (f'<video id="v{VN[0]}" class="clip sv" src="assets/clips/{c}.mp4" data-start="{s}" '
                 f'data-duration="{r(e-s)}" data-media-start="{ms}" data-track-index="1" muted playsinline></video>')
    if still: vids += f'<div class="still" style="background-image:url(assets/wall/{still}.jpg)"></div>'
    H.append(f'<div class="phone {cls}" id="{pid}" style="left:{540-Wd//2}px;top:{top}px;width:{Wd}px;height:{Ht}px;'
             f'border-radius:{round(Wd*.12)}px;padding:{b}px;z-index:{z}">'
             f'<div class="scr" style="border-radius:{round(Wd*.12)-b}px">{vids}<div class="glare"></div></div>'
             f'<i class="cam"></i></div>')

def grp(gid, inner, z=10):
    H.append(f'<div class="grp" id="{gid}" style="z-index:{z}">{inner}</div>')

def show(sel, at, dur=.01):
    J.append(f'tl.to("{sel}",{{opacity:1,duration:{dur}}},{r(at)});')
def hide(sel, at, dur=.01):
    J.append(f'tl.to("{sel}",{{opacity:0,duration:{dur}}},{r(at)});')

def rise(sel, at, y=70, dur=.6, blur=10, ease='expo.out', stagger=0):
    st = f',stagger:{stagger}' if stagger else ''
    J.append(f'tl.fromTo("{sel}",{{opacity:0,y:{y},filter:"blur({blur}px)"}},'
             f'{{opacity:1,y:0,filter:"blur(0px)",duration:{dur},ease:"{ease}"{st}}},{r(at)});')
def mask(sel, at, dur=.7, stagger=.05):  # line/char mask reveal: inner span slides up
    J.append(f'tl.fromTo("{sel}",{{yPercent:110}},{{yPercent:0,duration:{dur},ease:"expo.out",stagger:{stagger}}},{r(at)});')
def leave(sel, at, dur=.35, y=-50):
    J.append(f'tl.to("{sel}",{{opacity:0,y:{y},filter:"blur(12px)",duration:{dur},ease:"power2.in"}},{r(at)});')
def move(sel, at, dur=.8, ease='expo.inOut', **kw):
    props = ','.join(f'{k}:{v}' for k, v in kw.items())
    J.append(f'tl.to("{sel}",{{{props},{TP},duration:{dur},ease:"{ease}"}},{r(at)});')

def chars(txt, cls='ch'):
    return ''.join(f'<span class="m"><span class="{cls}">{esc(c) if c != " " else "&nbsp;"}</span></span>' for c in txt)
def mline(txt, cls='', inner='ln'):
    return f'<span class="m {cls}"><span class="{inner}">{txt}</span></span>'

ICON = {
 'wa': '<path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 'ig': '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
 'yt': '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z" fill="currentColor"/>',
 'lock': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'call': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'play': '<path d="m7 4 13 8-13 8z" fill="currentColor"/>',
}
def ico(n, s=40, sw=2):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'

# ================================================================ S1 hook 0 - 3.6
phone('P1', 580, 830, [
    (0.0, 1.75, 'rlselfdrive', 0.25), (1.75, 3.6, 'vsnvastraa', 2.2), (3.6, 6.1, 'mayurigold', 0.2),
    (6.1, 8.8, 'gadiride', 0.3), (8.8, 10.1, 'sravsboutique', 3.6),
    (10.1, 11.35, 'wa-rl', 6.1), (11.35, 12.05, 'lead-careerroots', 4.0), (12.05, 12.85, 'inkspire', 1.0),
    (12.85, 14.05, 'yt-mccricket', 3.2), (14.05, 15.05, 'wa-gvs', 5.0),
    (15.05, 16.45, 'adhyatmik', 2.75), (16.45, 17.75, 'kravingo', 1.0), (17.75, 18.85, 'nutira', 1.0), (18.85, 21.2, 'emrs', 1.0)], z=6)
J.append(f'tl.fromTo("#P1",{{y:900,rotationX:38,scale:.9,opacity:0,{TP}}},{{y:0,rotationX:0,scale:1,opacity:1,duration:1.0,ease:"expo.out"}},0);')
J.append('tl.to("#P1",{scale:1.04,duration:2.4,ease:"none"},1.0);')
grp('S1', f'''
<div class="lab abs" style="left:70px;top:178px" id="s1lab"><i class="dot"></i>LIMITED OFFER &nbsp;/&nbsp; 10 SLOTS</div>
<div class="abs price" style="left:58px;top:232px" id="s1p">{chars("₹6,000", "pc")}</div>
<div class="abs h-xl s1h" style="left:70px;top:486px;width:960px">
  {mline('Complete', 'w1')} {mline('<em>business</em>', 'w2')}<br>{mline('website.', 'w3')}
</div>''')
show('#S1', 0)
rise('#s1lab', 0.05, 20, .5, 6)
J.append(f'tl.fromTo("#s1p .pc",{{yPercent:115}},{{yPercent:0,duration:.75,ease:"expo.out",stagger:.045}},{t("aaru")-.08});')
J.append(f'tl.fromTo("#s1p .pc:first-child",{{color:"#F4F2EE"}},{{color:"#3867FF",duration:.4}},{t("aaru")+.5});')
for k, w in enumerate(['complete', 'business', 'website']):
    mask(f'#S1 .w{k+1} .ln', t(w) - .06, .6)
leave('#S1', 3.42)

# ================================================================ S2 first ten 3.6 - 6.1
move('#P1', 3.45, .8, x=-232, y=-230, scale=.8, rotationY=24)
slots = ''.join(f'<i class="slot" id="sl{k}"><b>{k+1:02d}</b></i>' for k in range(10))
grp('S2', f'''
<div class="lab abs" style="left:600px;top:470px" id="s2lab">THE OFFER</div>
<div class="abs serif" style="left:596px;top:520px;font-size:120px" id="s2a">First</div>
<div class="abs ten" style="left:584px;top:616px" id="s2n">{chars("10", "tc")}</div>
<div class="abs slots" style="left:604px;top:1000px">{slots}</div>
<div class="abs h-md" style="left:600px;top:1180px;width:420px" id="s2s">{mline('members', 'q1')}<br>{mline('<em>only.</em>', 'q2')}</div>''')
show('#S2', 3.6)
rise('#s2lab', 3.62, 20, .45, 6)
rise('#s2a', t('first') - .05, 40, .55, 10)
J.append(f'tl.fromTo("#s2n .tc",{{yPercent:115}},{{yPercent:0,duration:.7,ease:"expo.out",stagger:.07}},{t("ten")-.05});')
J.append(f'tl.fromTo(".slot",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2.4)",stagger:.045}},{t("ten")+.15});')
mask('#S2 .q1 .ln, #S2 .q2 .ln', t('members'), .6, .12)
leave('#S2', 5.95)

# ================================================================ S3 premium design + pages 6.1 - 10.1
phone('P2', 600, 760, [(6.1, 8.9, 'aarvi', 0.6)], z=4)
phone('P3', 600, 760, [(6.1, 8.9, 'jacobtrends', 1.1)], z=4)
move('#P1', 5.95, .85, x=0, y=-190, scale=.7, rotationY=0)
for pid, sx in (('P2', -1), ('P3', 1)):
    J.append(f'tl.fromTo("#{pid}",{{x:{sx*900},y:-150,scale:.56,rotationY:{-sx*35},opacity:0,{TP}}},'
             f'{{x:{sx*300},y:-150,scale:.56,rotationY:{-sx*26},opacity:1,duration:.95,ease:"expo.out"}},6.1);')
    J.append(f'tl.to("#{pid}",{{x:{sx*330},duration:2.6,ease:"none"}},7.05);')
    J.append(f'tl.to("#{pid}",{{x:{sx*1000},opacity:0,rotationY:{-sx*50},duration:.6,ease:"expo.in"}},{t("five")-.55});')
grp('S3', f'''
<div class="lab abs" style="left:70px;top:190px" id="s3lab">MEE BUSINESS KI TAGGATTU</div>
<div class="abs h-xl" style="left:70px;top:240px;width:960px">{mline('Premium', 'p1')} {mline('<em>design.</em>', 'p2')}</div>''')
show('#S3', 6.1)
rise('#s3lab', t('mee'), 20, .5, 6)
mask('#S3 .p1 .ln', t('premium') - .05, .65)
mask('#S3 .p2 .ln', t('design') - .05, .65)
leave('#S3', t('five') - .4)
# pages sub-scene
move('#P1', t('five') - .45, .85, x=210, y=-120, scale=.78, rotationY=-18)
pagelist = ''.join(f'<div class="pg"><span>{n:02d}</span>{nm}</div>' for n, nm in enumerate(['Home', 'About', 'Services', 'Gallery', 'Contact'], 1))
grp('S3b', f'''
<div class="lab abs" style="left:70px;top:520px" id="pglab">YOUR WEBSITE</div>
<div class="abs pnum" style="left:58px;top:560px"><span class="m"><span class="pn" id="pn5">05</span></span><span class="pdash">–</span><span class="m"><span class="pn blue" id="pn8">08</span></span></div>
<div class="abs serif" style="left:72px;top:760px;font-size:110px" id="pgw">pages</div>
<div class="abs pglist" style="left:76px;top:930px">{pagelist}</div>''')
show('#S3b', t('five') - .1)
rise('#pglab', t('five') - .1, 20, .4, 6)
mask('#pn5', t('five'), .6)
mask('#pn8', t('eight'), .6)
rise('#pgw', t('pages') - .1, 40, .5, 10)
J.append(f'tl.fromTo(".pg",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.45,ease:"expo.out",stagger:.09}},{t("pages")+.05});')
leave('#S3b', 9.95)

# ================================================================ S4 integrations 10.1 - 15.05
move('#P1', 9.85, .85, x=190, y=-330, scale=.84, rotationY=-10)
chips = [('wa', 'WhatsApp', 'enquiries', 'whatsapp', 60, 560), ('mail', 'Email', 'leads to inbox', 'email', 60, 730),
         ('ig', 'Instagram', 'feed & follow', 'instagram', 60, 900), ('yt', 'YouTube', 'videos on site', 'youtube', 60, 1070)]
ch = ''.join(f'<div class="chip abs" id="ch{k}" style="left:{x}px;top:{y}px"><span class="ci">{ico(ic, 42)}</span>'
             f'<span><b>{lab}</b><small>{sub}</small></span></div>' for k, (ic, lab, sub, w, x, y) in enumerate(chips))
grp('S4', f'''
<div class="lab abs" style="left:70px;top:176px" id="s4lab">BUILT-IN</div>
<div class="abs h-lg" style="left:70px;top:222px;width:960px">{mline('Every enquiry,', 'i1')}<br>{mline('<em>straight to you.</em>', 'i2')}</div>
{ch}
<div class="abs h-lg" style="left:70px;top:222px;width:960px" id="s4all">{mline('All of it.', 'a1')}<br>{mline('<em>Included.</em>', 'a2')}</div>''', z=11)
show('#S4', 10.1)
rise('#s4lab', 10.12, 20, .4, 6)
mask('#S4 .i1 .ln, #S4 .i2 .ln', 10.15, .7, .12)
for k, (ic, lab, sub, w, x, y) in enumerate(chips):
    at = t('whatsapp') if k == 0 else t(w)
    sx = -1 if x < 300 else 1
    J.append(f'tl.fromTo("#ch{k}",{{opacity:0,x:{sx*120},scale:.85,filter:"blur(8px)"}},{{opacity:1,x:0,scale:1,filter:"blur(0px)",duration:.55,ease:"expo.out"}},{r(at-.05)});')
    J.append(f'tl.fromTo("#ch{k} .ci",{{backgroundColor:"#3867FF"}},{{backgroundColor:"#1E2233",duration:.8}},{r(at+.5)});')
    J.append(f'tl.fromTo("#P1",{{scale:.84}},{{scale:.855,duration:.12,yoyo:true,repeat:1,ease:"power2.out"}},{r(at)});')
leave('#S4 .i1, #S4 .i2', t('anni') - .3, .25)
mask('#S4 .a1 .ln, #S4 .a2 .ln', t('anni'), .6, .1)
J.append(f'tl.to(".chip .ci",{{backgroundColor:"#3867FF",duration:.2,stagger:.06}},{t("anni")+.1});')
leave('#S4', 14.92, .3)

# ================================================================ S5 features 15.05 - 20.85
move('#P1', 14.85, .9, x=215, y=-250, scale=.9, rotationY=-16)
feats = [('Stylish', 'animations', 'stylish'), ('Mobile', 'friendly', 'mobile'), ('Google', 'SEO', 'google'), ('SSL', 'security', 'ssl')]
fl = ''.join(f'<div class="ft" id="ft{k}"><span class="fi">{k+1:02d}</span><span class="fx">{a}<br><em>{b}</em></span></div>' for k, (a, b, w) in enumerate(feats))
grp('S5', f'''
<div class="lab abs" style="left:70px;top:190px" id="s5lab">EVERY WEBSITE GETS</div>
<div class="abs fts" style="left:70px;top:250px">{fl}</div>
<div class="abs url" id="url" style="left:520px;top:300px">{ico('lock', 30, 2.4)}<span>https://<b>yourbusiness</b>.com</span></div>
<div class="abs incl" style="left:70px;top:1270px" id="incl">{mline('— all <em>included.</em>', 'n1')}</div>''')
show('#S5', 15.05)
rise('#s5lab', 15.06, 20, .4, 6)
for k, (a, b, w) in enumerate(feats):
    at = t(w)
    J.append(f'tl.fromTo("#ft{k}",{{opacity:0,x:-60,filter:"blur(8px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.55,ease:"expo.out"}},{r(at-.05)});')
    J.append(f'tl.fromTo("#ft{k} .fi",{{color:"#8A8F98"}},{{color:"#3867FF",duration:.2}},{r(at)});')
    if k:
        J.append(f'tl.to("#ft{k-1}",{{opacity:.32,duration:.3}},{r(at)});')
        J.append(f'tl.to("#ft{k-1} .fi",{{color:"#8A8F98",duration:.3}},{r(at)});')
J.append(f'tl.fromTo("#url",{{opacity:0,y:30,scale:.9}},{{opacity:1,y:0,scale:1,duration:.5,ease:"back.out(2)"}},{t("ssl")});')
J.append(f'tl.to(".ft",{{opacity:1,duration:.3,stagger:.04}},{t("included")-.1});')
mask('#S5 .n1 .ln', t('included') - .1, .6)
leave('#S5', 20.7, .3)
J.append(f'tl.to("#P1",{{x:1100,rotationY:-55,opacity:0,{TP},duration:.7,ease:"expo.in"}},20.55);')

# ================================================================ S6 hosting / maintenance / free 20.85 - 24.5
H.append('<div class="amb" id="amb"><video id="ambv" class="clip ambv" src="assets/clips/tarokem.mp4" data-start="20.85" data-duration="3.65" data-media-start="0.5" data-track-index="2" muted playsinline></video></div>')
grp('S6', f'''
<div class="abs yr" style="left:70px;top:330px" id="yr1"><span class="lab">ONE YEAR</span><div class="h-xl">{mline('Hosting', 'h1')}</div></div>
<div class="abs yr" style="left:70px;top:590px" id="yr2"><span class="lab">ONE YEAR</span><div class="h-xl">{mline('Maintenance', 'h2')}</div></div>
<div class="abs free" style="left:40px;top:820px" id="free">{chars("Free.", "fc")}</div>
<div class="abs fline" style="left:76px;top:1240px;width:930px" id="fline"></div>''')
show('#amb', 20.85, .4); hide('#amb', 24.3, .3)
J.append('tl.fromTo("#amb",{scale:1.25},{scale:1.05,duration:3.7,ease:"none"},20.85);')
show('#S6', 20.85)
J.append(f'tl.fromTo("#yr1 .lab",{{opacity:0}},{{opacity:1,duration:.3}},{t("one",0)});')
mask('#S6 .h1 .ln', t('hosting') - .1, .6)
J.append(f'tl.fromTo("#yr2 .lab",{{opacity:0}},{{opacity:1,duration:.3}},{t("one",1)});')
mask('#S6 .h2 .ln', t('maintenance') - .1, .6)
J.append(f'tl.fromTo("#free .fc",{{yPercent:110,rotation:6}},{{yPercent:0,rotation:0,duration:.75,ease:"expo.out",stagger:.05}},{t("completely")+.1});')
J.append(f'tl.fromTo("#fline",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"expo.inOut"}},{t("free")});')
leave('#S6', 24.35, .3)

# ================================================================ S7 not only that + promo video 24.5 - 30.7
grp('S7a', f'''<div class="abs h-xl c" style="left:0;top:690px;width:1080px">{mline('Inka anthe', 'k1')}<br>{mline('<em>kaadu.</em>', 'k2')}</div>''')
show('#S7a', 24.5)
mask('#S7a .k1 .ln', t('inka') - .05, .6)
mask('#S7a .k2 .ln', t('kaadandi') - .1, .65)
J.append(f'tl.to("#S7a",{{scale:.6,opacity:0,filter:"blur(16px)",duration:.45,ease:"power3.in"}},25.6);')
phone('P4', 520, 620, [(26.0, 30.7, 'mireajewels', 0.3)], z=7)
phone('P5', 520, 600, [(26.0, 30.7, 'sravsboutique', 4.8)], z=5)
phone('P6', 520, 600, [(26.0, 30.7, 'vsnvastraa', 4.0)], z=5)
J.append(f'tl.fromTo("#P4",{{y:1100,rotation:8,scale:.9,opacity:0,{TP}}},{{y:0,rotation:0,scale:1,opacity:1,duration:.95,ease:"expo.out"}},25.9);')
for pid, sx in (('P5', -1), ('P6', 1)):
    J.append(f'tl.fromTo("#{pid}",{{x:0,y:200,scale:.6,rotationY:0,opacity:0,{TP}}},'
             f'{{x:{sx*330},y:40,scale:.74,rotationY:{-sx*30},opacity:.55,duration:1.1,ease:"expo.out"}},26.15);')
J.append('tl.to("#P4",{y:-24,duration:3.6,ease:"sine.inOut"},26.9);')
J.append('tl.to("#P4, #P5, #P6",{opacity:0,filter:"blur(14px)",scale:.8,duration:.4,ease:"power2.in"},30.5);')
grp('S7b', f'''
<div class="lab abs pill" style="left:70px;top:180px" id="bonus">BONUS</div>
<div class="abs h-lg" style="left:70px;top:250px;width:960px">{mline('Special', 'v1')} {mline('<em>promo video</em>', 'v2')}</div>
<div class="abs lab" style="left:70px;top:395px" id="s7sub">FOR YOUR BUSINESS, ONCE YOUR WEBSITE IS LIVE</div>
<div class="abs recpill" style="left:640px;top:520px" id="scrub"><i></i>REC &nbsp;PROMO</div>''', z=12)
show('#S7b', 26.0)
J.append('tl.fromTo("#bonus",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"},26.1);')
mask('#S7b .v1 .ln', t('special') - .3, .6)
mask('#S7b .v2 .ln', t('video') - .15, .6)
rise('#s7sub', t('promote') - .2, 16, .45, 6)
rise('#scrub', 26.6, 30, .5, 6)
J.append('tl.fromTo("#scrub i",{opacity:1},{opacity:.15,duration:.45,yoyo:true,repeat:7,ease:"none"},27.0);')
leave('#S7b', 30.45, .3)

# ================================================================ S8 price recap 30.7 - 33.1
row = ['leadsspire', 'tarokem', 'saixagri', 'tais', 'wavebite', 'ffh', 'aadith', 'askus', 'nexora', 'alankar']
rw = ''.join(f'<div class="mini"><div class="still" style="background-image:url(assets/wall/{n}.jpg)"></div></div>' for n in row + row[:4])
grp('S8', f'''
<div class="abs serif" style="left:70px;top:250px;font-size:110px" id="s8a">Idantha just</div>
<div class="abs price big" style="left:52px;top:370px" id="s8p">{chars("₹6,000", "pc2")}</div>
<div class="abs rowwrap" style="left:0;top:850px"><div class="rowin" id="rowin">{rw}</div></div>''')
show('#S8', 30.6)
J.append('tl.fromTo("#rowin",{x:120},{x:-1650,duration:2.6,ease:"power1.inOut"},30.6);')
J.append('tl.fromTo(".mini",{opacity:0,y:200},{opacity:1,y:0,duration:.6,ease:"expo.out",stagger:.04},30.6);')
rise('#s8a', t('idantha') - .05, 40, .5, 10)
J.append(f'tl.fromTo("#s8p .pc2",{{yPercent:115}},{{yPercent:0,duration:.7,ease:"expo.out",stagger:.045}},{t("aaru",1)-.1});')
J.append(f'tl.fromTo("#s8p .pc2:first-child",{{color:"#F4F2EE"}},{{color:"#3867FF",duration:.4}},{t("aaru",1)+.4});')
leave('#S8', 32.95, .3)

# ================================================================ S9 one week 33.1 - 35.8
phone('P7', 560, 980, [(33.1, 35.9, 'rkv', 1.0)], z=6)
days = ''.join(f'<div class="dy" style="left:{k*146}px"><i></i><span>DAY {k+1}</span></div>' for k in range(7))
grp('S9', f'''
<div class="lab abs" style="left:70px;top:190px" id="s9lab">KEVALAM</div>
<div class="abs h-xl" style="left:70px;top:240px;width:960px">{mline('One', 'o1')} {mline('<em>week.</em>', 'o2')}</div>
<div class="abs track" style="left:90px;top:560px"><div class="tline"></div><div class="tfill" id="tfill"></div>{days}</div>
<div class="abs live" style="left:70px;top:740px" id="live"><i></i>Website live</div>''')
show('#S9', 33.1)
rise('#s9lab', t('kevalam') - .05, 20, .4, 6)
mask('#S9 .o1 .ln', t('one', 2) - .1, .6)
mask('#S9 .o2 .ln', t('week') - .1, .6)
J.append('tl.fromTo(".dy",{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.04},33.3);')
J.append(f'tl.fromTo("#tfill",{{scaleX:0}},{{scaleX:1,duration:{r(t("live")-t("week")-.1)},ease:"power1.inOut"}},{t("week")+.1});')
J.append(f'tl.fromTo("#live",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2.5)"}},{t("live")});')
J.append(f'tl.fromTo("#live i",{{scale:1}},{{scale:1.6,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"}},{t("live")+.3});')
J.append(f'tl.fromTo("#P7",{{x:200,y:900,rotation:-10,opacity:0,{TP}}},{{x:180,y:0,rotation:-7,opacity:1,duration:1.0,ease:"expo.out"}},{t("week")-.3});')
leave('#S9, #P7', 35.65, .3)

# ================================================================ S10 portfolio wall 35.8 - 39.0
SITES = ['vsnvastraa','rlselfdrive','mayurigold','gadiride','jacobtrends','sravsboutique','adhyatmik','aarvi','mccricket','noonioils',
 'kravingo','gvs','careerroots','inkspire','rcadda','nutira','emrs','skylimit','tarokem','nexora','rkv','saipriya','saixagri','tais',
 'wavebite','leadsspire','aadith','askus','alankar','mireajewels','ffh','trika','bhavyasree','mistyagro','ventura']
cols = [SITES[k::5] for k in range(5)]
wall = ''.join(f'<div class="col" id="col{k}">' + ''.join(f'<div class="wi" style="background-image:url(assets/wall/{n}.jpg)"></div>' for n in c + c[:3]) + '</div>' for k, c in enumerate(cols))
H.append(f'<div class="wall" id="wall"><div class="wallin" id="wallin">{wall}</div><div class="wallshade"></div></div>')
show('#wall', 35.75, .3); hide('#wall', 38.85, .25)
J.append('tl.fromTo("#wallin",{rotationX:38,rotationZ:-14,scale:1.25,transformPerspective:1400},{rotationX:22,rotationZ:-10,scale:1.0,duration:3.3,ease:"power2.out"},35.75);')
for k in range(5):
    a, b = (-150, -950) if k % 2 == 0 else (-950, -150)
    J.append(f'tl.fromTo("#col{k}",{{y:{a}}},{{y:{b},duration:3.3,ease:"none"}},35.75);')
grp('S10', f'''
<div class="abs num c" style="left:0;top:560px;width:1080px" id="b10n"><span id="b10c">0</span>+</div>
<div class="abs h-lg c" style="left:0;top:880px;width:1080px">{mline('business websites', 'x1')}<br>{mline('<em>already live.</em>', 'x2')}</div>
<div class="abs lab c" style="left:0;top:1120px;width:1080px" id="b10s">YOURS IS NEXT</div>''', z=12)
show('#S10', 35.8)
rise('#b10n', 35.85, 60, .5, 10)
J.append('tl.fromTo("#b10c",{textContent:0},{textContent:30,duration:1.2,snap:{textContent:1},ease:"power3.out"},35.9);')
mask('#S10 .x1 .ln, #S10 .x2 .ln', 36.25, .65, .12)
rise('#b10s', t('miss') - .1, 20, .45, 6)
leave('#S10', 38.85, .3)

# ================================================================ S11 CTA 39 - 45
grp('S11', f'''
<img class="abs" id="lg" src="assets/logo-white.png" style="left:350px;top:250px;width:380px">
<div class="abs lab c" style="left:0;top:520px;width:1080px" id="ck">CALL NOW</div>
<div class="abs callbtn" style="left:470px;top:590px" id="cb"><i class="ring" id="rg1"></i><i class="ring" id="rg2"></i><span>{ico('call', 60, 2.2)}</span></div>
<div class="abs phonenum c" style="left:0;top:760px;width:1080px" id="ph">{chars("+91 63636 04062", "nc")}</div>
<div class="abs offer c" style="left:0;top:930px;width:1080px" id="op"><span><b>₹6,000</b> &nbsp;·&nbsp; First 10 only &nbsp;·&nbsp; Live in 1 week</span></div>
<div class="abs serif c" style="left:0;top:1040px;width:1080px;font-size:76px" id="tg">We build. <span class="blue">You grow.</span></div>
<img class="abs" id="vc" src="assets/v-pose-pointing-up.png" style="left:290px;top:1240px;width:500px">''', z=12)
show('#S11', 39.0)
rise('#ck', 39.02, 20, .4, 6)
J.append('tl.fromTo("#cb",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.6,ease:"back.out(2)"},39.1);')
for k, rg in enumerate(('#rg1', '#rg2')):
    J.append(f'tl.fromTo("{rg}",{{scale:1,opacity:.7}},{{scale:2.2,opacity:0,duration:1.2,ease:"power2.out",repeat:3}},{39.4+k*.6});')
J.append(f'tl.fromTo("#ph .nc",{{yPercent:115}},{{yPercent:0,duration:.6,ease:"expo.out",stagger:.03}},{t("number")-.2});')
J.append(f'tl.to("#cb span",{{rotation:14,duration:.08,yoyo:true,repeat:7,ease:"sine.inOut"}},{t("call")});')
rise('#op', 41.6, 30, .5, 8)
rise('#lg', 41.9, 20, .5, 6)
rise('#tg', 42.2, 30, .55, 8)
J.append('tl.fromTo("#vc",{opacity:0,y:320},{opacity:1,y:0,duration:.8,ease:"back.out(1.5)"},41.75);')

# ================================================================ captions
toks = [(li, w) for li, l in enumerate(LINES) for w in l.split()]
assert len(toks) == len(W), (len(toks), len(W))
groups, cur = [], []
for i, (li, w) in enumerate(toks):
    if cur and (toks[cur[-1]][0] != li or len(cur) >= 3 or len(' '.join(toks[j][1] for j in cur + [i])) > 24
                or re.search(r'[,.!?]$', toks[cur[-1]][1])):
        groups.append(cur); cur = []
    cur.append(i)
groups.append(cur)
for gi, g in enumerate(groups):
    s = W[g[0]]['s']
    e = W[groups[gi + 1][0]]['s'] if gi + 1 < len(groups) else W[g[-1]]['e'] + .5
    e = min(e, W[g[-1]]['e'] + .6)
    sp = ' '.join(f'<span class="cw" id="g{gi}w{j}">{esc(toks[i][1].rstrip(",."))}</span>' for j, i in enumerate(g))
    H.append(f'<div id="g{gi}" class="clip cap" data-start="{r(s-.05)}" data-duration="{r(e-s+.05)}" data-track-index="9"><div class="capin" id="g{gi}in">{sp}</div></div>')
    J.append(f'tl.fromTo("#g{gi}in",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.18,ease:"power2.out"}},{r(s-.05)});')
    for j, i in enumerate(g):
        J.append(f'tl.fromTo("#g{gi}w{j}",{{color:"rgba(244,242,238,.45)"}},{{color:"#F4F2EE",duration:.08}},{r(max(W[i]["s"], s))});')

# ---------------------------------------------------------------- ambient
J.append('tl.fromTo("#blobA",{x:-120,y:-80},{x:160,y:220,duration:45,ease:"sine.inOut"},0);')
J.append('tl.fromTo("#blobB",{x:120,y:120},{x:-180,y:-260,duration:45,ease:"sine.inOut"},0);')
J.append('tl.fromTo("#grain",{x:0,y:0},{x:-40,y:-30,duration:45,ease:"steps(270)"},0);')
J.append('tl.to(".bug",{opacity:0,duration:.3},38.8);')

# immediateRender:false on repeated fromTo of the same target
seen, J2 = set(), []
for line in J:
    m = re.match(r'tl\.fromTo\("([^"]+)"', line)
    if m:
        if m.group(1) in seen: line = line.replace('},{', '},{immediateRender:false,', 1)
        seen.add(m.group(1))
    J2.append(line)

CSS = open(os.path.join(D, 'style2.css')).read()
doc = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<title>Vee Create 6000 offer</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family:'IDisp'; font-weight:900; src:url('assets/fonts/InterDisplay-Black.otf') format('opentype'); }}
@font-face {{ font-family:'IDisp'; font-weight:700; src:url('assets/fonts/InterDisplay-Bold.otf') format('opentype'); }}
@font-face {{ font-family:'ISemi'; font-weight:600; src:url('assets/fonts/Inter-SemiBold.otf') format('opentype'); }}
@font-face {{ font-family:'ISerif'; font-style:italic; font-weight:400; src:url('assets/fonts/InstrumentSerif-Italic.woff2') format('woff2'); }}
@font-face {{ font-family:'ISerif'; font-style:normal; font-weight:400; src:url('assets/fonts/InstrumentSerif-Regular.woff2') format('woff2'); }}
{CSS}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div class="bg"><div class="blob" id="blobA"></div><div class="blob b2" id="blobB"></div><div class="vig"></div></div>
{chr(10).join(H)}
<div class="grain" id="grain"></div>
<img class="bug" src="assets/logo-white.png">
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(J2)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(os.path.join(P, 'index.html'), 'w').write(doc)
print('ok', VN[0], 'videos', len(groups), 'caption groups')
