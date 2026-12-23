// node rendS.js html dur off prefix  -> prefix_bg.mp4 (con fondo, sin audio)
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [html,dur,off,pre]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(0));await p.waitForTimeout(500);
const tmp=pre+'_bg.tmp.mp4';
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30',tmp]);
const n=Math.round(+dur*30);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),f/30-(+off));const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c!==0)throw 'ff';fs.renameSync(tmp,pre+'_bg.mp4');await b.close();})();
