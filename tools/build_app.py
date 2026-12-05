import re,sys
src=sys.argv[1];out=sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt, (n,a[:80])
    s=s.replace(a,b)
SUPA_URL="https://eccdbouiwbcmcuhddtsw.supabase.co"
SUPA_KEY="sb_publishable_kuBT8g_xkeW4i6PLNRjP_w_1E_Znj0E"
# head
s=s.replace('<title>Lumo mockup</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n','''<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Lumo</title>
<meta name="description" content="Tudo o que acontece em Lisboa, num só sítio.">
<meta name="theme-color" content="#0F0B1A">
<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Lumo">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" href="icons/icon-192.png">
''',1)
rep('family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Syne:wght@600;700;800&family=Inter:wght@400;500;600;700&family=Unbounded:wght@500;600;700&family=Manrope:wght@400;500;600;700;800&family=Sora:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap','family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap')
rep('</style>\n','''/* real app: full screen */
html,body{margin:0;height:100%;overscroll-behavior:none}
html,body{height:100%;height:100dvh!important;overflow:hidden}
.stage{padding:0!important;display:block!important;position:relative!important;height:100%!important;height:100dvh!important;min-height:0!important;gap:0}
body[data-t=dark],html:has(body[data-t=dark]){background:#0F0B1A!important}body[data-t=light],html:has(body[data-t=light]){background:#FAF8FF!important}
.phone{width:100%!important;max-width:560px;margin:0 auto;height:100%!important;min-height:0!important;border-radius:0!important;padding:0!important;box-shadow:none!important;background:none!important}
.app{border-radius:0!important;--sb:max(env(safe-area-inset-top,0px),12px)}
.tabbar{bottom:max(8px,calc(env(safe-area-inset-bottom,0px) - 16px))}
.dbar{bottom:max(8px,calc(env(safe-area-inset-bottom,0px) - 16px))}
.dbar:not(.open){transform:translateY(calc(100% + 80px + env(safe-area-inset-bottom,0px)));visibility:hidden;transition:transform .45s cubic-bezier(.2,.8,.2,1),visibility 0s .45s}
.dbar.open{visibility:visible;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.calnav{display:flex;gap:6px}
.calnav button{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--ink) 8%,transparent)}
.calnav svg{width:16px;height:16px;stroke:var(--ink);fill:none;stroke-width:2.4}
.calnav button:last-child svg{rotate:180deg}
.loading{padding:60px 24px;text-align:center;color:var(--ink2)}
.srcl{color:var(--pur);font-weight:600}
a.tix{text-decoration:none}
.demo{font-size:12px;font-weight:700;padding:3px 8px;border-radius:999px;background:color-mix(in srgb,var(--pur) 16%,transparent);color:var(--pur);vertical-align:middle;margin-left:6px}
</style>
</head>
''',1)
s=s.replace('<body data-t="dark">','<body data-t="dark">',1)
# remove device chrome
rep('      <div class="island"></div>\n','')
s=re.sub(r'<div class="status" id="status">.*?</div>','',s,count=1,flags=re.S)
rep('      <div class="homebar"></div>\n','')
s=re.sub(r'\n  <div class="aside">.*?\n  </div>\n</div>','\n</div>',s,count=1,flags=re.S)
s=re.sub(r'const FONTS=.*?\nrenderAll\(\);\n\}',"BOOT_PLACEHOLDER\n}",s,count=1,flags=re.S)
# remove references to aside elements
rep('  $("jt").textContent=S.theme==="dark"?"Tema claro":"Tema escuro";$("jl").textContent=S.lang==="pt"?"English":"Português";\n','')
# data
s=re.sub(r'const EV=\[\n.*?\n\];\n','let EV=[];\n',s,count=1,flags=re.S)
rep('gratis:["Gratuito","Free"]};','gratis:["Gratuito","Free"],classica:["Clássica","Classical"],familia:["Família","Family"],outros:["Outros","Other"]};')
rep('gratis:["#1a0b24","#FB923C","#F472B6","#8B5CF6"]};','gratis:["#1a0b24","#FB923C","#F472B6","#8B5CF6"],classica:["#0b0a1f","#C4B5FD","#3B82F6","#F5D0FE"],familia:["#140a1f","#FBBF24","#F472B6","#22D3EE"],outros:["#0f0b1a","#8B5CF6","#FF8A3D","#3B82F6"]};')
rep('const day=d=>t("wd")[(5+d-4)%7]+" "+d+" "+t("mo");','''const TODAY=(()=>{const x=new Date();x.setHours(0,0,0,0);return x})();
const addD=(x,n)=>{const y=new Date(x);y.setDate(y.getDate()+n);return y};
const MO={pt:["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"],en:["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]};
const MOL={pt:["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"],en:["January","February","March","April","May","June","July","August","September","October","November","December"]};
const dkey=x=>x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0")+"-"+String(x.getDate()).padStart(2,"0");
const pdate=s=>{const[a,b,c]=s.split("-").map(Number);return new Date(a,b-1,c)};
const day=d=>{const x=addD(TODAY,d);return t("wd")[x.getDay()]+" "+x.getDate()+" "+MO[S.lang][x.getMonth()]};
const when=e=>day(e.d)+(e.h?", "+e.h:"");
const when2=e=>day(e.d)+(e.h?" · "+e.h:"");''')
rep('const price=e=>e.p===0?t("free"):(e.p2?t("from")+" ":"")+"€"+e.p;','const fmtE=n=>"€"+(Number(n)%1?Number(n).toFixed(2).replace(".",","):Number(n));\nconst price=e=>e.p===0?t("free"):e.p==null?(e.ptext||"—"):(e.p2&&e.p2!=e.p?t("from")+" ":"")+fmtE(e.p);')
s=s.replace('${day(e.d)}, ${e.h}','${when(e)}').replace('${day(e.d)} · ${e.h}','${when2(e)}')
# state defaults for real app
rep('const S={ob:0,name:"Pedro",gender:"m",guest:false,styles:new Set(["intim","big","late"]),when:new Set(["we","night"]),','const S={ob:0,name:"",gender:"",guest:false,styles:new Set(),when:new Set(),')
rep('ints:new Set(["concertos","fado","festas"]),','ints:new Set(),')
rep('saved:new Set(["fd"]),going:new Set(["fd","c2"]),day:4,','saved:new Set(),going:new Set(),day:"",cm:[new Date().getFullYear(),new Date().getMonth()],')
rep('inv:[{from:"tiago",ev:"f1"}],','inv:[],')
# dates logic
rep('function okDate(e){return S.date==="all"||(S.date==="today"&&e.d===4)||(S.date==="wknd"&&(e.d===5||e.d===6))||(S.date==="week"&&e.d<=10)}',
    'function okDate(e){const w=addD(TODAY,e.d).getDay();return S.date==="all"||(S.date==="today"&&e.d===0)||(S.date==="wknd"&&e.d<=6&&(w===0||w===6||w===5))||(S.date==="week"&&e.d<=6)}')
