const RED='#d0112b';
function dupla(x,y,h){const w=h*3589/587;return `<image href="fotos/sd100.png" x="${x-w/2}" y="${y-h}" width="${w}" height="${h}" filter="url(#sh)"/>`;}
function badge(x,y,n,p,col=RED){return `<g transform="translate(${x},${y}) scale(${p})" filter="url(#sh)"><rect x="-70" y="-46" width="140" height="92" rx="14" fill="#fff" stroke="${K}" stroke-width="5"/><rect x="-70" y="-46" width="140" height="30" rx="14" fill="${col}"/><rect x="-70" y="-26" width="140" height="10" fill="${col}"/><text y="34" text-anchor="middle" font-family="REM" font-weight="900" font-size="50" fill="${K}">${n}</text></g>`;}
const ST=[['ESTACIÓN MENDOZA',470],['BELGRANO',560],['PEDRO MOLINA',650],['25 DE MAYO',740],['PELLEGRINI',830]];
const TX=430;
function mapCard(inner,p){return `<g transform="translate(540,860) scale(${p}) translate(-540,-860)"><rect x="110" y="360" width="820" height="980" rx="30" fill="#fff" stroke="${K}" stroke-width="6" filter="url(#sh)"/>${inner}</g>`;}
function trunk(lt,lit,hi){let s=`<path d="M${TX},${ST[0][1]} V${ST[4][1]}" stroke="${RED}" stroke-width="22" stroke-linecap="round"/>`;
 ST.forEach(([n,y],j)=>{const on=lit(j);const H=hi&&hi(j);s+=`<g transform="translate(${TX},${y})">${H?`<circle r="40" fill="${CE}" opacity=".45"/>`:''}<circle r="${on?22:18}" fill="${on?'#fff':'#fff'}" stroke="${on?K:RED}" stroke-width="${on?8:6}"/>${on?`<circle r="9" fill="${RED}"/>`:''}<text x="48" y="15" font-family="REM" font-style="italic" font-weight="900" font-size="${on?38:34}" fill="${on?AZ:'#9aa6c8'}">${n}</text></g>`;});
 return s;}
function branches(p1,p2,lab){const y0=ST[4][1];let s='';
 // 103 a Benegas (izquierda)
 const L=`M${TX},${y0} C${TX},${y0+120} ${TX-160},${y0+160} ${TX-160},${y0+300} V1110`;
 const R=`M${TX},${y0} C${TX},${y0+90} ${TX+300},${y0+110} ${TX+340},${y0+260} L${TX+400},1110`;
 s+=`<path d="${L}" stroke="#e6e9f2" stroke-width="22" fill="none" stroke-linecap="round"/><path d="${R}" stroke="#e6e9f2" stroke-width="22" fill="none" stroke-linecap="round"/>`;
 s+=`<path d="${L}" stroke="${RED}" stroke-width="22" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-p2}"/>`;
 s+=`<path d="${R}" stroke="${RED}" stroke-width="22" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-p1}"/>`;
 if(lab){s+=`<g transform="translate(${TX-160},1110)"><circle r="24" fill="#fff" stroke="${K}" stroke-width="8"/><text y="70" text-anchor="middle" font-family="REM" font-style="italic" font-weight="900" font-size="34" fill="${AZ}">PARQUE BENEGAS</text><text y="108" text-anchor="middle" font-family="REM" font-weight="700" font-size="26" fill="#6b76a0">GODOY CRUZ</text></g>`;
  s+=`<g transform="translate(${TX+400},1110)"><circle r="24" fill="#fff" stroke="${K}" stroke-width="8"/><text y="70" text-anchor="middle" font-family="REM" font-style="italic" font-weight="900" font-size="34" fill="${AZ}">GUTIÉRREZ</text><text y="108" text-anchor="middle" font-family="REM" font-weight="700" font-size="26" fill="#6b76a0">MAIPÚ</text></g>`;}
 return s;}
function pathPt(which,u){// punto aproximado sobre la rama izquierda (u 0 en Benegas -> 1 en Pellegrini)
 const y0=ST[4][1];const pts=[[TX-160,1110],[TX-160,y0+300],[TX-120,y0+170],[TX-40,y0+90],[TX,y0]];const n=pts.length-1;const f=Math.min(n-1e-6,Math.max(0,u*n));const i=Math.floor(f),r=f-i;return [pts[i][0]+(pts[i+1][0]-pts[i][0])*r,pts[i][1]+(pts[i+1][1]-pts[i][1])*r];}
