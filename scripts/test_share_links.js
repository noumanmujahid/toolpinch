// Test shareable links on every tool page: change one input, build the share URL, reopen it, compare results.
// Run from repo root with a local server on :8765: node scripts/test_share_links.js $(ls tools/*.html)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:900}});const out=[];let ok=0;
for(const f of process.argv.slice(2)){const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,70)));
 try{await p.goto('http://localhost:8765/'+f);await p.waitForTimeout(350);
  const info=await p.evaluate(()=>{const c=document.querySelector('.mc-calculator');if(!c)return{skip:'no calculator'};const sb=c.querySelector('.tp-share');if(!sb)return{skip:'no share button'};
   const res=()=>{const r=c.querySelector('.mc-result,[aria-live]');return r?r.innerText.trim():''};
   const vis=x=>x.offsetParent!==null;let target=[...c.querySelectorAll('input[type=number][id]')].filter(vis)[0],sel=null,dt=null;if(!target)dt=[...c.querySelectorAll('input[type=date][id],input[type=time][id],input[type=text][id],textarea[id]')].filter(vis)[0];
   if(!target&&!dt){sel=[...c.querySelectorAll('select[id]')].find(s=>s.options.length>1&&s.offsetParent!==null);if(!sel)return{skip:'no number/select input'}}
   const r0=res();
   if(dt){if(dt.type==='date'){const d=new Date((dt.value||'2027-01-10')+'T12:00');d.setDate(d.getDate()+9);dt.value=d.toISOString().slice(0,10)}else if(dt.type==='time'){dt.value='07:45'}else{dt.value=(dt.value?dt.value+', 12':'10, 20, 35')}dt.dispatchEvent(new Event('input',{bubbles:true}));dt.dispatchEvent(new Event('change',{bubbles:true}))}else if(target){const v=+target.value||0;target.value=String(v?Math.round(v*2+1):7);target.dispatchEvent(new Event('input',{bubbles:true}));target.dispatchEvent(new Event('change',{bubbles:true}))}
   else{sel.selectedIndex=(sel.selectedIndex+1)%sel.options.length;sel.dispatchEvent(new Event('input',{bubbles:true}));sel.dispatchEvent(new Event('change',{bubbles:true}))}
   const btn=c.querySelector('button[data-action], button.mc-button');if(btn)btn.click();
   return{r0,r1:res(),id:(target||dt||sel).id,go:true}});
  if(info.skip){out.push('SKIP '+f+' ('+info.skip+')');await p.close();continue}
  await p.waitForTimeout(150);const r1=await p.evaluate(()=>{const c=document.querySelector('.mc-calculator');const r=c.querySelector('.mc-result,[aria-live]');return r?r.innerText.trim():''});
  await p.click('.tp-share');const url=await p.getAttribute('.tp-share','data-url');
  const q=await ctx.newPage();await q.goto(url.replace('https://www.toolpinch.com','http://localhost:8765'));await q.waitForTimeout(450);
  const r2=await q.evaluate(()=>{const c=document.querySelector('.mc-calculator');const r=c.querySelector('.mc-result,[aria-live]');return r?r.innerText.trim():''});await q.close();
  const strip=s=>s.replace(/Link copied[^\n]*/,'').replace(/\s+/g,' ').trim();
  if(!url.includes('?'))out.push('FAIL '+f+' no params in URL');
  else if(strip(r1)!==strip(r2))out.push('FAIL '+f+' result differs after reopening ('+info.id+')\n   R1: '+strip(r1).slice(0,110)+'\n   R2: '+strip(r2).slice(0,110));
  else if(strip(r1)===strip(info.r0))out.push('WARN '+f+' result did not change when '+info.id+' changed');
  else ok++;
  if(errs.length)out.push('JSERR '+f+' '+errs[0]);
 }catch(e){out.push('ERROR '+f+' '+e.message.slice(0,90))}await p.close()}
console.log('passed',ok);console.log(out.join('\n'));await b.close()})();
function location_fix(f){return f.replace(/\.html$/,'')}
