"""Merge raw event batches into one TSV + SQL seed (dedupe, fill gaps, prefer rows with photos)."""
import re, sys, unicodedata
H="starts_on ends_on start_time title artist venue category price_min ticket_url source_url image_url".split()
CATS={"concertos","teatro","festas","fado","jazz","classica","shows","humor","familia","gratis","outros"}
FEAT={"Elida Almeida","Iolanda","Richie Campbell","Rodrigo Leão","Macy Gray","Wonderland Lisboa","Muse","António Zambujo & Miguel Araújo","Mariza","Camané"}
def load(p):
    L=[l.rstrip("\n").split("\t") for l in open(p,encoding="utf-8") if l.strip()]
    hd=L[0]; out=[]
    for r in L[1:]:
        d=dict(zip(hd,[x.strip() for x in r]))
        out.append({k:d.get(k,"") for k in H})
    return out
def norm(s):
    s=unicodedata.normalize("NFKD",s.lower()); s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]"," ",s)
STOP=set("the and lisboa lisbon com concerto apresenta para o a os as de do da dos das no na em e um uma ao vivo live candlelight melhor".split())
def toks(e): return {w for w in norm(e["title"]+" "+e["artist"]).split() if len(w)>=4 and w not in STOP}
def same(a,b):
    if a["starts_on"]!=b["starts_on"] and not (a["ends_on"] or b["ends_on"]): return False
    ta,tb=toks(a),toks(b)
    if not ta or not tb: return False
    j=len(ta&tb)/min(len(ta),len(tb))
    if a["starts_on"]==b["starts_on"]: return j>=0.5 and (len(ta&tb)>=2 or min(len(ta),len(tb))==1)
    return j>=0.99 and norm(a["venue"])[:6]==norm(b["venue"])[:6]
def fullimg(u):
    if "cartazculturallisboa.pt/wp-content" in u: u=re.sub(r"-\d{2,4}x\d{2,4}(?=\.(jpg|jpeg|png|webp|avif)$)","",u)
    return u
rows=[]
for p in sys.argv[2:]:
    for e in load(p):
        e["image_url"]=fullimg(e["image_url"]) if e["image_url"] not in ("none","fail") else ""
        if e["category"] not in CATS: e["category"]="outros"
        end=e["ends_on"] or e["starts_on"]
        if end<"2026-12-04" or e["starts_on"]>"2027-02-04": continue
        m=next((r for r in rows if same(r,e)),None)
        if m:
            for k in H:
                if not m[k] and e[k]: m[k]=e[k]
        else: rows.append(e)
rows.sort(key=lambda r:(r["starts_on"],r["start_time"] or "99"))
with open(sys.argv[1],"w",encoding="utf-8") as f:
    f.write("\t".join(H)+"\n")
    for r in rows: f.write("\t".join(r[k] for k in H)+"\n")
def q(v): return "null" if v=="" else "'"+v.replace("'","''")+"'"
vals=[]
for r in rows:
    pm=r["price_min"]
    try: pm=str(float(pm)) if pm!="" else ""
    except: pm=""
    free=r["category"]=="gratis" or pm=="0.0"
    pt="Entrada livre" if free else (f"Desde {float(pm):g} €" if pm else "Ver preço no site")
    feat=any(x.lower() in (r["title"]+" "+r["artist"]).lower() for x in FEAT)
    vals.append("("+",".join([q(r["title"]),q(r["artist"]),q(r["category"]),q(r["venue"]),q(r["starts_on"]),q(r["ends_on"]),q(r["start_time"]),pm or "null",q(pt),str(free).lower(),q(r["ticket_url"]),q(r["source_url"]),q(r["image_url"]),str(feat).lower()])+")")
sql="delete from public.events;\ninsert into public.events (title,artist,category,venue,starts_on,ends_on,start_time,price_min,price_text,is_free,ticket_url,source_url,image_url,featured) values\n"+",\n".join(vals)+";\n"
open(sys.argv[1].replace(".tsv",".sql"),"w",encoding="utf-8").write(sql)
print(len(rows),"events;",sum(1 for r in rows if r["image_url"]),"with photo")
