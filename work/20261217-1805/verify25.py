#!/usr/bin/env python3
"""2026-12-17 18시 회차: checked 가장 오래된 25건(14:09 구간) 실제 페이지 확인."""
import json, re, sys, time
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261217-1805"
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by_id = {x["id"]: x for x in d["deals"]}
from curl_cffi import requests as cr

def get(url, imp="chrome124"):
    try:
        r = cr.get(url, impersonate=imp, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        return r.status_code, r.text
    except Exception as e:
        return 0, "ERR " + str(e)

out = []
for i in sys.argv[1:]:
    x = by_id[i]
    url = x["url"]
    st, html = get(url)
    rec = {"id": i, "source": x["source"], "cat": x["cat"], "url": url, "status": st,
           "old": {"price": x["price"], "was": x.get("was"), "disc": x.get("disc")}, "cond": x.get("condition")}
    if st != 200:
        rec["error"] = "http %s len %s" % (st, len(html))
        out.append(rec); print(json.dumps(rec, ensure_ascii=False)); continue
    open(W + "/pages/%s.html" % i, "w", encoding="utf-8").write(html)
    for k in ("sellingPrice", "regularPrice", "isSoldOut", "isBuyable", "reviewCount", "ratingScore", "isDisplay", "isSellable"):
        m = re.search(r'"%s":\s*("?[^,"}]+"?)' % k, html)
        rec[k] = m.group(1) if m else None
    m = re.search(r'"strikethroughPrice":(\d+)', html)
    rec["strike"] = m.group(1) if m else None
    m = re.search(r'<title>(.*?)</title>', html, re.S)
    rec["title"] = m.group(1).strip()[:100] if m else None
    m = re.search(r'지금 주문시 ([^",]+)', html)
    rec["dep"] = m.group(1)[:40] if m else None
    m = re.search(r'"isDepartureToday":(true|false)', html)
    rec["today"] = m.group(1) if m else None
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(0.7)
json.dump(out, open(W + "/verify25.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
