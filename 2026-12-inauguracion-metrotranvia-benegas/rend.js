// node rend.js html bg.mp4 dur offset out.mp4  -> overlays the HTML (transparent PNG) over a blurred bg
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [html,bg,dur,off,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(0));await p.waitForTimeout(500);
const tmp=out.replace(/\.mp4$/,'.tmp.mp4');
const ff=spawn('ffmpeg',['-v','error','-y','-i',bg,'-f','image2pipe','-c:v','png','-framerate','30','-i','-','-filter_complex','[0:v]fps=30,gblur=sigma=22,eq=saturation=0.8[b];[b][1:v]overlay=shortest=1,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','18','-r','30',tmp]);
const n=Math.round(+dur*30);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),f/30-(+off));const buf=await p.screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c!==0)throw 'ff';fs.renameSync(tmp,out);await b.close();})();
