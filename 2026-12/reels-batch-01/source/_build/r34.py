from lib import *
R = 'r34'
DUR = 33.4
L = lambda i: lt(R, i)

css = """
body{background:#FAFAF8}
#bg{position:absolute;inset:0;background:#FAFAF8}
#grid{position:absolute;inset:0;background-image:linear-gradient(rgba(41,41,41,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(41,41,41,.06) 1px,transparent 1px);background-size:60px 60px}
.h{position:absolute;color:#111}
.mute{color:#62666D}
.blue{color:#3867FF}
.ln{fill:none;stroke:#292929;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.lnb{fill:none;stroke:#3867FF;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.tag{position:absolute;padding:12px 20px;border:2px dashed #292929;border-radius:14px;background:#FAFAF8;font:700 28px Inter;color:#292929}
.row{position:absolute;left:110px;width:860px;height:118px;display:flex;align-items:center;gap:34px}
.ibox{width:118px;height:118px;border-radius:28px;background:#fff;border:2px solid #E3E5E9;display:flex;align-items:center;justify-content:center;flex:none;position:relative;overflow:hidden}
.rlab{font-family:'Space Grotesk';font-weight:600;font-size:58px;letter-spacing:-.02em;color:#111}
.chip{position:absolute;display:flex;align-items:center;gap:14px;padding:16px 22px;border-radius:18px;background:#fff;border:2px solid #E3E5E9;box-shadow:0 10px 24px rgba(17,17,17,.08);font:600 30px Inter;color:#292929}
#lap{position:absolute;left:110px;top:340px;width:860px;height:560px}
.lscr{position:absolute;left:40px;top:0;width:780px;height:500px;border-radius:24px 24px 0 0;background:#111;padding:16px}
.page{position:relative;width:748px;height:468px;border-radius:12px;background:#fff;overflow:hidden}
.sec{position:absolute;border-radius:12px;background:#F3F4F6;display:flex;align-items:center;justify-content:center;gap:10px;font:700 28px Inter;color:#292929}
.cal{position:absolute;left:190px;top:350px;width:700px;height:640px;border-radius:36px;background:#fff;border:2px solid #E3E5E9;box-shadow:0 30px 60px rgba(17,17,17,.1);padding:40px}
.dcell{width:78px;height:70px;border-radius:14px;display:flex;align-items:center;justify-content:center;font:600 30px Inter;color:#292929}
"""

body = ['<div id="bg"></div><div id="grid"></div>']
js = []
S = lambda *a, **k: body.append(scene(*a, **k))
def draw(sel, t, d=0.8, stag=0.04, ease="power2.inOut"):
    return f'tl.fromTo("{sel}",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},stagger:{stag},ease:"{ease}"}},{t});'

# ---------- A: hook building
aE = 5.55
win = ''.join(f'<rect class="ln bw" pathLength="1" stroke-dasharray="1" x="{x}" y="{y}" width="38" height="46" rx="3"/>' for y in range(230, 560, 80) for x in (232, 300, 368))
S('sa', 0, aE, f"""
<div class="h disp" id="a1" style="left:0;width:1080px;text-align:center;top:300px;font-size:86px;line-height:1.02">Real estate website<br><span class="blue">lo em undali?</span></div>
<svg id="bld" class="abs" style="left:240px;top:500px" width="600" height="560" viewBox="0 0 600 640">
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M20 620H580"/>
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M200 620V170L310 120L430 170V620"/>
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M430 620V330H540V620"/>
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M60 620V400H200"/>
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M290 620V560H350V620"/>
  {win}
  <path class="ln bl" pathLength="1" stroke-dasharray="1" d="M460 370h50M460 430h50M460 490h50M460 550h50M90 450h80M90 510h80M90 570h80"/>
</svg>
<div class="tag" id="tg1" style="left:96px;top:600px;opacity:0">3 BHK</div>
<div class="tag" id="tg2" style="left:780px;top:640px;opacity:0">1450 sq.ft</div>
<div class="tag" id="tg3" style="left:110px;top:820px;opacity:0">Price?</div>
<div class="tag" id="tg4" style="left:800px;top:860px;opacity:0">Facing?</div>
<div class="tag" id="tg5" style="left:430px;top:1000px;opacity:0;display:none">Approvals?</div>
""")
js += [
 'tl.fromTo("#bld .bl",{strokeDashoffset:.45},{strokeDashoffset:0,duration:1.1,stagger:.06,ease:"power2.out"},0);',
 'tl.fromTo("#bld .bw",{strokeDashoffset:.6},{strokeDashoffset:0,duration:.35,stagger:.03,ease:"power2.out"},0.1);',
 'tl.fromTo("#a1",{scale:1.04},{scale:1,duration:.6,ease:"expo.out"},0);',
]
tinfo = wt(R, 'information')
for i in range(4):
    js.append(f'tl.fromTo("#tg{i+1}",{{opacity:0,scale:.5,y:20}},{{opacity:1,scale:1,y:0,duration:.35,ease:"back.out(2)"}},{wt(R,"explain")+i*0.25});')
