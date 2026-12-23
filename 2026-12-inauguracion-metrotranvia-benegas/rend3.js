const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [html,dur,off,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html+'#alpha');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(0));await p.waitForTimeout(500);
const tmp=out+'.tmp.mov';
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','png','-framerate','30','-i','-','-c:v','prores_ks','-profile:v','4444','-qscale:v','14','-alpha_bits','8','-pix_fmt','yuva444p10le','-r','30',tmp]);
const n=Math.round(+dur*30);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),f/30-(+off));const buf=await p.screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c!==0)throw 'ff';fs.renameSync(tmp,out);await b.close();})();