rep('const n=e.d-4,when=n===0','const n=e.d,when=n===0')
# calendar rewrite
cal_new='''function renderCal(){
  const mine=S.calMine,src=EV.filter(e=>!mine||S.going.has(e.id));
  const[Y,M]=S.cm,by={};src.forEach(e=>{const k=dkey(addD(TODAY,e.d));(by[k]=by[k]||[]).push(e)});
  const first=new Date(Y,M,1),off=(first.getDay()+6)%7,nd=new Date(Y,M+1,0).getDate();
  let cells="";for(let i=0;i<off;i++)cells+=`<span></span>`;
  for(let d=1;d<=nd;d++){const x=new Date(Y,M,d),k=dkey(x),L2=by[k]||[],g=L2.some(e=>S.going.has(e.id));
    cells+=`<button class="cd ${k===S.day?"sel":""} ${+x===+TODAY?"tod":""} ${x<TODAY?"past":""} ${g?"go":""}" data-a="day" data-k="${k}"><span>${d}</span><i>${L2.slice(0,3).map(()=>"<b></b>").join("")}</i></button>`}
  const D=(by[S.day]||[]).sort((a,b)=>a.h.localeCompare(b.h)),sd=pdate(S.day);
  const lab=t("wdl")[sd.getDay()]+", "+sd.getDate()+" "+MO[S.lang][sd.getMonth()];
  $("p-cal").innerHTML=`<h2>${t("cal")}</h2>
  <div class="seg calseg"><button class="${mine?"":"on"}" data-a="calmine" data-k="0">${t("calAll")}</button><button class="${mine?"on":""}" data-a="calmine" data-k="1">${t("calMine")}</button></div>
  <div class="calc glass"><div class="ch"><b>${MOL[S.lang][M]} ${Y}</b><div class="calnav"><button data-a="calm" data-k="-1" aria-label="prev">${I.back}</button><button data-a="calm" data-k="1" aria-label="next">${I.back}</button></div></div>
  <div class="cw">${t("wk").map(x=>`<span>${x}</span>`).join("")}</div><div class="cg">${cells}</div>
  <div class="ch" style="padding:10px 4px 0"><span class="lg"><i class="d"></i>${t("lgEv")}<i class="r"></i>${t("lgGo")}</span></div></div>
  <div class="sh" style="margin-top:18px">${lab}${S.day===dkey(TODAY)?` · ${t("today")}`:""}<small>${D.length} ${D.length===1?t("ev1"):t("evN")}</small></div>
  ${D.length?D.map(e=>`<article class="row glass" data-a="open" data-id="${e.id}"><div class="thumb"><div class="art">${art(e,1)}</div></div>
   <div class="nx"><b>${esc(e.t)}</b>${e.act===e.t?"":`<span>${esc(e.act)}</span>`}<span>${e.h?e.h+" · ":""}${esc(e.v)} · <span class="pr2">${esc(price(e))}</span></span></div>${S.going.has(e.id)?`<span class="gotag">${I.check}${t("going")}</span>`:`<span class="ct">${esc(cn(e.cat))}</span>`}</article>`).join(""):`<div class="empty"><b>${mine?t("calNoMine"):t("calNone")}</b>${mine?t("calNoMineS"):t("calNoneS")}</div>`}`;
}
'''
i=s.index('function renderCal(){');j=s.index('\n}\n',i)+3
s=s[:i]+cal_new+s[j:]
rep('  else if(a==="day"){S.day=+k;renderCal()}','  else if(a==="day"){S.day=k;renderCal()}\n  else if(a==="calm"){let[y,m]=S.cm;m+=+k;if(m<0){m=11;y--}if(m>11){m=0;y++}S.cm=[y,m];renderCal()}')
# detail: program/metro/source
rep('<h5>${t("prog")}</h5><div class="lu">${e.lu.map(([a,b])=>`<div>${esc(a)}<span>${esc(b)}</span></div>`).join("")}</div>','${e.lu.length?`<h5>${t("prog")}</h5><div class="lu">${e.lu.map(([a,b])=>`<div>${esc(a)}<span>${esc(b)}</span></div>`).join("")}</div>`:""}')
rep('<h5>${t("how")}</h5><p>${esc(e.a)}<br>Metro: ${esc(e.metro)}</p>','<h5>${t("how")}</h5><p>${esc(e.v)}${e.a?"<br>"+esc(e.a):""}<br><a class="srcl" href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(e.v+" Lisboa")}" target="_blank" rel="noopener">Google Maps ↗</a></p>')
s=s.replace('${t("src")} ${esc(e.site)} · ${t("srcU")}','${t("src")} <a class="srcl" href="${esc(e.src||e.url)}" target="_blank" rel="noopener">${esc(e.srcSite)}</a>')
s=s.replace('<b>${e.p2?"€"+e.p+" – €"+e.p2:price(e)}</b>','<b>${e.p!=null&&e.p2&&e.p2!=e.p?fmtE(e.p)+" – "+fmtE(e.p2):esc(price(e))}</b>')
s=s.replace('<small>${t("time")}</small><b>${e.h}</b>','<small>${t("time")}</small><b>${e.h||"—"}</b>')
# ticket buttons -> real links
s=s.replace('<button class="tix" data-a="tix" data-id="${e.id}">${t("tix")}${I.out}</button>','${e.url?`<a class="tix" href="${esc(e.url)}" target="_blank" rel="noopener">${t("tix")}${I.out}</a>`:""}')
rep('  const b=ev.target.closest("[data-a]");if(!b)return;','  if(ev.target.closest("a"))return;\n  const b=ev.target.closest("[data-a]");if(!b)return;')
# deck: future only (all are future anyway)
# boot
boot=r'''const SUPA="'''+SUPA_URL+r'''",KEY="'''+SUPA_KEY+r'''";
const host=u=>{try{return new URL(u).hostname.replace(/^www\./,"")}catch(e){return ""}};
function mapRow(r){const st=pdate(r.starts_on),en=r.ends_on?pdate(r.ends_on):st;const d=Math.max(0,Math.round((st-TODAY)/864e5));
  return {id:r.id,cat:CAT[r.category]?r.category:"outros",t:r.title,act:r.artist||r.title,v:r.venue,a:r.address||"",d,end:en,h:r.start_time?r.start_time.slice(0,5):"",
   p:r.is_free?0:(r.price_min==null?null:+r.price_min),p2:r.price_max==null?null:+r.price_max,ptext:r.price_text,url:r.ticket_url||r.source_url||"",site:host(r.ticket_url||r.source_url),
   src:r.source_url||r.ticket_url,srcSite:host(r.source_url||r.ticket_url),ds:[r.description_pt||"",r.description_en||r.description_pt||""],lu:[],feat:!!r.featured}}
const KEYS=["ob","name","gender","guest","lang","theme","logged","share","calMine","req","inv","photo"],SETS=["styles","when","ints","saved","going","friends"];
function persist(){try{const o={};KEYS.forEach(k=>o[k]=S[k]);SETS.forEach(k=>o[k]=[...S[k]]);o.rated=[...S.rated];o.aff=S.aff;o.done=$("onb").classList.contains("gone");localStorage.setItem("lumo2",JSON.stringify(o))}catch(e){}}
function restore(){try{const o=JSON.parse(localStorage.getItem("lumo2")||"null");if(!o)return false;KEYS.forEach(k=>{if(k in o)S[k]=o[k]});SETS.forEach(k=>{if(o[k])S[k]=new Set(o[k])});S.rated=new Map(o.rated||[]);if(o.aff)S.aff=o.aff;return !!o.done}catch(e){return false}}
app.addEventListener("click",()=>setTimeout(persist,0));
app.addEventListener("input",()=>setTimeout(persist,0));
async function fetchEv(){
  const today=dkey(TODAY),ctl=new AbortController(),tm=setTimeout(()=>ctl.abort(),15000);
  try{const r=await fetch(`${SUPA}/rest/v1/events?select=*&batch=eq.2&or=(starts_on.gte.${today},ends_on.gte.${today})&order=starts_on.asc,start_time.asc&limit=500`,{headers:{apikey:KEY,Authorization:"Bearer "+KEY},signal:ctl.signal,cache:"no-store"});
    if(!r.ok)throw new Error("HTTP "+r.status);return await r.json()}
  catch(e){throw new Error(e.name==="AbortError"?(S.lang==="pt"?"A ligação está lenta.":"Slow connection."):e.message)}finally{clearTimeout(tm)}
}
function setEv(rows){
  const today=dkey(TODAY);EV=rows.filter(r=>(r.ends_on||r.starts_on)>=today).map(mapRow);
  const fr=Object.keys(FR);fr.forEach((f,i)=>{if(!FR[f].h)FR[f].go=EV.filter((e,j)=>(j+i)%5===0).slice(0,3).map(e=>e.id)});
}
async function load(){
  let cached=null;try{cached=JSON.parse(localStorage.getItem("lumo-ev")||"null")}catch(e){}
  if(cached&&cached.length){setEv(cached);renderAll()}
  let rows=null,err=null;
  for(let k=0;k<2&&!rows;k++){try{rows=await fetchEv()}catch(e){err=e}}
  if(rows){setEv(rows);try{localStorage.setItem("lumo-ev",JSON.stringify(rows))}catch(e){}
    const ids=new Set(EV.map(e=>e.id));[...S.going].forEach(x=>{if(!ids.has(x))S.going.delete(x)});[...S.saved].forEach(x=>{if(!ids.has(x))S.saved.delete(x)});return}
  if(!EV.length)throw err;
}
app.addEventListener("change",ev=>{const f=ev.target.id==="phin"&&ev.target.files[0];if(!f)return;const im=new Image(),u=URL.createObjectURL(f);im.onload=()=>{const z=320,c=document.createElement("canvas"),m=Math.min(im.width,im.height);c.width=c.height=z;c.getContext("2d").drawImage(im,(im.width-m)/2,(im.height-m)/2,m,m,0,0,z,z);S.photo=c.toDataURL("image/jpeg",.85);URL.revokeObjectURL(u);persist();renderProfile()};im.src=u});
S.day=dkey(TODAY);const done=restore();
if(!Object.keys(S.aff).length)initAff();
if(!done){S.ob=0;$("onb").classList.remove("gone")}
renderAll();
const evMsg=h=>{let m=$("evmsg");if(!m){m=document.createElement("div");m.id="evmsg";m.className="loading";$("p-home").insertBefore(m,$("p-home").children[1]||null)}m.innerHTML=h;if(!h)m.remove()};
if(!EV.length)evMsg(S.lang==="pt"?"A carregar eventos…":"Loading events…");
load().then(()=>{evMsg("");renderAll()}).catch(err=>{renderAll();evMsg(`<b>${S.lang==="pt"?"Não foi possível carregar os eventos.":"Couldn't load events."}</b><br>${esc(err.message)}<br><br><button class="btn g" onclick="location.reload()">${S.lang==="pt"?"Tentar de novo":"Try again"}</button>`)});
if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));'''
rep('BOOT_PLACEHOLDER',boot)
# hero guard when EV empty
rep('  const e=nextEv()||EV.find(x=>x.feat),mine=!!nextEv(),el=$("next");','  const e=nextEv()||EV.find(x=>x.feat)||EV[0],mine=!!nextEv(),el=$("next");if(!e){el.innerHTML="";$("hart").innerHTML=art({id:"lm",cat:"festas"},1);return}')
# onboarding name default from "Pedro" -> uses S.name; welcome fine
# friends demo badge
rep('$("p-friends").innerHTML=`<div class="pgh"><h2>${t("frT")}</h2>','$("p-friends").innerHTML=`<div class="pgh"><h2>${t("frT")}<span class="demo">demo</span></h2>')
rep('else if(a==="invno"){S.inv.splice(+k,1);','else if(a==="invno"){S.inv.splice(+k,1);try{localStorage.setItem("lumo-inv-seen","1")}catch(e){}')
rep('else if(a==="invyes"){const v=S.inv.splice(+k,1)[0];','else if(a==="invyes"){const v=S.inv.splice(+k,1)[0];try{localStorage.setItem("lumo-inv-seen","1")}catch(e){}')
rep('<h5>${t("about")}</h5><p>${esc(e.ds[L()])}</p>','${e.ds[L()]?`<h5>${t("about")}</h5><p>${esc(e.ds[L()])}</p>`:""}')

