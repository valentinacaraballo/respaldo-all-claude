const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const i=+process.argv[3];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);const sc=(await p.evaluate(()=>SCENES))[i];
const n=Math.round(sc.d*30);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',`tmp_${i}.mp4`]);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),sc.s+f/30+0.0001);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)throw c;fs.renameSync(`tmp_${i}.mp4`,`scene_${i}.mp4`);await b.close();})();
