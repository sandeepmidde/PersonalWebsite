"""Give the chalkboard diagrams handwritten chalk lettering: Papernotes Bold for titles, Simple Handmade for the rest,
each subset to the characters the diagram uses and embedded (so the SVG works as an <img>).
Usage: python scripts/chalk-fonts.py   (needs: pip install fonttools; fonts installed in the user's Windows fonts folder)"""
import re, glob, os, io, base64, html, colorsys
from fontTools.ttLib import TTFont
from fontTools import subset
D = os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\Fonts')
TITLE, BODY = os.path.join(D, 'Papernotes Bold.otf'), os.path.join(D, 'SimpleHandmade.otf')
SCALE = 1.12   # handwriting runs a little small; nudge sizes up

def embed(path, chars):
    opt = subset.Options(); opt.flavor = 'woff'; opt.layout_features = ['kern']; opt.notdef_outline = True
    f = TTFont(path); s = subset.Subsetter(opt); s.populate(text=chars); s.subset(f)
    b = io.BytesIO(); f.flavor = 'woff'; f.save(b); return base64.b64encode(b.getvalue()).decode()

for slug in ['autopilot', 'krishna-uvaca', 'observer-prime', 'project-elara']:
    for f in glob.glob(f'blog/{slug}/*.svg'):
        t = open(f, encoding='utf-8').read()
        if 'CBHand' in t: continue
        chars = ''.join(sorted(set(html.unescape(''.join(re.findall(r'>([^<>]+)<', t))) + ' 0123456789')))
        css = ('<style>@font-face{font-family:"CBTitle";src:url(data:font/woff;base64,' + embed(TITLE, chars) + ')}'
               '@font-face{font-family:"CBHand";src:url(data:font/woff;base64,' + embed(BODY, chars) + ')}'
               '[font-weight="600"],[font-weight="700"],[font-weight="800"]{font-family:"CBTitle",sans-serif;font-weight:400}text{fill:#F4F2E9}text.dk{fill:#1F4535}</style>')
        # all lettering white chalk; text that sits on a light shape keeps dark green ink
        def dark(m):
            h = m.group(1); r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
            return m.group(0).replace('<text', '<text class="dk"', 1) if colorsys.rgb_to_hls(r, g, b)[1] < 0.5 else m.group(0)
        t = re.sub(r'<text\b[^>]*?\bfill="(#[0-9A-Fa-f]{6})"[^>]*>', dark, t)
        if f.endswith('funnel.svg'):   # light bands: every label inside them is dark ink
            t = re.sub(r'<text\b(?![^>]*class="dk")([^>]*)>(?!FROM THOUSANDS|The AI only)([^<]*)<', r'<text class="dk"\1>\2<', t)
        t = re.sub(r'font-family="[^"]*"', 'font-family="CBHand, Segoe UI, Helvetica, Arial, sans-serif"', t, count=1)
        t = t.replace('<defs>', '<defs>' + css, 1)
        t = re.sub(r'font-size="([\d.]+)"', lambda m: 'font-size="%g"' % round(float(m.group(1)) * SCALE, 1), t)
        open(f, 'w', encoding='utf-8').write(t); print(f, len(t) // 1024, 'KB')