js += [
 f'tl.to("#bld",{{scale:.3,x:-330,y:-240,opacity:0,duration:.45,ease:"power3.in"}},{aE-0.45});',
 f'tl.to("#a1,#sa .tag",{{opacity:0,filter:"blur(8px)",duration:.25,stagger:.02}},{aE-0.35});',
]

# ---------- B: five things
bS, bE = aE, 11.15
items = [('pin', 'Location', 'location'), ('plan', 'Floor plans', 'floor'), ('pool', 'Amenities', 'amenities'),
         ('school', 'Nearby facilities', 'nearby'), ('calendar', 'Site visit details', 'site')]
rows = ''
for i, (ic, lab, k) in enumerate(items):
    rows += f'<div class="row" id="rw{i}" style="top:{330+i*140}px"><div class="ibox" id="ib{i}">{icon(ic,64,"#292929",1.8)}</div><div class="rlab">{lab}</div><svg class="abs" style="right:0;top:34px" width="50" height="50" viewBox="0 0 24 24"><path class="lnb ck" pathLength="1" stroke-dasharray="1" d="M20 6 9 17l-5-5"/></svg></div>'
S('sb', bS, bE, rows)
for i, (_, _, k) in enumerate(items):
    t = wt(R, k)
    js.append(f'tl.fromTo("#rw{i}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{t-0.12});')
    js.append(f'tl.fromTo("#ib{i}",{{borderColor:"#3867FF",scale:1.12}},{{borderColor:"#E3E5E9",scale:1,duration:.5,ease:"expo.out"}},{t});')
    js.append(f'tl.fromTo("#rw{i} .ck",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.3}},{t+0.3});')
js.append('tl.fromTo("#ib0 svg",{y:-60},{y:0,duration:.45,ease:"bounce.out"},%s);' % wt(R, 'location'))
js.append(f'tl.to("#sb .row",{{opacity:0,x:80,duration:.25,stagger:.03,ease:"power3.in"}},{bE-0.35});')

# ---------- C: chaos of files
cS, cE = bE, 14.75
files = [('image', 'IMG_2041.jpg'), ('file', 'Brochure.pdf'), ('file', 'FloorPlan_v3.pdf'), ('image', 'IMG_2042.jpg'),
         ('file', 'Price_list.pdf'), ('image', 'IMG_2047.jpg'), ('file', 'Location.pdf'), ('image', 'IMG_2050.jpg')]
pos = [(120, 340, -5), (520, 380, 4), (180, 500, 3), (560, 560, -6), (110, 680, -3), (540, 730, 5), (210, 860, 4), (580, 900, -4)]
chips = ''.join(f'<div class="chip" id="fc{i}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{icon(ic,34,"#292929",2)}{n}</div>' for i, ((ic, n), (x, y, r)) in enumerate(zip(files, pos)))
S('sc', cS, cE, chips + """
<div class="h disp" id="cnt" style="left:0;width:1080px;text-align:center;top:1000px;font-size:54px;opacity:0">Prathi enquiry ki <span class="blue">8 files</span></div>
""")
for i in range(len(files)):
    js.append(f'tl.fromTo("#fc{i}",{{opacity:0,scale:.4,x:{(-1)**i*200}}},{{opacity:1,scale:1,x:0,duration:.35,ease:"back.out(1.8)"}},{cS+0.05+i*0.2});')
