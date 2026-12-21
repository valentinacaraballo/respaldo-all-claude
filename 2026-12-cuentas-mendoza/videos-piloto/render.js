const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);/*warm*/await p.evaluate(()=>render(0));await p.waitForTimeout(800);
const sc=await p.evaluate(()=>SCENES);const list=[];
for(let i=0;i<sc.length;i++){const n=Math.round(sc[i].d*30);const out=`scene_${i}.mp4`,tmp=`tmp_${i}.mp4`;
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',tmp]);
 for(let f=0;f<n;f++){await p.evaluate(t=>render(t),sc[i].s+f/30+0.0001);const buf=await p.screenshot({type:'jpeg',quality:92});
   if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));if(code!==0)throw 'ff '+i;fs.renameSync(tmp,out);list.push(`file '${out}'`);}
fs.writeFileSync('list.txt',list.join('\n'));console.log(JSON.stringify(sc));await b.close();})();
