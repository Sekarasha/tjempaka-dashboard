import random, datetime as dt, json
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
random.seed(11)
START=dt.date(2026,9,14); END=dt.date(2026,12,17)
days=[START+dt.timedelta(d) for d in range((END-START).days+1)]
EV_START=dt.date(2026,10,11); EV_END=dt.date(2026,10,24); EVENT_DAY=dt.date(2026,10,17)
phase=lambda d:"Sebelum" if d<EV_START else ("Selama" if d<=EV_END else "Sesudah")
HARI=["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
platforms={"Instagram":{"f0":1200,"g":0.010,"posts":4,"formats":{"Reels":.5,"Carousel":.3,"Foto":.2}},
           "TikTok":{"f0":800,"g":0.016,"posts":5,"formats":{"Video":1.0}},
           "YouTube":{"f0":150,"g":0.008,"posts":1,"formats":{"Shorts":.75,"Video Panjang":.25}}}
pillars={"Budaya":1.0,"Emansipasi":1.1,"Wellness":1.22,"Scent Story":0.78,"BTS":0.65}
fmt_mult={"Reels":1.25,"Carousel":1.0,"Foto":0.75,"Video":1.0,"Shorts":1.0,"Video Panjang":0.8}
slot_mult={"06-10":0.8,"10-14":0.9,"14-18":1.0,"18-22":1.3}
caps={"Budaya":["Wangi yang lahir dari cerita nusantara","Melati, cendana, dan kamu","Tradisi yang dipakai dengan cara baru"],
 "Emansipasi":["Perempuan berdaya, wangi berani","Suaramu, identitasmu","Untuk kamu yang memilih jalannya sendiri"],
 "Wellness":["Napas pelan, wangi tenang","Ritual pagi sebelum kelas","Yoga, jeda, dan aroma favorit"],
 "Scent Story":["Kenalan sama notes TJEMPAKA","Top, middle, base: ini ceritanya","Kenapa cempaka?"],
 "BTS":["Di balik layar produksi","Packing pesanan hari ini","Tim kecil, mimpi besar"]}
tags_base=["#tjempaka","#parfumlokal"]
tags_p={"Budaya":["#budayaindonesia"],"Emansipasi":["#perempuanberdaya"],"Wellness":["#selfcare"],"Scent Story":["#scentoftheday"],"BTS":["#behindthescenes"]}
camp_boost=lambda d: 3.2 if EV_START<=d<=EV_END else (1.6 if EV_END<d<=EV_END+dt.timedelta(14) else 1.0)
daily=[]; foll={p:v["f0"] for p,v in platforms.items()}
for d in days:
    for p,v in platforms.items():
        new=max(0,int(foll[p]*v["g"]/3*camp_boost(d)*random.uniform(.6,1.4))); unf=int(new*random.uniform(.05,.2))
        foll[p]+=new-unf
        daily.append({"tanggal":d,"platform":p,"followers":foll[p],"follower_baru":new,"unfollow":unf})
df_daily=pd.DataFrame(daily); fmap={(r.tanggal,r.platform):r.followers for r in df_daily.itertuples()}
posts=[]; pid=1
weeks=sorted({d-dt.timedelta(d.weekday()) for d in days})
for p,v in platforms.items():
    for w in weeks:
        for _ in range(max(1,v["posts"]+random.choice([-1,0,0,1]))):
            d=w+dt.timedelta(random.randint(0,6))
            if d<START or d>END: continue
            fmt=random.choices(list(v["formats"]),weights=v["formats"].values())[0]
            pil=random.choices(list(pillars),weights=[.25,.2,.2,.2,.15])[0]
            if phase(d)=="Selama" and random.random()<.6: pil="Wellness"
            slot=random.choice(list(slot_mult)); hour={"06-10":(6,9),"10-14":(10,13),"14-18":(14,17),"18-22":(18,21)}[slot]; hour=random.randint(*hour)
            f=fmap[(d,p)]; camp={"Sebelum":1.0,"Selama":1.9,"Sesudah":1.25}[phase(d)]
            reach=int({"Instagram":0.9,"TikTok":3.5,"YouTube":2.2}[p]*f*fmt_mult[fmt]*slot_mult[slot]*camp*random.lognormvariate(0,.45))
            views=int(reach*random.uniform(1.1,1.6)) if fmt not in("Foto","Carousel") else None  # tidak tersedia, bukan 0
            er=0.045*pillars[pil]*fmt_mult[fmt]**.5*slot_mult[slot]**.5*random.uniform(.7,1.3)*{"Instagram":1,"TikTok":1.15,"YouTube":0.8}[p]
            eng=max(3,int(reach*er)); likes=int(eng*.78); comments=int(eng*.09); shares=int(eng*.07); saves=max(0,eng-likes-comments-shares)
            tags=tags_base+tags_p[pil]+(["#tjempakayoga"] if phase(d)=="Selama" else [])
            posts.append({"post_id":f"P{pid:04d}","tanggal":d,"hari":HARI[d.weekday()],"jam":f"{hour:02d}:{random.choice([0,15,30,45]):02d}","slot_waktu":slot,"platform":p,"format":fmt,"pillar":pil,
              "fase_campaign":phase(d),"caption":random.choice(caps[pil]),"hashtags":" ".join(tags),"reach":reach,"views":views,
              "likes":likes,"comments":comments,"shares":shares,"saves":saves,"link":""}); pid+=1
df_posts=pd.DataFrame(posts).sort_values(["tanggal","jam"]).reset_index(drop=True)
pos=["Wanginya enak banget, nggak nyengat","Suka banget sama konsep budayanya","Packaging cantik, cocok buat kado","Akhirnya ada parfum lokal yang wanginya tahan lama","Yoganya seru, kapan ada lagi?","Ini wangi melati yang modern banget","Kontennya relate banget sama anak kampus","Harganya masuk buat mahasiswa"]
neu=["Ini ada ukuran travel size?","Beli di mana ya kak?","Notes-nya apa aja?","Event berikutnya di kampus mana?","Ada promo buat mahasiswa?","Kirim ke luar Jawa bisa?"]
neg=["Ketahanannya kurang lama di aku","Pengiriman agak lama","Stok sering habis","Harganya agak mahal buat aku","Wanginya terlalu kuat buatku"]
kw={"wangi":["Wangi","wangi"],"tahan lama":["tahan","Ketahanan"],"harga":["Harga","mahal","promo"],"packaging":["Packaging"],"event":["Yoga","Event"],"pengiriman":["Pengiriman","Kirim"],"stok":["Stok"],"budaya":["budaya","melati"],"produk":["Notes","travel size","Beli"]}
def keyw(t):
    for k,ws in kw.items():
        if any(w in t for w in ws): return k
    return "lainnya"
com=[]; cid=1
for r in df_posts.itertuples():
    for _ in range(min(r.comments,random.randint(2,5))):
        s=random.choices(["Positif","Netral","Negatif"],weights=[.7,.21,.09])[0]; t=random.choice({"Positif":pos,"Netral":neu,"Negatif":neg}[s])
        com.append({"comment_id":f"C{cid:05d}","post_id":r.post_id,"tanggal":r.tanggal+dt.timedelta(random.randint(0,2)),"platform":r.platform,"komentar":t,"sentimen":s,"keyword":keyw(t)}); cid+=1
df_com=pd.DataFrame(com); df_com=df_com[df_com.tanggal<=END]
aud=[]
for p in platforms:
    ages={"13-17":4,"18-20":38,"21-24":42,"25-34":13,"35+":3} if p!="YouTube" else {"13-17":3,"18-20":30,"21-24":40,"25-34":21,"35+":6}
    for a,v in ages.items(): aud.append({"platform":p,"dimensi":"Usia","kategori":a,"persen":v/100})
    for g,v in ({"Perempuan":82,"Laki-laki":18} if p!="YouTube" else {"Perempuan":74,"Laki-laki":26}).items(): aud.append({"platform":p,"dimensi":"Gender","kategori":g,"persen":v/100})
    for c,v in {"Depok":34,"Jakarta":31,"Bogor":9,"Bandung":8,"Tangerang":7,"Lainnya":11}.items(): aud.append({"platform":p,"dimensi":"Kota","kategori":c,"persen":v/100})
df_aud=pd.DataFrame(aud)
comp=[]
for b,scale in {"Kompetitor A":12,"Kompetitor B":6,"Kompetitor C":3}.items():
    for p in ["Instagram","TikTok"]:
        for w in weeks:
            for _ in range(3):
                d=w+dt.timedelta(random.randint(0,6))
                if d<START or d>END: continue
                fmt=random.choice(["Reels","Carousel","Foto"]) if p=="Instagram" else "Video"
                views=int(scale*1000*random.lognormvariate(1,.6))*(1 if p=="Instagram" else 2); likes=int(views*random.uniform(.03,.08))
                comp.append({"brand":b,"tanggal":d,"platform":p,"format":fmt,"topik":random.choice(["Review produk","Tutorial layering","Giveaway","Kolaborasi influencer","Promo","Lifestyle"]),
                  "views":views if fmt!="Foto" else None,"likes":likes,"comments":int(likes*random.uniform(.03,.08)),"shares":int(likes*random.uniform(.02,.06))})
import sys; sys.path.insert(0,"/home/claude/v3"); from apify_convert import conv
df_comp=conv("/home/claude/v3/apify_tiktok.csv").sort_values(["tanggal","jam"]); df_comp["tanggal"]=pd.to_datetime(df_comp["tanggal"]).dt.date
camp=[]
for d in days:
    for h in ["#tjempakayoga","#tjempakaUI","#tjempaka"]:
        if h=="#tjempaka": n=int(2*camp_boost(d)*random.uniform(.5,1.5))
        else: n=0 if d<EV_START-dt.timedelta(5) else int((14 if d==EVENT_DAY else 6 if EV_START<=d<=EV_END else 1.5 if d<=EV_END+dt.timedelta(21) else .4)*random.uniform(.5,1.5)*(1 if h=="#tjempakayoga" else .6))
        if n: camp.append({"tanggal":d,"hashtag":h,"jumlah_post_ugc":n,"estimasi_reach_ugc":n*random.randint(300,900)})
df_camp=pd.DataFrame(camp)
df_event=pd.DataFrame([{"event":"Yoga Brand Activation UI","tanggal":EVENT_DAY,"lokasi":"Universitas Indonesia, Depok","pendaftar":312,"hadir":241,"klik_link_bio":1873,"kode_promo_dipakai":96}])
df_target=pd.DataFrame([
 {"metrik":m,"platform":p,"target_bulanan":v} for p,vals in {
  "Semua":{"follower_baru":450,"reach":200000,"engagement_rate":0.05,"post":45},
  "Instagram":{"follower_baru":200,"reach":50000,"engagement_rate":0.045,"post":18},
  "TikTok":{"follower_baru":220,"reach":140000,"engagement_rate":0.05,"post":20},
  "YouTube":{"follower_baru":30,"reach":10000,"engagement_rate":0.035,"post":6}}.items() for m,v in vals.items()])
tables={"posts":df_posts,"daily_followers":df_daily,"comments":df_com,"audience":df_aud,"competitor":df_comp,"campaign_hashtag":df_camp,"event":df_event,"target":df_target}
# JSON for embedding
out={}
for k,v in tables.items():
    v=v.copy()
    for c in v.columns:
        if isinstance(v[c].iloc[0],dt.date): v[c]=v[c].map(lambda x:x.isoformat())
    if k=="posts": v=v.drop(columns=["hashtags"])
    if k=="comments": v=v.drop(columns=["komentar","comment_id","post_id"])
    v=v.astype(object).where(pd.notna(v),None)
    out[k]={"cols":list(v.columns),"rows":v.values.tolist()}
json.dump(out,open("/home/claude/v3/sample.json","w"),ensure_ascii=False,separators=(",",":"),default=lambda o:o.item() if hasattr(o,"item") else str(o))
# XLSX template
path="/home/claude/v3/Tjempaka_Data_Template.xlsx"
with pd.ExcelWriter(path,engine="openpyxl") as w:
    pd.DataFrame({"Tab":list(tables),"Isi":[
     "1 baris = 1 postingan. Wajib: tanggal, platform, likes. Disarankan: jam (HH:MM WIB), format, pillar, reach, views, comments, shares, saves, caption, link. pillar & fase_campaign boleh kosong (diisi otomatis).",
     "1 baris = 1 hari per platform. Wajib: tanggal, platform, followers (total saat itu), follower_baru. Opsional: unfollow.",
     "1 baris = 1 komentar. Wajib: tanggal, platform, sentimen (Positif/Netral/Negatif), keyword. Opsional: komentar, post_id.",
     "Demografi dari insight akun. Wajib: platform, dimensi (Usia/Gender/Kota), kategori, persen (desimal, 0.38 = 38%).",
     "Postingan kompetitor/kreator. Isi contoh = hasil Apify TikTok asli (25 video). Wajib: brand (akun), tanggal, platform, likes. Opsional: jam, views, comments, shares, saves, followers, topik (kata kunci), caption, mentions, hashtags, link, bahasa, negara. File CSV Apify bisa langsung di-upload tanpa diolah.",
     "UGC per hashtag per hari. Wajib: tanggal, hashtag, jumlah_post_ugc. Opsional: estimasi_reach_ugc.",
     "Ringkasan event. Kolom: event, tanggal, lokasi, pendaftar, hadir, klik_link_bio, kode_promo_dipakai.",
     "Target bulanan (untuk periode 30 hari). metrik: follower_baru / reach / engagement_rate / post. platform: Semua atau nama platform. engagement_rate pakai desimal (0.05 = 5%)."]}).to_excel(w,sheet_name="README",index=False)
    for k,v in tables.items(): v.to_excel(w,sheet_name=k,index=False)
wb=load_workbook(path)
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            c.font=Font(name="Arial",size=10,bold=c.row==1,color="FFFFFF" if c.row==1 else "000000")
            if c.row==1: c.fill=PatternFill("solid",fgColor="6B4226")
            if isinstance(c.value,(dt.date,dt.datetime)): c.number_format="yyyy-mm-dd"
            if ws.title=="audience" and c.column==4 and c.row>1: c.number_format="0%"
            if ws.title=="target" and c.column==3 and c.row>1 and isinstance(c.value,float) and c.value<1: c.number_format="0.0%"
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width=min(max(10,max(len(str(c.value or "")) for c in col)+2),70 if ws.title=="README" else 40)
    ws.freeze_panes="A2"
r=wb["README"]; r.append([]); r.append(["Catatan","Isi tab-tab ini adalah DATA DUMMY. Hapus barisnya dan ganti dengan data asli; jangan ubah nama tab dan nama kolom. Tanggal pakai format YYYY-MM-DD."])
r.append(["Engagement","engagement = likes + comments + shares + saves. ER = engagement / reach. Dihitung otomatis oleh dashboard."])
wb.save(path)
print({k:len(v) for k,v in tables.items()})
