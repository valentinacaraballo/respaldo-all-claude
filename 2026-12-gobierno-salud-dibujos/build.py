import json,sys
D,SUBS,photo=json.load(open('timing.json')).values()
s=open('gob1.html').read()
S=[{'d':d,'src':src} for d,src in D]
s=s.replace('__SCENES__',json.dumps(S,ensure_ascii=False)).replace('__SUBS__',json.dumps(SUBS,ensure_ascii=False)).replace('__PHOTO__',photo)
open('gob1b.html','w').write(s)
