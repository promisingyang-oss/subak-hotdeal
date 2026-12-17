#!/usr/bin/env python3
"""17시 회차 추가: 오늘출발 문구가 남은 오늘의집 카드의 현재 출발 표기를 확인(checked는 건드리지 않음)."""
import json, re, sys, time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261217-1705"
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by = {x["id"]: x for x in d["deals"]}
from curl_cffi import requests as cr

out = []
for i in sys.argv[1:]:
    x = by[i]
    try:
        r = cr.get(x["url"], impersonate="chrome124", timeout=40,
                   headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        st, h = r.status_code, r.text
    except Exception as e:
        st, h = 0, str(e)
    rec = {"id": i, "status": st, "cond": x["condition"]}
    if st == 200:
        open(W + "/pages/dep_%s.html" % i, "w", encoding="utf-8").write(h)
        m = re.search(r'지금 주문시 %s",\s*"values":\["([^"]+)"\]', h)
        rec["dep"] = m.group(1) if m else None
        m = re.search(r'"isDepartureToday":(true|false)', h)
        rec["today"] = m.group(1) if m else None
        rec["price"] = (re.search(r'"sellingPrice":(\d+)', h) or [None, None])[1]
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(0.6)
json.dump(out, open(W + "/verify_dep.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
