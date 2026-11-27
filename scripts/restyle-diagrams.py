import re,glob
DEFS='<linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3D6"/><stop offset="1" stop-color="#FFE3B0"/></linearGradient><filter id="shw" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#1F1147" flood-opacity=".25"/></filter>'
done=[]
for f in sorted(glob.glob('blog/*/*.svg')):
    t=open(f,encoding='utf8').read()
    if 'id="bgw"' in t or 'fill="#FFF7E6"' not in t: continue
    m=re.search(r'<rect width="\d+" height="\d+"[^>]*fill="#FFF7E6"[^>]*/>',t)
    if not m: continue
    root=m.group(0).replace('fill="#FFF7E6"','fill="url(#bgw)"')
    def sh(mm):
        s=mm.group(0)
        if 'filter=' in s or 'fill="none"' in s: return s
        r=re.search(r'rx="(\d+)"',s)
        if not r or int(r.group(1))<8: return s
        return s.replace('<rect','<rect filter="url(#shw)"',1)
    a,b=t.split(m.group(0),1)
    b=re.sub(r'<rect [^>]*/>',sh,b)
    t=a+root+b
    if '<defs>' in t: t=t.replace('<defs>','<defs>'+DEFS,1)
    else: t=re.sub(r'(<svg[^>]*>)',r'\1<defs>'+DEFS+'</defs>',t,1)
    open(f,'w',encoding='utf8').write(t); done.append(f.replace(chr(92),'/'))
print(len(done))