# --- photos + no learn line (2026-12-04 17:40) ---
rep('function art(e,plain){','function art(e,plain){return art0(e,1)+(e.img?`<img class="ph" src="${esc(e.img)}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">`:"")}\nfunction art0(e,plain){')
rep('$("hart").innerHTML=art(e,1);','$("hart").innerHTML=art0(e,1);')
rep('<small class="learn" id="learn"></small>','')
rep('  learnLine();\n','')
rep('return {id:r.id,','return {img:r.image_url||"",id:r.id,')
rep('</style>','.art img.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}\n.art:has(img.ph)::after{display:none}\n</style>')

# --- 17:43: fresh account, no notif banner, profile photo ---
rep('  ${nn?`<button class="nbar glass" data-a="notif">${av(S.req[0]||S.inv[0].from,30)}<span>${S.req.length?esc(FR[S.req[0]].n.split(" ")[0])+" "+t("wants"):esc(FR[S.inv[0].from].n.split(" ")[0])+" "+t("invYou")}${nn>1?` <em>+${nn-1}</em>`:""}</span>${I.back}</button>`:""}\n','')
rep('friends:new Set(["rita","tiago","ana","joao"]),req:["marta"]','friends:new Set(),req:[],photo:""')
rep('<div class="card">${S.logged?`<div class="ava">${esc((S.name||"?").trim().charAt(0).toUpperCase())}</div>','<div class="card">${S.logged?`<label class="ava" title="Foto">${S.photo?`<img src="${S.photo}" alt="">`:esc((S.name||"?").trim().charAt(0).toUpperCase())}<i>+</i><input type="file" accept="image/*" id="phin" hidden></label>')
rep('`<div class="ava">?</div><h4>${t("guestT")}</h4>','`<label class="ava" title="Foto">${S.photo?`<img src="${S.photo}" alt="">`:"?"}<i>+</i><input type="file" accept="image/*" id="phin" hidden></label><h4>${t("guestT")}</h4>')
rep('</style>','.ava{position:relative;cursor:pointer}.ava img{width:100%;height:100%;object-fit:cover;border-radius:50%}.ava i{position:absolute;right:-2px;bottom:-2px;width:20px;height:20px;border-radius:50%;background:var(--card);color:var(--ink);font-style:normal;font-size:15px;line-height:20px;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.25)}\n</style>')

# --- accounts: Supabase Auth (tools/auth_block.js), 2026-12-04 ---
import os
AUTH=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"auth_block.js")).read()
rep('<script>\n{','<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.4/dist/umd/supabase.js"></script>\n<script>\n{')
rep('\n}\n</script>','\n'+AUTH+'\n}\n</script>')
rep('document.querySelectorAll(`[data-a=save][data-id=${id}]`)','document.querySelectorAll(`[data-a=save][data-id="${id}"]`)')
s=s.replace('</body>','</body>\n</html>')
open(out,'w').write(s)
print("ok",len(s))
