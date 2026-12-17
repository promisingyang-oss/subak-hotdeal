import json,re,sys,time
from curl_cffi import requests as cr
W="/workspace/subak-hotdeal/work/20261217-1600"
d=json.load(open("/workspace/subak-hotdeal/deals.json",encoding="utf-8"))
by={x["id"]:x for x in d["deals"]}
IMPS=["chrome110","safari184","chrome133a","safari170"]
out=[]
for i in sys.argv[1:]:
    x=by[i]; url=x["url"]; rec={"id":i,"url":url,"old":{"price":x["price"],"was":x.get("was")}}
    got=None
    for imp in IMPS:
        try:
            r=cr.get(url,impersonate=imp,timeout=35,headers={"Accept-Language":"ko-KR,ko;q=0.9"})
        except Exception as e:
            rec.setdefault("errs",[]).append(f"{imp} ERR {str(e)[:40]}"); continue
        rec.setdefault("codes",[]).append(f"{imp}:{r.status_code}")
        if r.status_code==200 and len(r.text)>50000:
            got=r.text; rec["imp"]=imp; break
        time.sleep(0.5)
    if not got:
        rec["error"]="blocked"; out.append(rec); print(json.dumps(rec,ensure_ascii=False)); continue
    h=got; open(f"{W}/pages/{i}.html","w",encoding="utf-8").write(h)
    m=re.search(r'id="pdp_product_price"[^>]*>([\d,]+)',h)
    rec["price"]=int(m.group(1).replace(",","")) if m else None
    m=re.search(r'line-through[^>]*>([\d,]+)원',h)
    rec["was"]=int(m.group(1).replace(",","")) if m else None
    rec["soldout"] = ("품절" in h) or ("판매가 종료" in h) or ("판매종료" in h)
    m=re.search(r'<title>(.*?)</title>',h,re.S); rec["title"]=m.group(1).strip()[:80] if m else None
    m=re.search(r'<meta property="og:image" content="([^"]+)"',h); rec["img"]=m.group(1) if m else None
    out.append(rec); print(json.dumps(rec,ensure_ascii=False)); time.sleep(0.7)
json.dump(out,open(W+"/verify29.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
