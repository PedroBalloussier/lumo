/* ---- Lumo accounts (Supabase Auth) — inlined by tools/build_app.py inside the app block ---- */
const SB=(window.supabase&&supabase.createClient)?supabase.createClient(SUPA,KEY,{auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true,flowType:"implicit"}}):null;
const HOME=location.origin+location.pathname;
const AU={user:null,prof:null,ready:false,last:"",timer:0,email:"",step:"start",google:false};
const isU=x=>/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(x);
const myLink=()=>AU.prof?HOME+"?add="+encodeURIComponent(AU.prof.handle):HOME;
Object.assign(T.pt,{userS:"Sessão iniciada. Os teus gostos, eventos e amigos ficam guardados na tua conta.",emailS:"Se essa pessoa já tiver conta na Lumo, recebe o teu pedido.",
  loginS:"É opcional. Guarda os teus gostos, eventos e amigos em qualquer dispositivo.",auOut:"Terminar sessão",auEmailP:"o.teu@email.com",auPassP:"Palavra-passe (mín. 6)",auIn:"Entrar",auUp:"Criar conta",auForgot:"Esqueci-me da palavra-passe",
  auCheckT:"Confirma o teu email",auCheckS:"Enviámos um link para #. Abre-o para ativar a conta e depois entra aqui com a tua palavra-passe.",auBack:"Voltar",
  auBad:"Email ou palavra-passe errados.",auNotConf:"Ainda não confirmaste o email",auNotConfS:"Abre o link que te enviámos.",auResetS:"Enviámos um link para mudares a palavra-passe.",auNewT:"Nova palavra-passe",auSave:"Guardar",auSaved:"Palavra-passe alterada",auOr:"ou",auErr:"Não foi possível entrar",auNoSb:"Sem ligação ao servidor de contas.",auFrLogin:"Entra para adicionar amigos",auFrLoginS:"Com conta, os teus amigos veem os eventos a que vais e podes convidá-los.",
  auSent:"Pedido enviado",auNF:"Ainda não está na Lumo",auNFs:"Envia-lhe o teu link para se juntar.",auAlready:"Já são amigos",auSelf:"Esse és tu 🙂",auAcc:"Agora são amigos",auHandle:"O teu ID"});
Object.assign(T.en,{userS:"Signed in. Your tastes, events and friends are saved to your account.",emailS:"If they already have a Lumo account, they get your request.",
  loginS:"Optional. Keep your tastes, events and friends on any device.",auOut:"Sign out",auEmailP:"your@email.com",auPassP:"Password (min. 6)",auIn:"Sign in",auUp:"Create account",auForgot:"Forgot password",
  auCheckT:"Confirm your email",auCheckS:"We sent a link to #. Open it to activate your account, then sign in here with your password.",auBack:"Back",
  auBad:"Wrong email or password.",auNotConf:"You haven't confirmed your email yet",auNotConfS:"Open the link we sent you.",auResetS:"We sent you a link to change your password.",auNewT:"New password",auSave:"Save",auSaved:"Password changed",auOr:"or",auErr:"Couldn't sign in",auNoSb:"Can't reach the account server.",auFrLogin:"Sign in to add friends",auFrLoginS:"With an account, friends see the events you're going to and you can invite them.",
  auSent:"Request sent",auNF:"Not on Lumo yet",auNFs:"Send them your link so they can join.",auAlready:"You're already friends",auSelf:"That's you 🙂",auAcc:"You're now friends",auHandle:"Your ID"});
const GRAD=[["#FF8A3D","#EC4899"],["#3B82F6","#22D3EE"],["#8B5CF6","#F472B6"],["#10B981","#3B82F6"],["#F59E0B","#8B5CF6"]];
const gOf=id=>GRAD[[...id].reduce((a,c)=>a+c.charCodeAt(0),0)%GRAD.length];
const GBTN=`<svg viewBox="0 0 24 24" width="18" height="18" style="vertical-align:-3px;margin-right:6px"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.7-4.9h-4v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.4a7.2 7.2 0 0 1 0-4.7V6.6h-4a12 12 0 0 0 0 10.9l4-3.1z"/><path fill="#EA4335" d="M12 4.8c1.7 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1C6.3 6.9 8.9 4.8 12 4.8z"/></svg>`;

function auState(){const o={name:S.name,gender:S.gender,share:S.share,photo_url:S.photo&&!S.photo.startsWith("data:")?S.photo:(AU.prof?AU.prof.photo_url:""),
  going:[...S.going].filter(isU),prefs:{done:$("onb").classList.contains("gone"),ints:[...S.ints],styles:[...S.styles],when:[...S.when],aff:S.aff,rated:[...S.rated],saved:[...S.saved],lang:S.lang,theme:S.theme,calMine:S.calMine}};return o}
