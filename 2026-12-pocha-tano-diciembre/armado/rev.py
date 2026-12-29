import subprocess,sys,json,glob
from PIL import Image
k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);N=9
S=Image.new('RGB',(N*190,(b-a+1)*338))
for r,n in enumerate(range(a,b+1)):
    v=f'out/{k}_{n:02d}/final.mp4';D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    m=json.load(open(f'out/{k}_{n:02d}/meta.json'));T=[];acc=0
    for tp,d in m['S']:T.append(acc+d*.62);acc+=d
    if abs(D-m['D'])>.12:print('duracion',v,D,m['D'])
    e=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','silencedetect=-38dB:0.6','-vn','-f','null','-'],capture_output=True,text=True).stderr
    print(n,round(D,1),[l.split('duration: ')[1] for l in e.splitlines() if 'silence_dur' in l],[l.split('start: ')[1] for l in e.splitlines() if 'silence_start' in l])
    for c,t in enumerate(T[:N]):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=190:338','r.png'],check=True);S.paste(Image.open('r.png'),(c*190,r*338))
S.save(f'rev_{k}_{a}.jpg',quality=88)
