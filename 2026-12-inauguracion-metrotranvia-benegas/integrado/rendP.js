const {chromium}=require('playwright');const fs=require('fs');
const [html,dur,off,dir]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html+'#alpha');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(0));await p.waitForTimeout(500);
const n=Math.round(+dur*30);
for(let f=0;f<n;f++){await p.evaluate(t=>render(t),f/30-(+off));await p.screenshot({path:`${dir}/frame_${String(f).padStart(5,'0')}.png`,omitBackground:true});}
await b.close();console.log('DONE');})();
