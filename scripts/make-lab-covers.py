"""Text-free AI Lab covers (1200x627). Emblem sits in the centre 300px so every crop stays complete.
Usage: python scripts/make-lab-covers.py <outdir>   (writes <slug>.svg; render with Edge, see make-lab-covers notes)"""
import sys, math, os
out = sys.argv[1]
W, H, CX, CY = 1200, 627, 600, 313

def wrap(bg1, bg2, bg3, body, defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset=".55" stop-color="{bg2}"/><stop offset="1" stop-color="{bg3}"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#3b2f6b" flood-opacity=".22"/></filter>
<filter id="sh2" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#3b2f6b" flood-opacity=".18"/></filter>
{defs}</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{body}
</svg>'''

def orb(x, y, r, c, o=.55): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}" filter="url(#blur)"/>'
def ring(r, c, o=.5, w=1.6, dash=''): return f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" {("stroke-dasharray="+chr(34)+dash+chr(34)) if dash else ""}/>'
def pt(r, a): return CX + r*math.cos(math.radians(a)), CY + r*math.sin(math.radians(a))
def rings(c, rs=(120,190,270,370,500,660), o=.35):
    return ''.join(ring(r, c, o*(1-i*.12)) for i, r in enumerate(rs))
def glass(x, y, w, h, rx, fill='#fff', o=.7): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{o}" filter="url(#sh2)"/>'
def dots(c, n=26, seed=3):
    import random; random.seed(seed); s=''
    for _ in range(n):
        x = random.choice([random.randint(30,330), random.randint(870,1170)]); y = random.randint(30,H-30)
        s += f'<circle cx="{x}" cy="{y}" r="{random.choice([2,3,4,6])}" fill="{c}" opacity="{random.choice([.25,.4,.6])}"/>'
    return s

# ---------- Krsna Uvaca: peacock feather eye, flute, lotus ----------
def krsna():
    b = orb(180,120,170,'#F6B79B') + orb(1030,500,200,'#B7A3E6') + orb(600,330,230,'#FFE3A8', .7) + rings('#C79A4B')
    # lotus petals behind
    for i in range(12):
        a = -90 + i*30
        x, y = pt(215, a)
        b += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="34" ry="92" transform="rotate({a+90} {x:.1f} {y:.1f})" fill="{["#F7C7B0","#E9C9F0","#FFE0A3"][i%3]}" opacity=".55"/>'
    b += f'<circle cx="{CX}" cy="{CY}" r="168" fill="#fff" opacity=".6" filter="url(#sh)"/>'
    # feather eye layers
    b += f'<ellipse cx="{CX}" cy="{CY}" rx="104" ry="146" fill="#2F7F86"/><ellipse cx="{CX}" cy="{CY}" rx="84" ry="124" fill="#3FA29A"/><ellipse cx="{CX}" cy="{CY}" rx="66" ry="102" fill="#E7B84B"/><ellipse cx="{CX}" cy="{CY}" rx="50" ry="80" fill="#4B3C9E"/><ellipse cx="{CX}" cy="{CY}" rx="30" ry="48" fill="#2A2169"/><ellipse cx="{CX-8}" cy="{CY-14}" rx="9" ry="14" fill="#fff" opacity=".6"/>'
    for i in range(-5,6):  # feather barbs
        b += f'<path d="M{CX+i*17} {CY-146+abs(i)*5} q{i*2} -22 {i*4} -40" stroke="#3FA29A" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>'
    # flute diagonal
    b += f'<g transform="rotate(-24 {CX} {CY})" filter="url(#sh2)"><rect x="{CX-210}" y="{CY+120}" width="420" height="24" rx="12" fill="#D7A24B"/>'
    for i in range(6): b += f'<circle cx="{CX-140+i*56}" cy="{CY+132}" r="5" fill="#8A5A1E"/>'
    b += '</g>'
    # sparkles
    for x,y,s in [(300,160,16),(910,130,12),(330,470,10),(930,470,18),(120,320,9),(1090,300,9)]:
        b += f'<path d="M{x} {y-s} Q{x} {y} {x+s} {y} Q{x} {y} {x} {y+s} Q{x} {y} {x-s} {y} Q{x} {y} {x} {y-s}Z" fill="#E7B84B" opacity=".8"/>'
    return wrap('#FFF3E4','#F6E4F2','#E6E3FA', b + dots('#C79A4B'))

# ---------- Observer Prime: governed eye + watched nodes ----------
def observer():
    b = orb(160,500,190,'#9ADFC8') + orb(1050,110,190,'#A9C8F5') + orb(600,320,220,'#D7F5EA', .8) + rings('#3C9C8A')
    # orbit nodes with checks
    for i,a in enumerate(range(-90, 270, 45)):
        r = 255 if i%2==0 else 210
        x,y = pt(r, a)
        b += f'<line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="#3C9C8A" stroke-width="1.6" opacity=".35"/>'
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="27" fill="#fff" filter="url(#sh2)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{"#38B28E" if i%3 else "#6C8EE8"}"/>'
        b += f'<path d="M{x-8:.1f} {y:.1f} l6 6 l11 -12" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # eye
    b += f'<path d="M{CX-150} {CY} Q{CX} {CY-125} {CX+150} {CY} Q{CX} {CY+125} {CX-150} {CY}Z" fill="#fff" filter="url(#sh)"/>'
    b += f'<circle cx="{CX}" cy="{CY}" r="68" fill="#2E8F86"/><circle cx="{CX}" cy="{CY}" r="52" fill="#4BB8A4"/><circle cx="{CX}" cy="{CY}" r="30" fill="#1D3B63"/><circle cx="{CX-11}" cy="{CY-12}" r="9" fill="#fff" opacity=".85"/>'
    b += f'<path d="M{CX-150} {CY} Q{CX} {CY-125} {CX+150} {CY}" fill="none" stroke="#3C9C8A" stroke-width="3" opacity=".6"/>'
    # scan arcs
    b += f'<path d="M{CX-100} {CY-150} A175 175 0 0 1 {CX+100} {CY-150}" fill="none" stroke="#38B28E" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
    return wrap('#EAFBF4','#E3F0FB','#EDE8FB', b + dots('#3C9C8A'))

# ---------- Project Elara: knowledge graph, central star ----------
def elara():
    b = orb(120,150,200,'#C9B3F5') + orb(1080,480,210,'#F5C0DC') + orb(600,320,230,'#E4D8FF', .8) + rings('#7E63D6')
    nodes = []
    for i,a in enumerate(range(-90,270,40)):
        r = 250 if i%2==0 else 200
        nodes.append(pt(r,a))
    for i,(x,y) in enumerate(nodes):
        b += f'<line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="#7E63D6" stroke-width="2" opacity=".4"/>'
        nx,ny = nodes[(i+1)%len(nodes)]
        b += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#7E63D6" stroke-width="1.4" opacity=".22"/>'
    for i,(x,y) in enumerate(nodes):
        c = ['#fff','#fff'][i%2]; r = 24 if i%2 else 30
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" filter="url(#sh2)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r-9}" fill="{["#9B7FF0","#F08CB8","#6FB6F0"][i%3]}"/>'
    b += f'<circle cx="{CX}" cy="{CY}" r="112" fill="#fff" opacity=".7" filter="url(#sh)"/><circle cx="{CX}" cy="{CY}" r="86" fill="#8F6FEB"/>'
    b += f'<path d="M{CX} {CY-56} Q{CX+8} {CY-8} {CX+56} {CY} Q{CX+8} {CY+8} {CX} {CY+56} Q{CX-8} {CY+8} {CX-56} {CY} Q{CX-8} {CY-8} {CX} {CY-56}Z" fill="#fff"/><circle cx="{CX+30}" cy="{CY-34}" r="7" fill="#2A2169"/>'
    # floating cards left/right
    b += glass(110,250,120,140,22) + glass(970,230,120,140,22)
    for x in (140,1000):
        for j in range(3): b += f'<rect x="{x}" y="{280+j*28 if x==140 else 260+j*28}" width="{60+j*10}" height="10" rx="5" fill="#9B7FF0" opacity=".55"/>'
    return wrap('#F4EEFF','#F8E9F4','#E8EEFB', b + dots('#7E63D6'))

# ---------- AutoPilot: route to a goal, paper plane ----------
def autopilot():
    b = orb(140,130,190,'#9CCBF5') + orb(1060,520,200,'#FFC6A6') + orb(600,320,230,'#DDEEFF', .8) + rings('#3E7FD1')
    # winding route through checkpoints
    b += f'<path d="M-20 520 C 200 560, 260 380, 420 400 S 560 480, 600 313 S 800 150, 960 230 S 1150 120, 1230 90" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/>'
    b += f'<path d="M-20 520 C 200 560, 260 380, 420 400 S 560 480, 600 313 S 800 150, 960 230 S 1150 120, 1230 90" fill="none" stroke="#3E7FD1" stroke-width="3" stroke-dasharray="3 14" stroke-linecap="round" opacity=".7"/>'
    for x,y in [(230,470),(420,400),(800,200),(960,230),(1100,140)]:
        b += f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" filter="url(#sh2)"/><circle cx="{x}" cy="{y}" r="14" fill="#38B28E"/><path d="M{x-6} {y} l4 5 l9 -10" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # compass hub
    b += f'<circle cx="{CX}" cy="{CY}" r="128" fill="#fff" opacity=".75" filter="url(#sh)"/><circle cx="{CX}" cy="{CY}" r="100" fill="none" stroke="#3E7FD1" stroke-width="2" stroke-dasharray="4 8" opacity=".6"/><circle cx="{CX}" cy="{CY}" r="86" fill="#3E7FD1"/>'
    b += f'<path d="M{CX-52} {CY+8} L{CX+56} {CY-44} L{CX+20} {CY+52} L{CX+4} {CY+14} Z" fill="#fff"/><path d="M{CX+4} {CY+14} L{CX+56} {CY-44}" stroke="#9CCBF5" stroke-width="4" stroke-linecap="round"/>'
    # target flag far right
    b += f'<circle cx="1100" cy="140" r="46" fill="none" stroke="#F08A5D" stroke-width="3" opacity=".6"/><circle cx="1100" cy="140" r="30" fill="none" stroke="#F08A5D" stroke-width="3" opacity=".45"/>'
    return wrap('#EAF4FF','#EFF1FD','#FFEFE4', b + dots('#3E7FD1'))

for n,f in [('krishna-uvaca',krsna),('observer-prime',observer),('project-elara',elara),('autopilot',autopilot)]:
    open(os.path.join(out,n+'.svg'),'w',encoding='utf-8').write(f())
