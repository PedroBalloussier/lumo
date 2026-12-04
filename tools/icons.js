const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const html=(sz,pad)=>`<html><body style="margin:0"><div style="width:${sz}px;height:${sz}px;display:grid;place-items:center;background:radial-gradient(70% 60% at 25% 20%,#8B5CF6 0%,transparent 70%),radial-gradient(60% 60% at 85% 90%,#FF8A3D 0%,transparent 70%),radial-gradient(50% 50% at 90% 15%,#3B82F6 0%,transparent 70%),#0F0B1A;font-family:system-ui,-apple-system,sans-serif"><span style="font-weight:800;font-size:${sz*(pad?0.26:0.32)}px;letter-spacing:-.05em;color:#fff">lumo</span></div></body></html>`;
for(const [n,sz,pad] of [["icon-192",192,0],["icon-512",512,0],["apple-touch-icon",180,0],["icon-maskable-512",512,1]]){await p.setViewportSize({width:sz,height:sz});await p.setContent(html(sz,pad));await p.screenshot({path:`../icons/${n}.png`})}
await b.close()})();
