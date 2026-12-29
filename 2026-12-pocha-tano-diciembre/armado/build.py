import json,re,os,sys,subprocess,unicodedata,shutil,glob
from spec import P,T,NOM
SK='/tmp/claude-0/s/822138344837/scratchpad/sk4/'
U='/mnt/user-data/uploads/Downloads/'
def f(p):return glob.glob(glob.escape(U)+p)[0]
V=json.load(open('voces.json'));TR=json.load(open('trans.json'))
SRC=[('narr',[1,2,3,4],'*No, Pocha_ solo*',TR[0]),('tano',[9,10,11,12],'*Ayer en la esta*',TR[1]),('narr',[5,6,7,8],'*No, Pocha_ se l*',TR[2]),('narr',[9,10,11,12],'*A medio hacer*',TR[3]),('narr',[13,14,15,16],'*Regalados no*',TR[4]),('tano',[13,14,15,16],'*Ayer en el caf*',TR[5]),('tano',[1,2,3,4],'*Ayer en la farm*',TR[6]),('tano',[5,6,7,8],'*Ayer en la vino*',TR[7]),
 ('pocha',list(range(1,9)),'*14_52_39*',V[0]),('pocha',list(range(9,17)),'*14_52_42*',V[1])]
VEL={'narr':1.12,'tano':1.05,'pocha':1.0}
nz=lambda s:re.sub(r'[^a-z0-9ñ ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','\0')) if not unicodedata.combining(c)).replace('\0','ñ')).strip()
os.makedirs('voz',exist_ok=True);SEG={}
for kind,ids,pat,tr in SRC:
    segs=[[]]
    for w in tr['words']:
        t=w['text']
        if t.startswith('[long'):segs.append([]);continue
        if t.startswith('[') or t.endswith(']'):continue
        segs[-1].append(w)
    segs=[s for s in segs if s];assert len(segs)==len(ids),(kind,len(segs))
    for i,(n,s) in enumerate(zip(ids,segs)):
        a=max(0,s[0]['start']-.05);b=s[-1]['end']+.18
        if i+1<len(segs):b=min(b,segs[i+1][0]['start']-.25)
        b=max(b,s[-1]['end'])
        v=VEL[kind];out=f'voz/{kind}_{n:02d}.wav'
        if not os.path.exists(out):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f(pat),'-af',f'atempo={v},afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse,aresample=48000','-ac','1',out],check=True)
        SEG[kind,n]=dict(w=[[x['text'],(x['start']-a)/v,(x['end']-a)/v] for x in s],d=(b-a)/v)
# ---- números a cifras para subtítulos
UN=dict(zip('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince'.split(),range(16)))
UN.update({'dieciocho':18,'veintiuno':21,'veintitres':23,'veinticinco':25,'veintisiete':27,'veintiocho':28,'veintinueve':29,'treinta':30,'cuarenta':40,'cincuenta':50,'sesenta':60,'setenta':70,'ciento':100,'doscientos':200,'trescientos':300,'cuatrocientos':400,'novecientos':900})
FIX=[('cero setenta y cinco por ciento','0,75%'),('cero cincuenta','0,50%'),('cero veinticinco','0,25%'),('tres coma treinta y seis','3,36'),('dos mil treinta cero','2030, CERO')]
def cifras(W):
    out=[];i=0
    while i<len(W):
        n=[nz(x[0]) for x in W[i:i+8]]
        hit=False
        for k,v in FIX[:4]:
            q=k.split()
            if n[:len(q)]==q:
                pun=re.sub(r'.*?([.,:;?!]*)$',r'\1',W[i+len(q)-1][0]);out.append([v+pun,W[i][1],W[i+len(q)-1][2]]);i+=len(q);hit=True;break
        if hit:continue
        j=i;tot=0;cur=0;ok=0
        while j<len(W):
            t=nz(W[j][0])
            if t in UN and not(j>i and nz(W[j-1][0]) in UN and UN[t]>=UN[nz(W[j-1][0])]):cur+=UN[t];ok+=1
            elif t=='mil' and (j>i or nz(W[j+1][0])=='novecientos'):tot+=max(cur,1)*1000;cur=0;ok+=1
            elif t=='y' and j>i and nz(W[j-1][0]) in UN and 30<=UN[nz(W[j-1][0])]<100 and j+1<len(W) and UN.get(nz(W[j+1][0]),99)<10:pass
            else:break
            j+=1
            if re.search(r'[.,:;?!]$',W[j-1][0]):break
        val=tot+cur;prev=nz(out[-1][0]) if out else ''
        if ok and (val>=11 or (val>=3 and prev in('ruta','viernes','sabado','domingo','el') and (prev!='el' or nz(W[j][0] if j<len(W) else '')=='de')) or (prev=='pocha' and nz(W[j][0] if j<len(W) else '')=='de')):
            pun=re.sub(r'.*?([.,:;?!]*)$',r'\1',W[j-1][0]);pre='¡' if W[i][0].startswith('¡') else '¿' if W[i][0].startswith('¿') else ''
            s=str(val) if val<1000 or 1900<=val<2100 else f'{val:,}'.replace(',','.')
            if j<len(W)-1 and nz(W[j][0])=='por' and nz(W[j+1][0])=='ciento':
                pun=re.sub(r'.*?([.,:;?!]*)$',r'\1',W[j+1][0]);s+='%';j+=2
            out.append([pre+s+pun,W[i][1],W[j-1][2]]);i=j
        else:
            t=W[i][0].replace('Tumái','Toumai');out.append([t,W[i][1],W[i][2]]);i+=1
    return out
