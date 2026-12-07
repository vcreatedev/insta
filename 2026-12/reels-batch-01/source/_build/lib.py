import json, os, re, shutil, html
WORK = os.path.dirname(os.path.abspath(__file__))
SH = os.path.join(WORK, 'shared')
T = json.load(open(os.path.join(WORK, 'timing.json')))
SFXD = {'chime':2.544000,'click-soft':0.365688,'click':0.365688,'error':1.619594,'glitch-1':2.638344,'glitch-2':3.504000,'glitch-3':3.096000,'impact-bass-1':2.115906,'impact-bass-2':2.592000,'key-press':0.432000,'notification':2.455500,'ping':1.320000,'pop':0.720000,'riser':10.032000,'sparkle':1.802438,'typing':1.541224,'whoosh-cinematic':5.544000,'whoosh-short':0.574688,'whoosh':0.574688}
PHONE = "+91 63636 04062"

ICONS = {  # lucide-style 24x24 stroke paths
 'cart': '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
 'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
 'phone': '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
 'rocket': '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
 'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'phonecall': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'plan': '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 12h7M10 3v13M14 12h7M14 12v9"/>',
 'pool': '<path d="M2 12c2 0 2 1.5 4 1.5S8 12 10 12s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5"/><path d="M2 18c2 0 2 1.5 4 1.5S8 18 10 18s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5"/><path d="M8 12V5a2 2 0 0 1 4 0M16 12V5a2 2 0 0 0-4 0"/>',
 'school': '<path d="m4 6 8-4 8 4"/><path d="M18 10v12H6V10"/><path d="M14 22v-4a2 2 0 0 0-4 0v4"/><path d="M2 10h20"/>',
 'calendar': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 'file': '<path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><path d="M14 2v6h6"/>',
 'image': '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.09-3.09a2 2 0 0 0-2.82 0L6 21"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 'star': '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>',
 'heart': '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
 'send': '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'truck': '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.62l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
 'box': '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
 'megaphone': '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
 'bag': '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>',
 'eye': '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
 'grid': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/>',
 'chart': '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 'layout': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
 'edit': '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
 'home': '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 'hospital': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 8v8M8 12h8"/>',
 'tree': '<path d="M12 22v-7"/><path d="M17 8a5 5 0 1 0-10 0c-2 1-3 3-2 5s3 2 4 2h6c1 0 3 0 4-2s0-4-2-5Z"/>',
 'dumbbell': '<path d="M6.5 6.5 17.5 17.5M21 21l-1-1M3 3l1 1M18 22l4-4M2 6l4-4M3 10l7-7M14 21l7-7"/>',
 'zap': '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 'refresh': '<path d="M21 12a9 9 0 0 1-15 6.7L3 16M3 12a9 9 0 0 1 15-6.7L21 8"/><path d="M21 3v5h-5M3 21v-5h5"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3M12 17h.01"/>',
 'alert': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4M12 17h.01"/>',
}