async function auPush(){
  if(!SB||!AU.user||!AU.ready)return;
  if(S.photo&&S.photo.startsWith("data:")){try{const blob=await (await fetch(S.photo)).blob(),path=AU.user.id+"/avatar.jpg";
    const r=await SB.storage.from("avatars").upload(path,blob,{upsert:true,contentType:"image/jpeg"});if(r.error)throw r.error;
    S.photo=SB.storage.from("avatars").getPublicUrl(path).data.publicUrl+"?v="+Date.now();persist0();renderProfile()}catch(e){console.warn("avatar",e)}}
  const o=auState(),js=JSON.stringify(o);if(js===AU.last)return;
  const {error}=await SB.from("profiles").update({...o,updated_at:new Date().toISOString()}).eq("id",AU.user.id);
  if(!error){AU.last=js;AU.prof={...AU.prof,...o}}else console.warn("push",error);
}
const persist0=persist;
persist=function(){persist0();if(AU.user&&AU.ready){clearTimeout(AU.timer);AU.timer=setTimeout(auPush,700)}};

async function auLoadSocial(){
  if(!SB||!AU.user)return;
  const {data,error}=await SB.rpc("my_social");if(error||!data){console.warn("social",error);return}
  const add=p=>{FR[p.id]={n:p.name||("@"+p.handle),h:p.handle,g:gOf(p.id),go:(p.going||[]),photo:p.photo||""}};
  data.friends.forEach(add);data.requests.forEach(add);
  S.friends=new Set(data.friends.map(p=>p.id));S.req=data.requests.map(p=>p.id);
  S.inv=data.invites.filter(v=>FR[v.from]).map(v=>({from:v.from,ev:v.ev,iid:v.id}));
  renderFriends();renderTabs();renderCal();if(S.cur)renderDetail();
}
async function auOnLogin(user){
  if(AU.user&&AU.user.id===user.id)return;
  AU.user=user;AU.ready=false;
  const {data:p,error}=await SB.from("profiles").select("*").eq("id",user.id).maybeSingle();
  if(error||!p){console.warn("profile",error);toast(t("auErr"),error?error.message:"");return}
  AU.prof=p;const pr=p.prefs||{};S.logged=true;S.guest=false;
  if(pr.done){
    // existing account: account wins, keep anything picked as guest on this device too
    S.name=p.name||S.name;S.gender=p.gender||S.gender;S.share=p.share;if(p.photo_url)S.photo=p.photo_url;
    ["ints","styles","when"].forEach(k=>{if(pr[k]&&pr[k].length)S[k]=new Set(pr[k])});
    S.going=new Set([...(p.going||[]),...S.going]);S.saved=new Set([...(pr.saved||[]),...S.saved]);
    S.rated=new Map([...(pr.rated||[]),...S.rated]);if(pr.aff&&Object.keys(pr.aff).length)S.aff=pr.aff;
    if(pr.lang)S.lang=pr.lang;if(pr.theme)S.theme=pr.theme;
    $("onb").classList.add("gone");
  }else{
    if(!S.name&&p.name)S.name=p.name;if(!S.photo&&p.photo_url)S.photo=p.photo_url;
    if(!$("onb").classList.contains("gone")){S.ob=1;}
  }
  AU.ready=true;$("modal").classList.remove("open");renderAll();persist();
  await auLoadSocial();
  const q=new URLSearchParams(location.search).get("add")||localStorage.getItem("lumo-add");
  if(q){try{localStorage.removeItem("lumo-add")}catch(e){}history.replaceState(null,"",HOME);auAddFriend(q)}
}
async function auAddFriend(v){
  if(!SB||!AU.user){loginSheet();return}
  const {data,error}=await SB.rpc("friend_request",{target:v});
  if(error){toast(t("auErr"),error.message);return}
  const M={sent:[t("auSent"),t("reqS")],accepted:[t("auAcc"),""],already:[t("auAlready"),""],self:[t("auSelf"),""],notfound:[t("auNF"),t("auNFs")]}[data]||[data,""];
  toast(M[0],M[1]);auLoadSocial();
}
async function auGoogle(){
  if(!SB)return toast(t("auNoSb"));persist0();
  const {error}=await SB.auth.signInWithOAuth({provider:"google",options:{redirectTo:HOME}});
  if(error)toast(t("auErr"),error.message);
}
async function auEmail(mode){
  if(!SB)return toast(t("auNoSb"));
  const email=$("auemail").value.trim(),password=$("aupass").value;AU.email=email;
  if(!email)return $("auemail").focus();
  if(mode==="forgot"){const {error}=await SB.auth.resetPasswordForEmail(email,{redirectTo:HOME});return error?toast(t("auErr"),error.message):toast(t("auResetS"),email)}
  if(password.length<6)return $("aupass").focus();
  if(mode==="up"){
    const {data,error}=await SB.auth.signUp({email,password,options:{emailRedirectTo:HOME}});
    if(error)return toast(t("auErr"),error.message);
    if(data.session)return auOnLogin(data.user);
    AU.step="check";return loginSheet();
  }
  const {data,error}=await SB.auth.signInWithPassword({email,password});
  if(error)return /confirm/i.test(error.message)?toast(t("auNotConf"),t("auNotConfS")):toast(t("auBad"));
  auOnLogin(data.user);
}
async function auNewPass(){
  const v=$("aunew").value;if(v.length<6)return $("aunew").focus();
  const {error}=await SB.auth.updateUser({password:v});
  if(error)return toast(t("auErr"),error.message);
  AU.step="start";$("modal").classList.remove("open");toast(t("auSaved"));
}
async function auSignOut(){
  if(SB)await SB.auth.signOut();
  try{localStorage.removeItem("lumo2")}catch(e){}
  location.replace(HOME);
}