js += [
 f'tl.fromTo("#cnt",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{wt(R,"pdfs")});',
 f'tl.to("#sc .chip",{{rotation:"+=4",duration:.12,yoyo:true,repeat:5,stagger:.02}},{wt(R,"separate")});',
]
# files converge toward the page
for i in range(len(files)):
    x, y, _ = pos[i]
    js.append(f'tl.to("#fc{i}",{{x:{540-x-150},y:{600-y},scale:.3,opacity:0,duration:.4,ease:"power3.in"}},{cE-0.42+i*0.02});')
js.append(f'tl.to("#cnt",{{opacity:0,duration:.15}},{cE-0.4});')

# ---------- D: one organised page on a laptop
dS, dE = cE, 18.75
S('sd', dS, dE, f"""
<div id="lap"><div class="lscr"><div class="page">
  <div class="abs" style="left:0;top:0;width:748px;height:56px;background:#111;display:flex;align-items:center;padding:0 22px;gap:14px"><span style="width:14px;height:14px;border-radius:50%;background:#62666D"></span><span style="width:14px;height:14px;border-radius:50%;background:#62666D"></span><span style="font:600 24px Inter;color:#A3A8B0;margin-left:16px" data-layout-ignore>yourproject.com</span></div>
  <div class="sec ps" id="p1" style="left:16px;top:72px;width:440px;height:240px;background:#E3E5E9">{icon('image',60,'#62666D',1.6)}</div>
  <div class="sec ps" id="p2" style="left:472px;top:72px;width:260px;height:112px">{icon('plan',36,'#292929',2)}Floor plan</div>
  <div class="sec ps" id="p3" style="left:472px;top:200px;width:260px;height:112px">{icon('pool',36,'#292929',2)}Amenities</div>
  <div class="sec ps" id="p4" style="left:16px;top:328px;width:300px;height:124px">{icon('pin',36,'#292929',2)}Map</div>
  <div class="sec ps" id="p5" style="left:332px;top:328px;width:180px;height:124px">{icon('school',36,'#292929',2)}Nearby</div>
  <div class="sec ps" id="p6" style="left:528px;top:328px;width:204px;height:124px;background:#3867FF;color:#fff">Enquire</div>
</div></div>
<div class="abs" style="left:0;top:500px;width:860px;height:30px;border-radius:0 0 26px 26px;background:#292929"></div></div>
<div class="h" id="d1" style="left:0;width:1080px;text-align:center;top:920px;font:700 30px Inter;color:#62666D;letter-spacing:.12em">ONE PAGE · SAMPLE LAYOUT</div>
""")
js += [
 f'tl.fromTo("#lap",{{opacity:0,scale:.85,y:40}},{{opacity:1,scale:1,y:0,duration:.5,ease:"expo.out"}},{dS});',
 f'tl.fromTo("#sd .ps",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,stagger:.12,ease:"back.out(1.8)"}},{dS+0.25});',
 f'tl.fromTo("#d1",{{opacity:0}},{{opacity:1,duration:.3}},{wt(R,"page")});',
 f'tl.to("#lap",{{scale:.6,y:120,duration:.45,ease:"power3.inOut"}},{dE-0.45});',
 f'tl.to("#d1",{{opacity:0,duration:.2}},{dE-0.45});',
]

