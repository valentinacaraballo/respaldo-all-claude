
const fit=(t,fs,w,r=.47)=>Math.min(fs,Math.floor(w/(t.length*r)));
const TX=(x,y,t,fs,c,a='middle')=>`<text x="${x}" y="${y}" text-anchor="${a}" font-family="Anton" font-size="${fs}" fill="${c}">${t}</text>`;
function scene(i,lt,t){const sc=S[i],k=sc.k||[];let s='';
 if(sc.tp==='end')return bgEnd()+TX(540,930,CUENTA,84,C.crema)+`<text x="540" y="1010" text-anchor="middle" font-family="Inter" font-weight="600" font-size="36" fill="#c9b89a">${LEMA}</text>`;
 if(sc.tp==='r'){s+=fondo(TEMA,t,0,lt)+rays(.7)+chr('pocha',600,1960,1200,{t});s+='<g transform="translate(0,42)">'+title('EL CHUSMERÍO DE LA SEMANA','',bo((lt-.05)/.35)).replace('font-size="84"','font-size="70"')+'</g>';
  const w=Math.max(...sc.b.map(x=>x.length))*27+90;s+=bubble(110+w/2,680,w,sc.b,bo((lt-k[0])/.3));if(lt>k[1])s+=ribbon(540,1500,sc.r,bo((lt-k[1])/.25),'#d32f2f',-4,60);}
 if(sc.tp==='no'){s+=`<g style="filter:grayscale(1) sepia(.35) brightness(.8)">${fondo(TEMA,3,0,0)}${chr('pocha',600,1960,1200,{t:3,mute:1})}</g><rect width="1080" height="1920" fill="#1c120c" opacity=".35"/>`;s+=ribbon(540,650,sc.no,bo((lt+.05)/.22),C.bordo,-3,fit(sc.no,100,740,.52));}
 if(sc.tp==='d'){s+=fondo(TEMA,t,sc.ci+1,lt)+rays(.6)+chr('pocha',850,2000,500,{t,mute:1});const n=sc.rg.length,h=230+n*72,rot=[-1.2,1,-.6,1.2,-1][sc.ci%5];
  let q='';const fs=fit(sc.pr,104,730);q+=TX(0,-h/2+72,sc.et,fit(sc.et,46,700),sc.ojo?'#d32f2f':C.bordo)+TX(0,-h/2+108+fs*.86,sc.pr,fs,K);
  sc.rg.forEach((r,j)=>{const y=-h/2+246+j*72,p=bo((lt-k[j])/.28);if(p>0)q+=`<g transform="translate(0,${y}) scale(${p})">${`<rect x="-360" y="-34" width="720" height="60" rx="12" fill="#efe2c4"/>`}<circle cx="-322" cy="-4" r="13" fill="${sc.ojo?'#d32f2f':'#2e8b57'}" stroke="${K}" stroke-width="4"/><text x="-290" y="10" font-family="Inter" font-weight="800" font-size="${Math.min(40,Math.floor(630/(r.length*.56)))}" fill="${K}">${r}</text></g>`;});
  s+=paper(530,(sc.ojo?430:360)+h/2,800,h,q,bo((lt-.02)/.35),rot);if(sc.ojo)s+=ribbon(230,415,'OJO',bo((lt-.12)/.28),'#d32f2f',-6,66);}
 if(sc.tp==='f'){s+=fondo(TEMA,t,1,lt)+rays(.7)+chr('pocha',540,1960,1130,{t,mute:1,flip:1,rot:Math.sin(lt*3)*2});s+=ribbon(540,500,sc.f[0],bo((lt-.02)/.3),C.bordo,-3,fit(sc.f[0],78,720,.52));if(lt>k[0])s+=paper(540,690,800,170,TX(0,30,sc.f[1],fit(sc.f[1],84,720),'#2e8b57'),bo((lt-k[0])/.3),2);}
 return s;}
