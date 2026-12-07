// 把每段程式量高度，用 first-fit 塞進 B5 頁面（可以調換順序），盡量少用紙
const {chromium}=require('playwright');
(async()=>{const [,,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+i);await p.emulateMedia({media:'print'});await p.waitForTimeout(400);
const info=await p.evaluate(()=>{
  const PX=96/25.4, W=170*PX, H=245*PX - 6;
  document.body.style.cssText+=';width:'+W+'px;max-width:none;margin:0;padding:0';
  // 把 nlabel 到下一個 nlabel 之間的東西包成一個區塊
  const kids=[...document.body.children]; const blocks=[]; let cur=null;
  for(const k of kids){
    if(k.classList.contains('nlabel')||k.classList.contains('tbls')){cur=document.createElement('div');cur.className='blk';k.before(cur);blocks.push(cur);}
    if(cur){cur.appendChild(k);}
  }
  const st=document.createElement('style');st.textContent='.blk{display:flow-root;break-inside:avoid;page-break-inside:avoid;padding-bottom:3px}.pg{break-after:page;page-break-after:always}.pg:last-child{break-after:auto}';document.head.appendChild(st);
  const hs=blocks.map(x=>x.getBoundingClientRect().height);
  const last=blocks[blocks.length-1].classList.contains('tbls')||blocks[blocks.length-1].querySelector('.tbls');
  const pages=[]; // {rem, items}
  blocks.forEach((bk,idx)=>{
    const h=hs[idx];
    if(idx===blocks.length-1 && last){ // 表格放最後
      const lp=pages[pages.length-1]; if(lp && lp.rem>=h){lp.items.push(idx);lp.rem-=h;} else pages.push({rem:H-h,items:[idx]}); return;}
    let pg=pages.find(q=>q.rem>=h);
    if(!pg){pg={rem:H-h,items:[]};pages.push(pg);pg.items.push(idx);} else {pg.items.push(idx);pg.rem-=h;}
  });
  // 依頁重建
  const frag=document.createDocumentFragment();
  for(const q of pages){const d=document.createElement('div');d.className='pg';q.items.forEach(ix=>d.appendChild(blocks[ix]));frag.appendChild(d);}
  document.body.appendChild(frag);
  document.body.style.width='';
  return {n:blocks.length,pages:pages.length,sum:Math.round(hs.reduce((a,c)=>a+c,0)),H:Math.round(H),W:Math.round(W),rems:pages.map(q=>Math.round(q.rem))};
});
console.log(JSON.stringify(info));
await p.pdf({path:o,width:'182mm',height:'257mm',margin:{top:'6mm',bottom:'6mm',left:'6mm',right:'6mm'},printBackground:true});
await b.close();})();