# ---------- E: family on sofa
eS, eE = dE, 21.5
S('se', eS, eE, f"""
<svg id="fam" class="abs" style="left:90px;top:330px" width="900" height="700" viewBox="0 0 900 700">
  <rect class="ln fm" pathLength="1" stroke-dasharray="1" x="300" y="40" width="300" height="190" rx="14"/>
  <path class="ln fm" pathLength="1" stroke-dasharray="1" d="M450 230v40M400 270h100"/>
  <rect id="tvfill" x="312" y="52" width="276" height="166" rx="8" fill="#3867FF" opacity="0"/>
  <path class="ln fm" pathLength="1" stroke-dasharray="1" d="M120 520V430a40 40 0 0 1 40-40h580a40 40 0 0 1 40 40v90"/>
  <path class="ln fm" pathLength="1" stroke-dasharray="1" d="M90 520h720v80H90zM130 600v40M770 600v40"/>
  <circle class="ln fm" pathLength="1" stroke-dasharray="1" cx="280" cy="330" r="42"/><path class="ln fm" pathLength="1" stroke-dasharray="1" d="M210 470c0-55 30-85 70-85s70 30 70 85"/>
  <circle class="ln fm" pathLength="1" stroke-dasharray="1" cx="450" cy="320" r="46"/><path class="ln fm" pathLength="1" stroke-dasharray="1" d="M372 470c0-60 34-92 78-92s78 32 78 92"/>
  <circle class="ln fm" pathLength="1" stroke-dasharray="1" cx="610" cy="360" r="32"/><path class="ln fm" pathLength="1" stroke-dasharray="1" d="M560 470c0-42 22-66 50-66s50 24 50 66"/>
</svg>
<div class="h disp" id="e1" style="left:0;width:1080px;text-align:center;top:300px;font-size:0px"></div>
""")
js += [
 draw('#fam .fm', eS, 0.9, 0.05),
 f'tl.fromTo("#tvfill",{{opacity:0}},{{opacity:.9,duration:.4}},{eS+0.5});',
 f'tl.to("#fam",{{opacity:0,y:-40,duration:.3,ease:"power3.in"}},{eE-0.32});',
]

# ---------- F: site visit booking
fS, fE = eE, 23.95
cells = ''
for d in range(1, 22):
    cells += f'<div class="dcell" id="dc{d}">{d}</div>'
S('sf', fS, fE, f"""
<div class="cal" id="cal">
  <div style="display:flex;justify-content:space-between;align-items:center"><div class="disp" style="font-size:48px">Book a site visit</div>{icon('calendar',48,'#292929',2)}</div>
  <div style="display:grid;grid-template-columns:repeat(7,78px);gap:10px;margin-top:34px">{cells}</div>
  <div id="bk" style="margin-top:34px;height:96px;border-radius:20px;background:#111;color:#fff;font:700 34px Inter;display:flex;align-items:center;justify-content:center">Book visit</div>
  <div id="bk2" class="abs" style="left:40px;bottom:40px;width:620px;height:96px;border-radius:20px;background:#3867FF;color:#fff;font:700 34px Inter;display:flex;align-items:center;justify-content:center;gap:14px;opacity:0">{icon('check',36,'#fff',3)}Visit booked</div>
</div>
""")
tsv = wt(R, 'site', 1); tct = wt(R, 'contact')
js += [
 f'tl.fromTo("#cal",{{opacity:0,y:80,rotation:-2}},{{opacity:1,y:0,rotation:0,duration:.5,ease:"expo.out"}},{fS});',
 f'tl.fromTo("#dc14",{{backgroundColor:"rgba(56,103,255,0)",color:"#292929"}},{{backgroundColor:"rgba(56,103,255,1)",color:"#ffffff",duration:.2}},{tsv});',
 f'tl.fromTo("#dc14",{{scale:1}},{{scale:1.2,duration:.12,yoyo:true,repeat:1}},{tsv});',
 f'tl.fromTo("#bk",{{scale:1}},{{scale:.95,duration:.1,yoyo:true,repeat:1}},{tct});',
 f'tl.fromTo("#bk2",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{tct+0.2});',
 f'tl.to("#cal",{{opacity:0,x:-200,duration:.3,ease:"power3.in"}},{fE-0.32});',
]

