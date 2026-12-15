const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [v,w,h,out] of [['hero',1600,2000,'hero'],['wide',2400,1350,'studio']]){
const p=await b.newPage({viewport:{width:w,height:h}});p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:8765/scene.html?v=${v}&w=${w}&h=${h}`);await p.waitForFunction('window.done',null,{timeout:120000});
await p.screenshot({path:`/tmp/render/${out}.png`});}
await b.close()})();
