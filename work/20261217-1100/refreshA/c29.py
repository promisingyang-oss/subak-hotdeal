import re,json,subprocess,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
ids=sys.argv[1:]
out=[]
for i in ids:
    url=f"https://www.29cm.co.kr/products/{i}"
    r=subprocess.run(["curl","-sSL","-m","30","-A",UA,url],capture_output=True,text=True)
    h=r.stdout
    m=re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S)
    if not m:
        out.append({"id":i,"error":"no ldjson","len":len(h)}); continue
    d=json.loads(m.group(1))
    off=d.get("offers",{})
    img=d.get("image")
    img=img[0]["contentUrl"] if isinstance(img,list) and img else img
    # find original price in page json
    origs=re.findall(r'"(?:consumerPrice|normalPrice|listPrice|originalPrice)":(\d+)',h)
    # visible discount text
    disc=re.findall(r'(\d+)%',h)[:5]
    out.append({"id":i,"name":d.get("name"),"brand":(d.get("brand") or {}).get("name"),
                "price":off.get("price"),"avail":(off.get("availability") or "").split("/")[-1],
                "img":img,"orig":origs[:3],"disc":disc,"len":len(h)})
print(json.dumps(out,ensure_ascii=False,indent=1))