# ---------- G: sales team, V presents
gS, gE = fE, 26.35
S('sg', gS, gE, f"""
<img id="gv" class="v" src="assets/v-pose-presenting.png" style="left:-30px;top:330px;height:740px;opacity:0" alt="V">
<div class="abs" id="gl" style="left:470px;top:470px;width:520px;height:340px;border-radius:22px;background:#111;padding:12px;opacity:0">
  <div style="position:relative;width:496px;height:316px;border-radius:12px;background:#fff;overflow:hidden">
    <div class="abs" style="left:10px;top:10px;width:290px;height:170px;border-radius:10px;background:#E3E5E9"></div>
    <div class="abs" style="left:310px;top:10px;width:176px;height:80px;border-radius:10px;background:#F3F4F6"></div>
    <div class="abs" style="left:310px;top:100px;width:176px;height:80px;border-radius:10px;background:#F3F4F6"></div>
    <div class="abs" style="left:10px;top:190px;width:300px;height:116px;border-radius:10px;background:#F3F4F6"></div>
    <div class="abs" style="left:320px;top:190px;width:166px;height:116px;border-radius:10px;background:#3867FF"></div>
  </div>
</div>
<div class="abs" id="gt" style="left:510px;top:850px;display:flex;align-items:center;gap:14px;font:700 34px Inter;color:#111;opacity:0">{icon('users',44,'#111',2)}Sales team ready</div>
""")
js += [
 f'tl.fromTo("#gv",{{opacity:0,x:-160}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{gS});',
 f'tl.fromTo("#gl",{{opacity:0,scale:.8,x:60}},{{opacity:1,scale:1,x:0,duration:.5,ease:"expo.out"}},{gS+0.15});',
 f'tl.fromTo("#gt",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{wt(R,"easy")-0.2});',
 f'tl.to("#gl,#gt",{{opacity:0,x:200,duration:.3,ease:"power3.in"}},{gE-0.32});',
 f'tl.to("#gv",{{opacity:0,duration:.2}},{gE-0.22});',
]

# ---------- H: CTA
hS = gE
S('sh', hS, DUR, f"""
<img id="hv" class="v" src="assets/v-pose-pointing.png" style="left:-20px;top:330px;height:740px;opacity:0" alt="V">
<div class="abs" id="hc" style="left:500px;top:470px;width:500px;height:260px;border-radius:32px;background:#111;color:#fff;padding:38px 36px;opacity:0">
  <div style="font:700 28px Inter;letter-spacing:.12em;color:#A3A8B0">CALL / WHATSAPP</div>
  <div class="disp" style="font-size:52px;margin-top:22px;white-space:nowrap">{PHONE}</div>
  <div style="margin-top:22px;height:8px;width:120px;border-radius:4px;background:#3867FF"></div>
</div>
<img id="hl" src="assets/logo-black.png" class="abs" style="left:560px;top:790px;width:300px;opacity:0" alt="vcreate">
<div class="h disp mute" id="ht" style="left:540px;top:870px;width:340px;text-align:center;font-size:34px;opacity:0">We Build. You Grow.</div>
""")
js += [
 f'tl.fromTo("#hv",{{opacity:0,x:-160}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{hS});',
 f'tl.fromTo("#hc",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{wt(R,"screen")-0.3});',
 f'tl.fromTo("#hl,#ht",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,stagger:.12,ease:"expo.out"}},{L(7)[1]+0.2});',
]

cap_h, cap_j = captions(R, 'underline', keywords=(), top=1085, height=150, fs=50, maxw=4, maxc=28)
body.append(cap_h); js.append(cap_j)

sfx = [('pop', wt(R, 'explain'), 0.25), ('whoosh-short', aE - 0.45, 0.3)]
sfx += [('click-soft', wt(R, k), 0.5) for _, _, k in items]
sfx += [('pop', cS + 0.05 + i * 0.4, 0.2) for i in range(4)]
sfx += [('whoosh', cE - 0.42, 0.35), ('sparkle', dS + 0.3, 0.25), ('whoosh-short', eS, 0.2), ('click', tsv, 0.45),
        ('chime', tct + 0.2, 0.3), ('whoosh-short', gS, 0.3), ('whoosh-short', hS, 0.3), ('ping', wt(R, 'screen') - 0.3, 0.3)]
DARK_CSS = '''
.lscr{background:#292929 !important}
#gl{background:#292929 !important}
.page>div:first-child{background:#292929 !important}
.blue{color:#8EA6FF}
#lap>div:last-child{background:#333333 !important}
#hc{background:#1A1A1A !important;color:#FFFFFF !important;border:2px solid #292929}
#bk{background:#292929 !important;color:#FFFFFF !important}
.ibox,.chip,.cal{border-color:#292929}
'''
build(R, 'VCreate · Real estate website', '#FAFAF8', css, '\n'.join(body), '\n'.join(js), DUR, sfx=sfx, music_vol=0.12, dark_css=DARK_CSS)
