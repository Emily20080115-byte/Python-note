// 頁面直接設成 B5（182×257mm），邊界很小、沒有頁碼；用 A4 印時選「實際大小／100%」
const {chromium}=require('playwright');
(async()=>{const [,,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+i);await p.waitForTimeout(500);
await p.pdf({path:o,width:'182mm',height:'257mm',margin:{top:'6mm',bottom:'6mm',left:'6mm',right:'6mm'},printBackground:true});
await b.close();})();