function scene(i,lt,t){let s='';const k=S[i].k||[];
 if(i===0){s+=bgVia(t);s+=estandarte(110,430,300,t,0)+estandarte(970,430,300,t,1.1);s+=dupla(-1300+eo((lt-0.2)/2.6)*1840,1395,230);
   s+=ribbon(540,410,'METROTRANVÍA',bo((lt-0.1)/0.35),AZ,-2,62);
   s+=pill(540,640,'AHORA PODÉS COMBINAR',bo((lt-0.5)/0.3),46,'#fff',AZ);
   if(lt>k[0])s+=pill(540,780,'GUTIÉRREZ · MAIPÚ',bo((lt-k[0])/0.3),44,RED,'#fff');
   if(lt>k[1])s+=pill(540,900,'PARQUE BENEGAS · GODOY CRUZ',bo((lt-k[1])/0.3),40,RED,'#fff');}
 if(i===1){s+=bgBlue(t);s+=ribbon(540,300,'TRAMO COMPARTIDO',bo((lt-0.05)/0.3),CE,-2,52);
   s+=mapCard(trunk(lt,j=>lt>k[1+j],null)+(lt>k[0]?`<g transform="translate(540,1080) scale(${bo((lt-k[0])/0.3)})">${''}</g>`:''),bo((lt-0.1)/0.4));
   if(lt>k[0])s+=pill(540,1040,'5 ESTACIONES COMPARTIDAS',bo((lt-k[0])/0.3),42,AZ,'#fff');}
 if(i===2){s+=bgBlue(t);s+=ribbon(540,300,'CADA UNO SU RECORRIDO',bo((lt-0.05)/0.3),CE,-2,48);
   const p1=eo((lt-k[1]+0.3)/1.4),p2=eo((lt-k[2]+0.3)/1.4);
   s+=mapCard(trunk(lt,()=>true,null)+branches(p1,p2,true)+(lt>k[1]?badge(TX+250,960,'101',bo((lt-k[1])/0.3)):'')+(lt>k[2]?badge(TX-250,980,'103',bo((lt-k[2])/0.3)):''),1);}
 if(i===3){s+=bgVia(t);s+=dupla(1500-eo((lt-0.1)/3)*1600,1395,230);
   s+=paper(540,700,820,300,`<text y="-40" text-anchor="middle" font-family="REM" font-style="italic" font-weight="900" font-size="60" fill="${AZ}">¿Y SI NECESITÁS</text><text y="34" text-anchor="middle" font-family="REM" font-style="italic" font-weight="900" font-size="60" fill="${AZ}">COMBINAR?</text>`,bo((lt-0.1)/0.35),-2);
   if(lt>k[0])s+=pill(540,960,'ES MUY SENCILLO',bo((lt-k[0])/0.3),48,CE,'#fff');}
 if(i===4){s+=bgBlue(t);s+=ribbon(540,300,'A LA VUELTA',bo((lt-0.05)/0.3),CE,-2,58);
   s+=mapCard(trunk(lt,()=>true,j=>j===4&&lt>k[1])+branches(1,1,true)+badge(TX+250,960,'101',1)+badge(TX-250,980,'103',1),1);
   if(lt>k[1])s+=pill(540,1285,'SE ENCUENTRAN EN PELLEGRINI',bo((lt-k[1])/0.3),36,RED,'#fff');}
 if(i===5){s+=bgBlue(t);s+=ribbon(540,300,'¿VENÍS DE BENEGAS?',bo((lt-0.05)/0.3),CE,-2,50);
   const u=eo((lt-k[0])/(k[1]-k[0]-0.3));const ok=j=>{const m={4:k[2],3:k[3],2:k[4],1:k[5]};return m[j]!==undefined&&lt>m[j];};
   let inner=trunk(lt,()=>true,ok)+branches(1,1,true)+badge(TX-250,980,'103',1);
   if(lt>k[0]){const [x,y]=pathPt(0,u);inner+=`<g transform="translate(${x},${y})"><circle r="30" fill="${AZ}" stroke="#fff" stroke-width="8"/><circle r="46" fill="none" stroke="${AZ}" stroke-width="4" opacity="${0.5+0.5*Math.sin(lt*8)}"/></g>`;}
   if(lt>k[6])inner+=badge(TX+250,960,'101',bo((lt-k[6])/0.3));
   s+=mapCard(inner,1);
   if(lt>k[2])s+=pill(540,1285,'BAJATE Y COMBINÁ CON EL 101',bo((lt-k[2])/0.3),36,RED,'#fff');}
 return s;}
