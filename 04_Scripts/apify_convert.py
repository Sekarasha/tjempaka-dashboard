"""Konversi export Apify TikTok Scraper -> baris tab 'competitor' (logika sama dengan importer di dashboard)."""
import sys, pandas as pd, datetime as dt
def conv(path):
    d=pd.read_csv(path,dtype=str).fillna("")
    out=[]
    for _,r in d.iterrows():
        t=pd.Timestamp(r["createTimeISO"]).tz_convert("Asia/Jakarta") if r["createTimeISO"] else None
        tags=[r[c].lower() for c in d.columns if c.startswith("hashtags/") and c.endswith("/name") and r[c]]
        men=[]
        for i in range(10):
            v=r.get(f"detailedMentions/{i}/nickName","") or r.get(f"mentions/{i}","").lstrip("@")
            if v: men.append(v)
        n=lambda c: float(r[c]) if r.get(c,"") not in ("",None) else None
        out.append({"id":r["id"],"brand":r["authorMeta/name"],"tanggal":t.strftime("%Y-%m-%d") if t is not None else "","jam":t.strftime("%H:%M") if t is not None else "",
          "platform":"TikTok","format":"Slideshow" if r.get("isSlideshow")=="true" else "Video","topik":r.get("searchQuery") or r.get("searchHashtag/name") or r.get("input"),
          "caption":r["text"].strip(),"views":n("playCount"),"likes":n("diggCount"),"comments":n("commentCount"),"shares":n("shareCount"),"saves":n("collectCount"),
          "followers":n("authorMeta/fans"),"mentions":"|".join(men),"hashtags":" ".join("#"+x for x in tags),"link":r["webVideoUrl"],
          "bahasa":r.get("textLanguage",""),"negara":r.get("locationCreated",""),"durasi":n("videoMeta/duration")})
    return pd.DataFrame(out)
if __name__=="__main__":
    df=conv(sys.argv[1]); print(df[["brand","tanggal","jam","views","mentions"]].to_string())