MALA=set('de del la el los las en y a un una con por que su para se no al es lo o te le uno ya e tu nos casi hay más mas unos unas son va'.split())
def subs(W,mx):
    W=cifras(W);F=[];c=[]
    for w in W:
        c.append(w)
        if re.search(r'[.:;?!,]$',w[0]):F.append(c);c=[]
    if c:F.append(c)
    L=lambda q:len(' '.join(x[0] for x in q))
    R=[]
    for q in F:   # junta frases cortas separadas por coma
        if R and R[-1][-1][0].endswith(',') and L(R[-1]+q)<=mx:R[-1]=R[-1]+q
        else:R.append(q)
    C=[]
    for q in R:
        n=len(q);best=[(0,[])]+[None]*n
        for j in range(1,n+1):
            for i in range(j):
                if best[i] is None:continue
                l=L(q[i:j])
                if l>mx and j-i>1:continue
                k=(mx-l)**2/mx+14
                if l<mx*.4:k+=25
                if j<n:
                    u,v=nz(q[j-1][0]),nz(q[j][0])
                    if u in MALA:k+=60
                    if u in('ruta','doble'):k+=90
                    if v in('de','del') or v in('pesos','artificial','aires','millones','horas','ciento','day','romero','cuyo','dolares'):k+=30
                    if re.search(r'\d',q[j-1][0]) and not q[j-1][0].endswith(','):k+=30
                if best[j] is None or best[i][0]+k<best[j][0]:best[j]=(best[i][0]+k,best[i][1]+[q[i:j]])
        C+=best[n][1]
    return [[round(c[0][1],3),round(c[-1][2],3),' '.join(x[0] for x in c).upper()] for c in C]
def ancla(W,frase,desde=0,hasta=1e9):
    q=nz(frase).split();n=[nz(x[0]) for x in W]
    for i in range(len(W)-len(q)+1):
        if n[i:i+len(q)]==q and W[i][1]>=desde-.02 and W[i][1]<hasta:return W[i][1]
    raise SystemExit(f'ancla no encontrada: {frase} (desde {desde:.2f}) en {" ".join(n)}')
def env(wav):
    import struct,math
    raw=subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','24000','-f','s16le','-'],capture_output=True,check=True).stdout
    n=len(raw)//2;x=struct.unpack('<%dh'%n,raw[:n*2]);e=[math.sqrt(sum(v*v for v in x[i:i+800])/800) for i in range(0,n-799,800)]
    top=sorted(e)[int(len(e)*.93)] or 1;return [round(min(1,v/top),3) for v in e]
ADEL=.12
def html(k,S,sub,en,wav,esc,cuenta,lema):
    h=open(SK+f'video-estilo-{k}/plantillas/plantilla_{k}.html').read()
    for a,b in (('__SUBS__',json.dumps(sub,ensure_ascii=False)),('__S__',json.dumps(S,ensure_ascii=False)),('__ENV__',json.dumps(en)),('__CUENTA__',cuenta),('__LEMA__',lema),('__ESCENAS__',open('fondos.js').read()+esc)):h=h.replace(a,b)
    h=h.replace('const w=t.length*17+80','const w=t.length*18+100').replace('#sub{','#sub{text-wrap:balance;',1);return h
