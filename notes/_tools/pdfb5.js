// A4 紙上印 B5 大小的內容（182×257mm），四周有裁切虛線
const {chromium}=require('playwright');
(async()=>{const [,,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+i);await p.waitForTimeout(500);
const line='border-color:#999;border-style:dashed;border-width:0;position:absolute;';
const head=`<div style="position:relative;width:210mm;height:24mm;margin:0;-webkit-print-color-adjust:exact">
<div style="${line}left:14mm;top:20mm;width:182mm;height:4mm;border-top-width:0.3mm;border-left-width:0.3mm;border-right-width:0.3mm"></div>
<div style="position:absolute;left:150mm;top:15.5mm;font-size:7pt;color:#999">✂ 沿虛線剪（B5）</div></div>`;
const foot=`<div style="position:relative;width:210mm;height:24mm;margin:0;-webkit-print-color-adjust:exact">
<div style="${line}left:14mm;top:0;width:182mm;height:4mm;border-bottom-width:0.3mm;border-left-width:0.3mm;border-right-width:0.3mm"></div>
<div style="position:absolute;left:0;width:210mm;top:5.5mm;text-align:center;font-size:7pt;color:#999"><span class="pageNumber"></span></div></div>`;
await p.pdf({path:o,format:'A4',margin:{top:'24mm',bottom:'24mm',left:'18mm',right:'18mm'},printBackground:true,displayHeaderFooter:true,headerTemplate:head,footerTemplate:foot});
await b.close();})();
