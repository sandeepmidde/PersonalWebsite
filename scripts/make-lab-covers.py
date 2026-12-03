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

def face(x, y, k=1.0, ink='#2A2354', blush='#FF9DB5'):
    """Cute face: big glossy eyes, blush, small smile."""
    e = ''
    for dx in (-30, 30):
        e += f'<ellipse cx="{x+dx*k}" cy="{y}" rx="{9*k}" ry="{12*k}" fill="{ink}"/><circle cx="{x+dx*k-3*k}" cy="{y-4*k}" r="{3.6*k}" fill="#fff"/><circle cx="{x+dx*k+3*k}" cy="{y+4*k}" r="{1.8*k}" fill="#fff"/>'
        e += f'<ellipse cx="{x+dx*k*1.55}" cy="{y+16*k}" rx="{9*k}" ry="{5.5*k}" fill="{blush}" opacity=".65"/>'
    e += f'<path d="M{x-9*k} {y+14*k} Q{x} {y+24*k} {x+9*k} {y+14*k}" fill="none" stroke="{ink}" stroke-width="{3.2*k}" stroke-linecap="round"/>'
    return e

def sparkle(x, y, s, c='#FFD66B', o=.9): return f'<path d="M{x} {y-s} Q{x} {y} {x+s} {y} Q{x} {y} {x} {y+s} Q{x} {y} {x-s} {y} Q{x} {y} {x} {y-s}Z" fill="{c}" opacity="{o}"/>'

# ---------- Krsna Uvaca: cute peacock with a tiny flute ----------
def krsna():
    b = orb(170,120,170,'#F6B79B') + orb(1030,500,200,'#B7A3E6') + orb(600,330,230,'#FFE3A8', .7) + rings('#C79A4B')
    # fan of feathers behind
    cols = [('#3FA29A','#E7B84B'),('#5B7FE0','#F4B6D0'),('#3FA29A','#E7B84B')]
    for i,a in enumerate(range(-150,-29,24)):
        x,y = pt(150,a); c1,c2 = cols[i%3]
        b += f'<g transform="rotate({a+90} {x:.1f} {y:.1f})"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="34" ry="62" fill="{c1}" opacity=".85"/><ellipse cx="{x:.1f}" cy="{y-4:.1f}" rx="21" ry="38" fill="{c2}"/><ellipse cx="{x:.1f}" cy="{y-6:.1f}" rx="10" ry="19" fill="#4B3C9E"/></g>'
    # body
    b += f'<ellipse cx="{CX}" cy="{CY+78}" rx="92" ry="22" fill="#3b2f6b" opacity=".12"/>'
    b += f'<ellipse cx="{CX}" cy="{CY+20}" rx="98" ry="104" fill="#4F8FE0" filter="url(#sh)"/><ellipse cx="{CX}" cy="{CY+44}" rx="62" ry="64" fill="#CFE6FF"/>'
    b += f'<circle cx="{CX}" cy="{CY-52}" r="62" fill="#4F8FE0"/><ellipse cx="{CX}" cy="{CY-46}" rx="46" ry="42" fill="#DDEEFF"/>'
    # crest
    for dx,h in [(-16,34),(0,44),(16,34)]:
        b += f'<line x1="{CX+dx}" y1="{CY-108}" x2="{CX+dx*1.5}" y2="{CY-108-h}" stroke="#3FA29A" stroke-width="4" stroke-linecap="round"/><circle cx="{CX+dx*1.5}" cy="{CY-108-h}" r="7" fill="#E7B84B"/>'
    b += face(CX, CY-52, 1.05) + f'<path d="M{CX-9} {CY-36} L{CX+9} {CY-36} L{CX} {CY-24}Z" fill="#F5A04B" stroke="#F5A04B" stroke-width="4" stroke-linejoin="round"/>'
    # wings + feet + tiny flute
    b += f'<ellipse cx="{CX-92}" cy="{CY+22}" rx="26" ry="52" fill="#3A78C8" transform="rotate(14 {CX-92} {CY+22})"/><ellipse cx="{CX+92}" cy="{CY+22}" rx="26" ry="52" fill="#3A78C8" transform="rotate(-14 {CX+92} {CY+22})"/>'
    b += f'<g stroke="#F5A04B" stroke-width="6" stroke-linecap="round"><line x1="{CX-26}" y1="{CY+120}" x2="{CX-26}" y2="{CY+134}"/><line x1="{CX+26}" y1="{CY+120}" x2="{CX+26}" y2="{CY+134}"/></g>'
    b += f'<g transform="rotate(-18 {CX+75} {CY+36})"><rect x="{CX+30}" y="{CY+26}" width="120" height="16" rx="8" fill="#E2A94D" filter="url(#sh2)"/>' + ''.join(f'<circle cx="{CX+56+i*24}" cy="{CY+34}" r="3.4" fill="#9A6A24"/>' for i in range(4)) + '</g>'
    for x,y,s2 in [(CX+150,CY-40,14),(CX-170,CY-70,12),(CX+190,CY+60,9),(CX-210,CY+40,10)]: b += sparkle(x,y,s2)
    b += f'<g fill="#C06FB0" opacity=".85"><circle cx="{CX+178}" cy="{CY-110}" r="7"/><rect x="{CX+183}" y="{CY-150}" width="4" height="42"/><path d="M{CX+187} {CY-150} q22 6 22 24" stroke="#C06FB0" stroke-width="4" fill="none"/></g>'
    return wrap('#FFF3E4','#F6E4F2','#E6E3FA', b + dots('#C79A4B'))