def pocha(n):
    sp=P[n];p=SEG['pocha',n];q=SEG['narr',n];t0=round(p['d']+.22,3);W=q['w']
    st=[];prev=0
    for d in sp['d']:
        s=ancla(W,d[0],prev);st.append(s);prev=s
    fin=ancla(W,'así que',st[-1]);corte=st[0]
    lim=st+[fin]
    pt=lambda a,b:round(a-b,3)
    S=[dict(d=t0-.05,k=[.35,pt(ancla(p['w'],sp['r'][0]),0)],tp='r',b=sp['b'],r=sp['r'][1],sub=[[max(0,a-ADEL),x] for a,b,x in subs(p['w'],40)])]
    ini=t0-.05;SS=subs(W,40)
    def nar(a,b):
        L=[[max(0,round(t0+s-ADEL-a,3)),x,1] for s,e,x in SS if a-.3<=t0+s-ADEL<b-.05]
        prev=[x for s,e,x in SS if t0+s-ADEL<a-.3 and t0+e>a+.15]
        if prev and (not L or L[0][0]>.15):L.insert(0,[0,prev[-1],1])
        return L
    e=t0+corte-.1;S.append(dict(d=e-ini,k=[],tp='no',no=sp['no'],sub=nar(ini,e)));ini=e
    for i,d in enumerate(sp['d']):
        e=t0+lim[i+1]-.1;ks=[ancla(W,a,st[i]-.01,lim[i+1]) for a,_ in d[3]]
        S.append(dict(d=e-ini,k=[pt(t0+x-.1,ini) for x in ks],tp='d',et=d[1],pr=d[2],rg=[x for _,x in d[3]],ojo=d[4],ci=i,sub=nar(ini,e)));ini=e
    e=t0+q['d']+.35;pp=[w for w in W if w[1]>fin and nz(w[0]).startswith('pocha')];k2=[w[1] for w in W if pp and w[1]>pp[-1][1]] or [fin+1]
    if n==4:k2=[ancla(W,'también se',fin)]
    if n==8 or n==15 or n==10:pass
    S.append(dict(d=e-ini,k=[pt(t0+k2[0]-.05,ini)],tp='f',f=list(sp['f']),sub=nar(ini,e)));S.append(dict(d=1.6,k=[],tp='end',sub=[]))
    for s in S:s['d']=round(s['d'],3)
    return S,t0
def tano(n):
    sp=T[n];q=SEG['tano',n];W=q['w'];st=[];prev=0
    n1=ancla(W,'nadie lee');ya=ancla(W,'ya que');prev=ya+1
    for d in sp['d']:
        s=ancla(W,d[0],prev);st.append(s);prev=s
    fin=ancla(W,'ahora sí',st[-1]);lim=st+[fin];S=[];ini=0
    def add(e,ab,**k):
        nonlocal ini
        k['k']=[round(x-.1-ini,3) for x in ab];k['d']=round(e-ini,3);S.append(k);ini=e
    add(n1-.12,[ancla(W,sp['qb'][0])],tp='q',q=sp['q'],qb=sp['qb'][1]);add(st[0]-.1,[ya],tp='l')
    for i,d in enumerate(sp['d']):add(lim[i+1]-.1,[ancla(W,a,st[i]-.01,lim[i+1]) for a,_ in d[3]],tp='d',m=d[1],l=d[2],tg=[x for _,x in d[3]],ci=i)
    add(q['d']+.3,[ancla(W,a,fin) for a,_ in sp['fin']],tp='f',f=[x for _,x in sp['fin']]);S.append(dict(d=1.6,k=[],tp='end'))
    for s in S:s['bg']='dark'
    return S,subs(W,28)
if __name__=='__main__':
    solo=sys.argv[1:]
    for n in range(1,17):
        for k in ('pocha','tano'):
            idv=f'{k}_{n:02d}'
            if solo and idv not in solo:continue
            o=f'out/{idv}';os.makedirs(o,exist_ok=True)
            if not os.path.exists(o+'/assets'):os.symlink(SK+f'video-estilo-{k}/assets',o+'/assets')
            pre=f'const TEMA={n};\n'
            if k=='pocha':
                S,t0=pocha(n);h=html(k,S,[],env(f'voz/pocha_{n:02d}.wav'),None,pre+open('esc_pocha.js').read(),'@MendozaEnCriollo','Chismes de barrio, datos de verdad')
            else:
                S,sb=tano(n);h=html(k,S,sb,env(f'voz/tano_{n:02d}.wav'),None,pre+open('esc_tano.js').read(),'@ElDatoCuyano','Mendoza, sin vueltas')
                h=h.replace('const B={','const B=sc.tp!=="end"&&sc.tp!=="l"?fondo(TEMA,t,sc.ci||0,lt):{')
            open(o+'/video.html','w').write(h);D=sum(s['d'] for s in S)
            json.dump(dict(t0=t0 if k=='pocha' else 0,D=D,S=[(s['tp'],s['d']) for s in S],shots=[]),open(o+'/meta.json','w'))
            if k=='pocha':
                a=int((t0-.28)*1000);b=int(t0*1000)
                subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/pocha_{n:02d}.wav','-i',SK+'video-estilo-pocha/assets/corte_disco.wav','-i',f'voz/narr_{n:02d}.wav','-filter_complex',f'[1]atrim=0:0.42,afade=t=out:st=0.3:d=0.12,adelay={a}|{a},volume=0.6[s];[2]adelay={b}|{b}[n];[0][s][n]amix=inputs=3:normalize=0:duration=longest,apad,atrim=0:{D},loudnorm=I=-14:TP=-1.5[a]','-map','[a]','-ar','48000',o+'/audio.wav'],check=True)
            else:subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/tano_{n:02d}.wav','-af',f'apad,atrim=0:{D},loudnorm=I=-14:TP=-1.5','-ar','48000',o+'/audio.wav'],check=True)
            print(idv,round(D,1),[round(s['d'],1) for s in S])
