import re
s=open('mapa_b.html').read()
s=s.replace(' filter="url(#ts)"','')
W='paint-order="stroke" stroke-linejoin="round" '
O=W+'stroke="#2b1a1e" stroke-width="%d" fill="#fff"'
R=W+'stroke="#fff" stroke-width="%d" fill="#d0112b"'
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('<ellipse cx="0" cy="62" rx="40" ry="8" fill="#3a1a1a" opacity=".18"/>','')
r('letter-spacing="7" fill="#6d0f1e"','letter-spacing="7" '+O%8)
r('font-size="74" fill="#6d0f1e"','font-size="74" '+O%14)
r('font-size="74" fill="#d0112b"','font-size="74" '+R%14)
r('font-size="40" fill="#6d0f1e"','font-size="40" '+O%10)
r('font-size="30" fill="#2b1a1e" opacity=".6"','font-size="30" '+O%8)
r('''fill="${lit?'#d0112b':'#2b1a1e'}" opacity="${dim?0.4:1}"''',W+'''stroke="${lit?'#fff':'#2b1a1e'}" stroke-width="9" fill="${lit?'#d0112b':dim?'#b9b0ae':'#fff'}"''')
r('stroke="#2b1a1e" stroke-opacity=".08" stroke-width="14"','stroke="#fff" stroke-width="22"')
for n in ('101','103'):
    r(f"$('p{n}').style.strokeDasharray=L{n};",f"$('b{n}').style.strokeDasharray=L{n};$('b{n}').style.strokeDashoffset=L{n}*(1-draw);$('p{n}').style.strokeDasharray=L{n};")
open('mapa_c.html','w').write(s)