# ---------- Observer Prime: friendly owl with check badges ----------
def observer():
    b = orb(160,500,190,'#9ADFC8') + orb(1050,110,190,'#A9C8F5') + orb(600,320,220,'#D7F5EA', .8) + rings('#3C9C8A')
    for i,a in enumerate((-150,-110,-70,-30,150,110,70,30)):
        x,y = pt(250 if i%2==0 else 215, a)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="#fff" filter="url(#sh2)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="18" fill="{"#38B28E" if i%3 else "#6C8EE8"}"/><path d="M{x-7:.1f} {y:.1f} l5 6 l10 -11" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # owl
    b += f'<ellipse cx="{CX}" cy="{CY+112}" rx="96" ry="18" fill="#3b2f6b" opacity=".12"/>'
    b += f'<path d="M{CX-88} {CY-92} L{CX-62} {CY-130} L{CX-30} {CY-100}Z M{CX+88} {CY-92} L{CX+62} {CY-130} L{CX+30} {CY-100}Z" fill="#7C8FE8" stroke="#7C8FE8" stroke-width="12" stroke-linejoin="round"/>'
    b += f'<ellipse cx="{CX}" cy="{CY+8}" rx="108" ry="118" fill="#8E9DF0" filter="url(#sh)"/><ellipse cx="{CX}" cy="{CY+48}" rx="70" ry="70" fill="#E3E8FF"/>'
    for r_ in range(3): b += f'<path d="M{CX-30+r_*30} {CY+34+r_*0} q0 12 0 0" />' + f'<path d="M{CX-36+r_*36} {CY+54} q6 10 12 0" stroke="#B9C2F5" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    for dx in (-48, 48):
        b += f'<circle cx="{CX+dx}" cy="{CY-34}" r="44" fill="#fff"/><circle cx="{CX+dx}" cy="{CY-34}" r="44" fill="none" stroke="#B9C2F5" stroke-width="5"/>'
    b += face(CX, CY-34, 1.55, blush='#FFA7BE').replace(f'<ellipse cx="{CX-30*1.55}"', f'<ellipse cx="{CX-30*1.55}"')
    b += f'<path d="M{CX-10} {CY-8} L{CX+10} {CY-8} L{CX} {CY+8}Z" fill="#FFB547" stroke="#FFB547" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<ellipse cx="{CX-104}" cy="{CY+30}" rx="30" ry="62" fill="#7384E6" transform="rotate(10 {CX-104} {CY+30})"/><ellipse cx="{CX+104}" cy="{CY+30}" rx="30" ry="62" fill="#7384E6" transform="rotate(-10 {CX+104} {CY+30})"/>'
    b += f'<g stroke="#FFB547" stroke-width="7" stroke-linecap="round"><line x1="{CX-28}" y1="{CY+124}" x2="{CX-28}" y2="{CY+140}"/><line x1="{CX+28}" y1="{CY+124}" x2="{CX+28}" y2="{CY+140}"/></g>'
    b += f'<circle cx="{CX+108}" cy="{CY+84}" r="30" fill="#38B28E" filter="url(#sh2)"/><path d="M{CX+95} {CY+84} l9 10 l17 -19" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for x,y,s2 in [(CX-190,CY-60,13),(CX+200,CY-40,11),(CX-220,CY+60,9)]: b += sparkle(x,y,s2,'#8EE0C6')
    return wrap('#EAFBF4','#E3F0FB','#EDE8FB', b + dots('#3C9C8A'))

