s=open('mapa_a.html').read()
BUR='#6d0f1e';RED='#d0112b';BLU='#1f3b8c';INK='#2b1a1e'
R=[
('flood-color="#000" flood-opacity=".5"','flood-color="#5a2a2a" flood-opacity=".14"'),
('<g id="tram">','<g id="tramOLD">'),
('</defs>','<g id="tram"><ellipse cx="0" cy="62" rx="40" ry="8" fill="#3a1a1a" opacity=".18"/><circle r="54" fill="#fff" stroke="'+BUR+'" stroke-width="5"/><image href="frente.png" x="-29" y="-46" width="58" height="93"/></g>\n</defs>'),
("if(BG){let g=`<linearGradient id=\"gr\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#0c1d55\"/><stop offset=\"1\" stop-color=\"#050b25\"/></linearGradient><rect width=\"1080\" height=\"1920\" fill=\"url(#gr)\"/>`;",
 "if(BG){let g=`<linearGradient id=\"gr\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#fbf8f3\"/><stop offset=\"1\" stop-color=\"#f1eadf\"/></linearGradient><rect width=\"1080\" height=\"1920\" fill=\"url(#gr)\"/><path d=\"M0,1660 L120,1590 L210,1625 L330,1520 L420,1580 L520,1490 L640,1585 L760,1530 L860,1600 L960,1545 L1080,1610 V1920 H0Z\" fill=\"#e9e0d2\"/><path d=\"M0,1740 L160,1680 L300,1720 L460,1650 L600,1715 L760,1660 L900,1720 L1080,1680 V1920 H0Z\" fill=\"#e2d7c6\"/>`;\n const NOGRID=1;"),
("for(let i=-20;i<40;i++)g+=","if(!NOGRID)for(let i=-20;i<40;i++)g+="),
('stroke="#fff" stroke-opacity=".14"','stroke="'+INK+'" stroke-opacity=".08"'),
('id="p103" fill="none" stroke="#ffe600"','id="p103" fill="none" stroke="'+BLU+'"'),
('id="p101" fill="none" stroke="#e3262f"','id="p101" fill="none" stroke="'+RED+'"'),
('r="9" fill="#fff" stroke="#0b1230" stroke-width="4"','r="9" fill="#fff" stroke="'+INK+'" stroke-width="4"'),
("return `<g opacity=\"${o}\" transform=\"translate(${dx},0)\"><text x=\"140\" y=\"300\" font-style=\"italic\" font-weight=\"900\" font-size=\"76\" fill=\"#ffe600\">${a}</text>${b?`<text x=\"300\" y=\"386\" font-style=\"italic\" font-weight=\"900\" font-size=\"76\" fill=\"#ffe600\">${b}</text>`:''}</g>`;}",
 "return `<g opacity=\"${o}\" transform=\"translate(${dx},0)\"><text x=\"140\" y=\"222\" font-weight=\"800\" font-size=\"30\" letter-spacing=\"7\" fill=\""+BUR+"\">METROTRANVÍA</text><rect x=\"140\" y=\"240\" width=\"70\" height=\"6\" rx=\"3\" fill=\""+RED+"\"/><text x=\"140\" y=\"330\" font-weight=\"800\" font-size=\"74\" fill=\""+BUR+"\">${a}</text>${b?`<text x=\"140\" y=\"412\" font-weight=\"800\" font-size=\"74\" fill=\""+RED+"\">${b}</text>`:''}</g>`;}"),
("fill=\"${hot?'#ffe600':'#fff'}\" stroke=\"#0b1230\" stroke-width=\"5\"","fill=\"${hot?'"+RED+"':'#fff'}\" stroke=\""+INK+"\" stroke-width=\"5\""),
("fill=\"${lit?'#ffe600':'#fff'}\" opacity=\"${dim?0.5:1}\" filter=\"url(#ts)\"","fill=\"${lit?'"+RED+"':'"+INK+"'}\" opacity=\"${dim?0.4:1}\""),
('fill="#0b1230" stroke="#fff" stroke-width="7"/><g','fill="#fff" stroke="'+INK+'" stroke-width="7"/><g'),
('font-style="italic" font-weight="900" font-size="40" fill="#fff">${a}','font-weight="800" font-size="40" fill="'+BUR+'">${a}'),
('font-weight="600" font-size="30" fill="#fff" opacity=".75">${b}','font-weight="600" font-size="30" fill="'+INK+'" opacity=".6">${b}'),
('stroke="#ffe600" stroke-width="6" opacity="${1-p/1.6}"','stroke="'+RED+'" stroke-width="6" opacity="${1-p/1.6}"'),
("<g transform=\"translate(${100*side},-6)\" opacity=\"${tagO}\"><rect x=\"-36\" y=\"-22\" width=\"72\" height=\"40\" rx=\"10\" fill=\"${col}\" stroke=\"#fff\" stroke-width=\"3\"/><text y=\"10\" text-anchor=\"middle\" font-weight=\"900\" font-size=\"28\" fill=\"${col=='#ffe600'?'#0b1230':'#fff'}\">${num}</text></g>",
 "<g transform=\"translate(${112*side},0)\" opacity=\"${tagO}\" filter=\"url(#ts)\"><rect x=\"-40\" y=\"-30\" width=\"80\" height=\"60\" rx=\"6\" fill=\"#fff\" stroke=\""+INK+"\" stroke-width=\"4\"/><rect x=\"-40\" y=\"-30\" width=\"80\" height=\"20\" rx=\"6\" fill=\"${col}\"/><rect x=\"-40\" y=\"-16\" width=\"80\" height=\"6\" fill=\"${col}\"/><text y=\"24\" text-anchor=\"middle\" font-weight=\"900\" font-size=\"28\" fill=\""+INK+"\">${num}</text></g>"),
("badge(860,1170,'101','#e3262f'","badge(860,1170,'101','"+RED+"'"),("C3='#ffe600'","C3='"+BLU+"'"),("C1='#e3262f'","C1='"+RED+"'"),

("return `<g transform=\"translate(${x},${y}) scale(${s})\"><rect x=\"-56\" y=\"-34\" width=\"112\" height=\"68\" rx=\"14\" fill=\"${col}\"/><text y=\"18\" text-anchor=\"middle\" font-weight=\"900\" font-size=\"46\" fill=\"${txt}\">${n}</text></g>`;}",
 "return `<g transform=\"translate(${x},${y}) scale(${s})\"><rect x=\"-54\" y=\"-44\" width=\"108\" height=\"88\" rx=\"8\" fill=\"#fff\" stroke=\""+INK+"\" stroke-width=\"5\"/><rect x=\"-54\" y=\"-44\" width=\"108\" height=\"30\" rx=\"8\" fill=\"${col}\"/><rect x=\"-54\" y=\"-24\" width=\"108\" height=\"10\" fill=\"${col}\"/><text y=\"34\" text-anchor=\"middle\" font-weight=\"900\" font-size=\"44\" fill=\""+INK+"\">${n}</text></g>`;}"),
("badge(240,1170,'103','#ffe600',(T-26.3)/0.35,'#0b1230')","badge(240,1170,'103','"+BLU+"',(T-26.3)/0.35)"),
("function pill(txt,p,col='#ffe600',fg='#0b1230')","function pill(txt,p,col='"+BUR+"',fg='#fff')"),
('font-style="italic" font-weight="900" font-size="40" fill="${fg}">${txt}','font-weight="800" font-size="38" fill="${fg}">${txt}'),
("pill('PODÉS BAJARTE EN',(T-43.8)/0.3,'#fff')","pill('PODÉS BAJARTE EN',(T-43.8)/0.3)"),
("pill('Y COMBINAR CON EL 101',(T-49.40)/0.3,'#e3262f','#fff')","pill('Y COMBINAR CON EL 101',(T-49.40)/0.3,'"+RED+"','#fff')"),
]
for a,b in R:
  assert a in s,a[:90]; s=s.replace(a,b)
open('mapa_b.html','w').write(s)