def icon(name, size=48, color='currentColor', sw=2, cls='', idattr=''):
    i = f' id="{idattr}"' if idattr else ''
    return (f'<svg{i} class="ic {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

def esc(s): return html.escape(s, quote=True)

def groups(rid, maxw=4, maxc=26):
    W = T[rid]['words']; G = []; cur = []
    for i, w in enumerate(W):
        cur.append(w)
        nxt = W[i + 1] if i + 1 < len(W) else None
        endp = bool(re.search(r'[.,?!]$', w['w']))
        chars = sum(len(x['w']) + 1 for x in cur)
        brk = (nxt is None or endp or len(cur) >= maxw or nxt['line'] != w['line'] or
               (nxt['s'] - w['e'] >= 0.15) or chars + len(nxt['w']) > maxc)
        if brk: G.append(cur); cur = []
    out = []
    for gi, g in enumerate(G):
        s = max(0.1, g[0]['s'] - 0.08)
        nx = G[gi + 1][0]['s'] - 0.08 if gi + 1 < len(G) else g[-1]['e'] + 0.6
        e = min(nx, g[-1]['e'] + 0.7)
        out.append({'s': round(s, 2), 'e': round(e, 2), 'words': g})
    return out

def captions(rid, style, keywords=(), top=1080, height=170, fs=62, maxw=4, maxc=24, skip=()):
    """returns (html, js). style in pop|pill|underline|marker|type. skip: list of (s,e) windows w/o captions"""
    H = []; J = []
    kw = set(k.lower() for k in keywords)
    for gi, g in enumerate(groups(rid, maxw, maxc)):
        if any(a <= g['s'] < b for a, b in skip): continue
        gid = f'cg{gi}'
        spans = []
        for wi, w in enumerate(g['words']):
            k = re.sub(r'[^a-z0-9₹]', '', w['w'].lower())
            spans.append(f'<span class="cw{" kw" if k in kw else ""}" id="{gid}w{wi}">{esc(w["w"])}</span>')
        H.append(f'<div id="{gid}" class="clip capg cap-{style}" data-start="{g["s"]}" data-duration="{round(g["e"]-g["s"],2)}" data-track-index="9" '
                 f'style="top:{top}px;height:{height}px;font-size:{fs}px"><div class="capin">{" ".join(spans)}</div></div>')
        for wi, w in enumerate(g['words']):
            sel = f'#{gid}w{wi}'; t = w['s']
            if style == 'pop':
                J.append(f'tl.fromTo("{sel}",{{opacity:0,y:26,scale:.7}},{{opacity:1,y:0,scale:1,duration:.22,ease:"back.out(2.2)"}},{t});')
                J.append(f'tl.fromTo("{sel}",{{backgroundColor:"rgba(56,103,255,0)"}},{{backgroundColor:"rgba(56,103,255,1)",duration:.08}},{t});')
                J.append(f'tl.to("{sel}",{{backgroundColor:"rgba(56,103,255,0)",duration:.12}},{w["e"]+0.02});')
            elif style == 'pill':
                J.append(f'tl.fromTo("{sel}",{{opacity:.28}},{{opacity:1,duration:.12}},{t});')
            elif style == 'underline':
                J.append(f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(6px)"}},{{opacity:1,filter:"blur(0px)",duration:.16}},{t-0.05});')
                J.append(f'tl.fromTo("{sel}",{{"--u":0}},{{"--u":1,duration:.25,ease:"power2.out"}},{t});')
                J.append(f'tl.to("{sel}",{{"--u":0,duration:.15}},{w["e"]+0.05});')
            elif style == 'marker':
                J.append(f'tl.fromTo("{sel}",{{color:"#7C828A"}},{{color:"#111111",duration:.1}},{t});')
                J.append(f'tl.fromTo("{sel}",{{"--m":0}},{{"--m":1,duration:.2,ease:"power2.out"}},{t});')
                J.append(f'tl.to("{sel}",{{"--m":0,duration:.15}},{w["e"]+0.03});')
            elif style == 'type':
                tt = g['s'] if wi == 0 else t
                J.append(f'tl.fromTo("{sel}",{{opacity:0,x:-8}},{{opacity:1,x:0,duration:.1,ease:"power2.out"}},{tt});')
        J.append(f'tl.fromTo("#{gid} .capin",{{opacity:1}},{{opacity:0,duration:.1}},{round(g["e"]-0.1,2)});')
    return '\n'.join(H), '\n'.join(J)

CAPCSS = """
.capg{position:absolute;left:0;width:1080px;display:flex;align-items:center;justify-content:center;z-index:50;overflow:visible}
.capin{max-width:860px;text-align:center;line-height:1.18;font-weight:700;letter-spacing:-.01em}
.cw{display:inline-block;padding:0 .08em;border-radius:.14em}
.cap-pop .capin{font-family:'Space Grotesk',Inter,sans-serif;font-weight:600;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.55)}
.cap-pill .capin{font-family:Inter;color:#111;background:#fff;padding:18px 34px;border-radius:40px;box-shadow:0 10px 30px rgba(17,17,17,.14)}
.cap-underline .capin{font-family:Inter;color:#292929}
.cap-underline .cw{--u:0;background:linear-gradient(#3867FF,#3867FF) no-repeat 0 92%/calc(var(--u)*100%) 6px}
.cap-marker .capin{font-family:Inter;color:#111}
.cap-marker .cw{--m:0;background:linear-gradient(#DCE4FF,#DCE4FF) no-repeat 0 60%/calc(var(--m)*100%) 70%}
.cap-type .capin{font-family:'JetBrains Mono',monospace;font-weight:700;color:#EDEEF0;background:rgba(17,17,17,.82);border:1px solid #2c2f36;padding:18px 30px;border-radius:14px}
.cw.kw{color:#3867FF}
.cap-pop .cw.kw{color:#fff}
"""

def head(title, bg, extra_css, w=1080, h=1920):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={w}, height={h}" />
<title>{esc(title)}</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family: 'Space Grotesk'; font-weight: 600; src: url('assets/fonts/SpaceGrotesk-600.woff2') format('woff2'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ margin:0; width:{w}px; height:{h}px; overflow:hidden; background:{bg}; }}
#root {{ position:relative; width:100%; height:100%; font-family:Inter, sans-serif; overflow:hidden; }}
.abs {{ position:absolute; }}
.scene {{ position:absolute; inset:0; overflow:hidden; }}
.disp {{ font-family:'Space Grotesk', Inter, sans-serif; font-weight:600; letter-spacing:-.03em; }}
.v {{ position:absolute; }}
.ic {{ display:block; }}
{CAPCSS}
{extra_css}
</style>
</head>
"""

def audio(rid, music_vol=0.13, sfx=()):
    a = T[rid]['audio']
    out = [f'<audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="20" data-volume="1"></audio>',
           f'<audio id="bgm" class="clip" src="assets/music.mp3" data-start="0" data-track-index="21" data-volume="{music_vol}" data-fade-out="1.2"></audio>']
    ends = []
    for i, (name, t, vol) in enumerate(sorted(sfx, key=lambda x: x[1])):
        d = min(SFXD[name], 2.2)
        lane = next((k for k, e in enumerate(ends) if e <= t), None)
        if lane is None: ends.append(0); lane = len(ends) - 1
        ends[lane] = t + d
        out.append(f'<audio id="sfx{i}" class="clip" src="assets/sfx/{name}.mp3" data-start="{round(t,2)}" data-duration="{round(d,2)}" data-track-index="{22+lane}" data-volume="{vol}" data-fade-out="0.15"></audio>')
    return '\n'.join(out)

SPEED = float(os.environ.get('REEL_SPEED', '1'))

DARKMAP = {'#fafaf8':'#111111','#f3f4f6':'#1F1F1F','#ffffff':'#1A1A1A','#fff':'#1A1A1A','#111':'#FFFFFF','#111111':'#FFFFFF',
 '#292929':'#E3E5E9','#62666d':'#A3A8B0','#e3e5e9':'#292929','#eef0f3':'#1F1F1F','#a3a8b0':'#A3A8B0','#7c828a':'#62666D',
 '#dce4ff':'#1E2A5A','#c9d3f5':'#1B2550','#e8f0ff':'#1B2550'}
def darkify(doc):
    doc = doc.replace('background:#3867FF;color:#fff', 'background:#3867FF;color:#FFFFFE').replace('color:"#ffffff"', 'color:"#FFFFFE"')
    doc = re.sub(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', lambda m: DARKMAP.get(m.group(0).lower(), m.group(0)), doc)
    doc = re.sub(r'rgba\(17,17,17,([.\d]+)\)', lambda m: f'rgba(0,0,0,{min(1,float(m.group(1))*3.5):.2f})', doc)
    doc = re.sub(r'rgba\(41,41,41,([.\d]+)\)', r'rgba(255,255,255,\1)', doc)
    return doc.replace('logo-black.png', 'logo-white.png')

def speedify(doc, f):
    sc = lambda m: f'{m.group(1)}="{round(float(m.group(2))/f, 3)}"'
    doc = re.sub(r'(data-start|data-duration)="([\d.]+)"', sc, doc)
    doc = doc.replace('const tl = gsap.timeline({ paused: true });', 'const tl = gsap.timeline();')
    doc = doc.replace('window.__timelines["main"] = tl;', f'tl.timeScale({f}); const master = gsap.timeline({{ paused: true }}); master.add(tl, 0); window.__timelines["main"] = master;')
    return doc

def build(rid, title, bg, css, body, js, duration, sfx=(), music_vol=0.13, vfiles=(), dark_css=None):
    d = os.path.join(WORK, 'proj', rid)
    os.makedirs(os.path.join(d, 'assets', 'fonts'), exist_ok=True)
    os.makedirs(os.path.join(d, 'assets', 'sfx'), exist_ok=True)
    shutil.copy(os.path.join(SH, 'gsap.min.js'), os.path.join(d, 'assets'))
    shutil.copy(os.path.join(SH, 'SpaceGrotesk-600.woff2'), os.path.join(d, 'assets', 'fonts'))
    for f in ('logo-white.png', 'logo-black.png', 'monogram-v.png'): shutil.copy(os.path.join(SH, f), os.path.join(d, 'assets'))
    for f in set(re.findall(r'assets/(v-[a-z-]+\.png)', body)): shutil.copy(os.path.join(SH, f), os.path.join(d, 'assets', f))
    for n, _, _ in sfx: shutil.copy(os.path.join(SH, n + '.mp3'), os.path.join(d, 'assets', 'sfx'))
    shutil.copy(os.path.join(WORK, '..', 'tr', T[rid]['audio']), os.path.join(d, 'assets', 'vo.mp3'))
    shutil.copy(os.path.join(WORK, 'music', rid + '.mp3'), os.path.join(d, 'assets', 'music.mp3'))
    doc = head(title, bg, css) + f"""<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-width="1080" data-height="1920">
{body}
{audio(rid, music_vol, sfx)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    if dark_css is not None:
        doc = darkify(doc).replace('</style>', dark_css + '\n</style>', 1)
    if SPEED != 1:
        doc = speedify(doc, SPEED)
        import subprocess
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(WORK,'..','tr',T[rid]['audio']),'-filter:a',f'atempo={SPEED}','-b:a','192k',os.path.join(d,'assets','vo.mp3')],check=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    if not os.path.exists(os.path.join(d, 'package.json')):
        shutil.copy(os.path.join(WORK, 'probe', 'hyperframes.json'), d)
    print('built', d)
    return d

def scene(sid, s, e, inner, style='', track=1):
    return f'<div id="{sid}" class="clip scene" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="{track}" style="{style}">\n{inner}\n</div>'

def lt(rid, i):  # line start/end
    return T[rid]['lineT'][i]

def wt(rid, word, n=0):
    """start time of the n-th occurrence of a word (case-insensitive, prefix match)"""
    c = 0
    for w in T[rid]['words']:
        if re.sub(r'[^a-z0-9]', '', w['w'].lower()).startswith(word.lower()):
            if c == n: return w['s']
            c += 1
    raise KeyError(word)
