const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [html,dur,off]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(-5));await p.waitForTimeout(500);
await p.screenshot({path:'bg.png'});
await p.goto('file://'+html+'#alpha');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(0));await p.waitForTimeout(500);
const ff=spawn('ffmpeg',['-v','error','-y','-loop','1','-framerate','30','-i','bg.png','-f','image2pipe','-c:v','png','-framerate','30','-i','-',
 '-filter_complex','[1:v]split[x][y];[0:v][x]overlay=shortest=1,format=yuv420p[o]',
 '-map','[o]','-c:v','libx264','-preset','veryfast','-crf','16','-r','30','exp_bg.tmp.mp4',
 '-map','[y]','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-r','30','exp_alpha.tmp.mov']);
const n=Math.round(+dur*30);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),f/30-(+off));const buf=await p.screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c!==0)throw 'ff';
fs.renameSync('exp_bg.tmp.mp4','exp_bg.mp4');fs.renameSync('exp_alpha.tmp.mov','exp_alpha.mov');await b.close();})();
