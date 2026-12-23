const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]+'#alpha');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const t of process.argv.slice(4)){await p.evaluate(t=>render(+t),t);await p.screenshot({path:`${process.argv[3]}_${t}.png`,omitBackground:true});}
await b.close();})();
