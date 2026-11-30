// Render scripts/out/fed-calendar-2027.html to PDF and PNG. Run from repo root after build_fed_calendar_print.py.
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1056,height:816},deviceScaleFactor:2});
await p.goto('file://'+path.resolve('scripts/out/fed-calendar-2027.html'));
await p.pdf({path:'downloads/2027-federal-pay-calendar.pdf',width:'11in',height:'8.5in',printBackground:true,pageRanges:'1'});
await p.screenshot({path:'assets/2027-federal-pay-calendar.png',fullPage:false});
const h=await p.evaluate(()=>document.querySelector('.page').scrollHeight);console.log('page height px',h,'(816 = fits one page)');await b.close()})();