# ---------- Project Elara: friendly robot buddy with a graduation cap ----------
def elara():
    b = orb(120,150,200,'#C9B3F5') + orb(1080,480,210,'#F5C0DC') + orb(600,320,230,'#E4D8FF', .8) + rings('#7E63D6')
    for i,a in enumerate(range(-160,20,36)):
        x,y = pt(260 if i%2==0 else 215, a); x2,y2 = pt(260 if i%2==0 else 215, a+180)
        for xx,yy in ((x,y),(x2,y2)):
            b += f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="22" fill="#fff" filter="url(#sh2)"/><circle cx="{xx:.1f}" cy="{yy:.1f}" r="13" fill="{["#9B7FF0","#F08CB8","#6FB6F0"][i%3]}"/>'
    b += f'<ellipse cx="{CX}" cy="{CY+122}" rx="96" ry="16" fill="#3b2f6b" opacity=".12"/>'
    # body, arms
    b += f'<rect x="{CX-70}" y="{CY+34}" width="140" height="88" rx="38" fill="#B9A4F7" filter="url(#sh2)"/><circle cx="{CX}" cy="{CY+78}" r="22" fill="#fff" opacity=".85"/>' + sparkle(CX,CY+78,15,'#8F6FEB',1)
    b += f'<ellipse cx="{CX-86}" cy="{CY+70}" rx="18" ry="34" fill="#9B83F0" transform="rotate(16 {CX-86} {CY+70})"/><ellipse cx="{CX+86}" cy="{CY+70}" rx="18" ry="34" fill="#9B83F0" transform="rotate(-16 {CX+86} {CY+70})"/>'
    # head
    b += f'<line x1="{CX}" y1="{CY-122}" x2="{CX}" y2="{CY-142}" stroke="#9B83F0" stroke-width="6" stroke-linecap="round"/><circle cx="{CX}" cy="{CY-150}" r="11" fill="#FFD66B"/>'
    b += f'<rect x="{CX-100}" y="{CY-126}" width="200" height="150" rx="62" fill="#C7B6FA" filter="url(#sh)"/><rect x="{CX-80}" y="{CY-100}" width="160" height="100" rx="46" fill="#F5F1FF"/>'
    b += f'<circle cx="{CX-108}" cy="{CY-52}" r="14" fill="#9B83F0"/><circle cx="{CX+108}" cy="{CY-52}" r="14" fill="#9B83F0"/>'
    b += face(CX, CY-54, 1.15, blush='#FFA7C7')
    # graduation cap
    b += f'<path d="M{CX-96} {CY-120} L{CX} {CY-158} L{CX+96} {CY-120} L{CX} {CY-84}Z" fill="#4B3C9E" stroke="#4B3C9E" stroke-width="8" stroke-linejoin="round"/><path d="M{CX+84} {CY-117} L{CX+84} {CY-76}" stroke="#FFD66B" stroke-width="5" stroke-linecap="round"/><circle cx="{CX+84}" cy="{CY-72}" r="7" fill="#FFD66B"/>'
    b += glass(110,260,120,130,22) + glass(970,240,120,130,22)
    for x,y0 in ((140,288),(1000,268)):
        for j in range(3): b += f'<rect x="{x}" y="{y0+j*28}" width="{58+j*10}" height="10" rx="5" fill="#9B7FF0" opacity=".55"/>'
    for x,y,s2 in [(CX-200,CY-110,13),(CX+210,CY-90,14),(CX+170,CY+110,9)]: b += sparkle(x,y,s2,'#FFD66B')
    return wrap('#F4EEFF','#F8E9F4','#E8EEFB', b + dots('#7E63D6'))