// --- UI overrides ---
loginSheet=function(){
  const st=AU.step;
  $("mbox").innerHTML=st==="check"?`<h3>${t("auCheckT")}</h3><p>${t("auCheckS").replace("#",esc(AU.email))}</p><button class="btn g" data-a="au-back">${t("auIn")}</button>`:
   st==="newpass"?`<h3>${t("auNewT")}</h3><form class="auf" data-f="aunew"><input id="aunew" type="password" autocomplete="new-password" placeholder="${t("auPassP")}" minlength="6"><button class="btn g" type="submit">${t("auSave")}</button></form>`:
   `<h3>${t("loginT")}</h3><p>${t("loginS")}</p>${AU.google?`<button class="btn" data-a="au-google">${GBTN}${t("google")}</button><div class="auor">${t("auOr")}</div>`:""}
    <form class="auf" data-f="auemail"><input id="auemail" type="email" autocomplete="email" placeholder="${t("auEmailP")}" value="${esc(AU.email)}"><input id="aupass" type="password" autocomplete="current-password" placeholder="${t("auPassP")}">
    <div class="aub"><button class="btn g" type="submit" data-m="in">${t("auIn")}</button><button class="btn" type="submit" data-m="up">${t("auUp")}</button></div></form>
    <button class="lk aufg" data-a="au-forgot">${t("auForgot")}</button><button class="btn" style="border:0" data-a="close">${t("later")}</button>`;
  $("modal").classList.add("open");
};
const renderOnb0=renderOnb;
renderOnb=function(){
  if(S.ob===0&&AU.user){S.ob=1}
  renderOnb0();
  if(S.ob!==0)return;
  const bs=[...$("onb").querySelectorAll('[data-a="obacc"]')];
  if(bs.length>=3){bs[0].remove();if(AU.google){bs[1].dataset.a="au-google";bs[1].innerHTML=GBTN+t("google")}else bs[1].remove();bs[2].dataset.a="au-emailsheet";bs[2].textContent=t("email");if(bs[3])bs[3].dataset.a="au-emailsheet"}
};
const renderProfile0=renderProfile;
renderProfile=function(){
  renderProfile0();
  const c=$("p-profile").querySelector(".card");if(!c||!S.logged||!AU.prof)return;
  c.insertAdjacentHTML("beforeend",`<p style="margin:6px 0 0;font-size:13px">${esc(AU.user.email||"")}<br>${t("auHandle")}: <b>@${esc(AU.prof.handle)}</b></p><button class="btn" style="margin-top:12px" data-a="au-out">${t("auOut")}</button>`);
};
const renderFriends0=renderFriends;
renderFriends=function(){
  renderFriends0();
  const d=$("p-friends").querySelector(".demo");if(d)d.remove();
  if(!AU.user)$("p-friends").querySelector(".pgh").insertAdjacentHTML("afterend",`<div class="empty"><b>${t("auFrLogin")}</b>${t("auFrLoginS")}<br><br><button class="btn g" data-a="login">${t("login")}</button></div>`);
};
const addSheet0=addSheet;
addSheet=function(){
  addSheet0();const sp=$("mbox").querySelector(".lnk span");if(sp)sp.textContent=myLink().replace(/^https?:\/\//,"");
  if(S.addMode==="id"&&AU.prof){const p=$("mbox").querySelector(".mp");if(p)p.innerHTML=`${t("idS")} ${t("auHandle")}: <b>@${esc(AU.prof.handle)}</b>`}
};
const notifSheet0=notifSheet;
notifSheet=function(){S.inv=S.inv.filter(v=>FR[v.from]&&EV.some(e=>e.id===v.ev));notifSheet0()};

document.addEventListener("click",async ev=>{
  if(ev.target.closest("a"))return;
  const b=ev.target.closest("[data-a]");if(!b)return;
  const a=b.dataset.a,id=b.dataset.id,k=b.dataset.k;
  const stop=()=>{ev.stopPropagation();ev.preventDefault()};
  if(a==="au-google"){stop();auGoogle()}
  else if(a==="au-emailsheet"||a==="dologin"||a==="obacc"){stop();AU.step="start";loginSheet()}
  else if(a==="au-back"){stop();AU.step="start";loginSheet()}
  else if(a==="au-forgot"){stop();auEmail("forgot")}
  else if(a==="au-out"){stop();auSignOut()}
  else if(!AU.user&&(a==="addfr"||a==="invite"||a==="notif")){stop();loginSheet();toast(t("auFrLogin"))}
  else if(!AU.user)return;
  else if(a==="copylink"){stop();const l=myLink();try{if(navigator.share)await navigator.share({title:"Lumo",url:l});else{await navigator.clipboard.writeText(l);toast(t("linkCopied"),l.replace(/^https?:\/\//,""))}}catch(e){}}
  else if(a==="accept"){stop();const {error}=await SB.from("friendships").update({status:"accepted"}).eq("a",id).eq("b",AU.user.id);if(error)return toast(t("auErr"),error.message);toast(FR[id].n+" "+t("nowFr"));await auLoadSocial();notifSheet()}
  else if(a==="decline"){stop();await SB.from("friendships").delete().eq("a",id).eq("b",AU.user.id);await auLoadSocial();notifSheet()}
  else if(a==="invyes"||a==="invno"){stop();const v=S.inv[+k];if(!v)return;await SB.from("invites").delete().eq("id",v.iid);S.inv.splice(+k,1);
    if(a==="invyes"){S.going.add(v.ev);renderNext();renderDeck();renderCal();renderSaved();toast(t("goingT"),t("goingS"))}renderFriends();renderTabs();notifSheet();persist()}
  else if(a==="sendinv"||a==="sendmany"){stop();const to=a==="sendinv"?[id]:[...S.pick],evid=k;$("modal").classList.remove("open");
    const {error}=await SB.from("invites").upsert(to.map(x=>({from_id:AU.user.id,to_id:x,event_id:evid})),{onConflict:"from_id,to_id,event_id",ignoreDuplicates:true});
    if(error)return toast(t("auErr"),error.message);toast(t("invSent")+" "+to.map(x=>FR[x].n.split(" ")[0]).join(", "),(EV.find(x=>x.id===evid)||{}).act||"")}
},true);
document.addEventListener("submit",ev=>{
  const f=ev.target.closest("form");if(!f)return;const kind=f.dataset.f;
  if(kind==="auemail"){ev.preventDefault();ev.stopPropagation();auEmail((ev.submitter&&ev.submitter.dataset.m)||"in")}
  else if(kind==="aunew"){ev.preventDefault();ev.stopPropagation();auNewPass()}
  else if(kind==="add"&&AU.user){ev.preventDefault();ev.stopPropagation();const v=$("addv").value.trim();if(!v)return;$("addv").value="";$("modal").classList.remove("open");auAddFriend(v)}
},true);

if(SB){
  fetch(SUPA+"/auth/v1/settings",{headers:{apikey:KEY}}).then(r=>r.json()).then(j=>{AU.google=!!(j.external&&j.external.google);renderOnb()}).catch(()=>{});
  SB.auth.onAuthStateChange((evt,session)=>{if(evt==="PASSWORD_RECOVERY"){AU.step="newpass";setTimeout(loginSheet,300)}if(session&&session.user)setTimeout(()=>auOnLogin(session.user),0);else if(evt==="SIGNED_OUT"){AU.user=null;AU.prof=null}});
}else{renderFriends()}
{const q=new URLSearchParams(location.search).get("add");if(q){try{localStorage.setItem("lumo-add",q)}catch(e){}}}
renderFriends();renderProfile();renderOnb();
document.head.insertAdjacentHTML("beforeend",`<style>.auf{display:flex;flex-direction:column;gap:10px;margin:10px 0 4px}.auf input{font:inherit;padding:13px 14px;border-radius:14px;border:1px solid color-mix(in srgb,var(--ink) 14%,transparent);background:color-mix(in srgb,var(--ink) 5%,transparent);color:var(--ink);outline:none}.auf input:focus{border-color:var(--pur)}.aub{display:grid;grid-template-columns:1fr 1fr;gap:8px}.aub .btn{margin:0}.auor{text-align:center;font-size:13px;color:var(--ink2);margin:10px 0 0}.aufg{display:block;margin:6px auto 0;font-size:13px;color:var(--pur);font-weight:600}</style>`);
