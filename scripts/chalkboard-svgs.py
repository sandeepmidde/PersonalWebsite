"""Recolour the dark AI Lab diagrams as a green chalkboard with white chalk. No image generation.
Usage: python scripts/chalkboard-svgs.py   (rewrites blog/{autopilot,krishna-uvaca,observer-prime,project-elara}/*.svg in place; originals stay in git)"""
import re, glob, colorsys

def chalk(h):
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
    hh, l, s = colorsys.rgb_to_hls(r, g, b); hd = hh * 360
    if l > 0.80 and s < 0.35: return '#F4F2E9'                       # text and bright strokes: white chalk
    if l < 0.30:                                                      # dark fills: board greens, keep their order
        rr, gg, bb = colorsys.hls_to_rgb(152/360, 0.22 + l * 0.6, 0.30)
        return '#%02X%02X%02X' % (round(rr*255), round(gg*255), round(bb*255))
    if s < 0.30: return '#D3DDD0' if l > 0.55 else '#7FA38F'          # muted greys: dim chalk
    if 25 <= hd < 70: return '#F2D675'                                # amber, gold: yellow chalk
    if hd >= 335 or hd < 25: return '#F4A9A3'                         # red, pink: pink chalk
    if 70 <= hd < 170: return '#B9E6B0'                               # green: light green chalk
    if 170 <= hd < 200: return '#A8E3DC'                              # teal
    if 200 <= hd < 255: return '#A9D2F0'                              # blue
    return '#C9B8F0'                                                  # purple

FILTER = ('<filter id="chalk" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" result="n"/>'
          '<feDisplacementMap in="SourceGraphic" in2="n" scale="2.2" xChannelSelector="R" yChannelSelector="G"/></filter>')
for slug in ['autopilot', 'krishna-uvaca', 'observer-prime', 'project-elara']:
    for f in glob.glob(f'blog/{slug}/*.svg'):
        t = open(f, encoding='utf-8').read()
        if 'id="chalk"' in t: continue
        t = re.sub(r'#[0-9A-Fa-f]{6}\b', lambda m: chalk(m.group(0)), t)
        t = re.sub(r'(<svg\b[^>]*>)', r'\1\n<defs>' + FILTER + '</defs>\n<g filter="url(#chalk)">', t, count=1)
        t = t.replace('</svg>', '</g>\n</svg>')
        open(f, 'w', encoding='utf-8').write(t); print(f)