# ---------- AutoPilot: cheerful paper plane following a route ----------
def autopilot():
    b = orb(140,130,190,'#9CCBF5') + orb(1060,520,200,'#FFC6A6') + orb(600,320,230,'#DDEEFF', .8) + rings('#3E7FD1')
    route = 'M-20 540 C 160 590, 240 400, 400 430 S 540 560, 600 480'
    b += f'<path d="{route}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/><path d="{route}" fill="none" stroke="#3E7FD1" stroke-width="3" stroke-dasharray="3 14" stroke-linecap="round" opacity=".7"/>'
    b += f'<path d="M600 480 C 680 440, 760 230, 900 250 S 1100 130, 1230 100" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/><path d="M600 480 C 680 440, 760 230, 900 250 S 1100 130, 1230 100" fill="none" stroke="#3E7FD1" stroke-width="3" stroke-dasharray="3 14" stroke-linecap="round" opacity=".7"/>'
    for x,y in [(230,500),(400,430),(850,245),(1060,170)]:
        b += f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" filter="url(#sh2)"/><circle cx="{x}" cy="{y}" r="14" fill="#38B28E"/><path d="M{x-6} {y} l4 5 l9 -10" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # clouds
    for x,y,s2 in [(250,150,1),(950,470,1.2),(1120,300,.7)]:
        b += f'<g transform="translate({x} {y}) scale({s2})" fill="#fff" opacity=".9"><circle cx="0" cy="0" r="30"/><circle cx="34" cy="8" r="24"/><circle cx="-34" cy="10" r="22"/><rect x="-56" y="8" width="112" height="26" rx="13"/></g>'
    # plane
    pl = f'<g transform="translate({CX} {CY-8}) rotate(-14)">'
    pl += '<ellipse cx="0" cy="130" rx="98" ry="14" fill="#3b2f6b" opacity=".1" transform="rotate(14)"/>'
    pl += '<path d="M-140 -10 L150 -70 L28 112 L-8 36Z" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round" filter="url(#sh)"/>'
    pl += '<path d="M-8 36 L150 -70" stroke="#B9D4F7" stroke-width="6" stroke-linecap="round"/><path d="M-140 -10 L-8 36 L28 112Z" fill="#CFE3FF" stroke="#CFE3FF" stroke-width="10" stroke-linejoin="round"/>'
    pl += '</g>'
    b += pl
    b += f'<g transform="translate({CX-6} {CY-6}) rotate(-14)">' + face(0, 0, 1.05, blush='#FFA7BE') + '</g>'
    b += f'<circle cx="1060" cy="170" r="48" fill="none" stroke="#F08A5D" stroke-width="3" opacity=".5"/>'
    for x,y,s2 in [(CX-210,CY-120,13),(CX+210,CY+110,12),(CX-250,CY+60,9)]: b += sparkle(x,y,s2,'#FFB88A')
    return wrap('#EAF4FF','#EFF1FD','#FFEFE4', b + dots('#3E7FD1'))

for n,f in [('krishna-uvaca',krsna),('observer-prime',observer),('project-elara',elara),('autopilot',autopilot)]:
    open(os.path.join(out,n+'.svg'),'w',encoding='utf-8').write(f())
