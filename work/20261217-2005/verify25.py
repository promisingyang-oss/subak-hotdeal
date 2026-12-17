#!/usr/bin/env python3
"""2026-12-17 20시 회차: checked 가장 오래된 25건(16:10 구간) 실제 페이지 확인.
오늘의집=내부 JSON(sellingPrice/regularPrice/isSoldOut), 29CM=화면 표시 가격 요소, G마켓=브라우저 DOM(gm.json).
"""
import json, re, sys, time, os

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261217-2005"
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by_id = {x["id"]: x for x in d["deals"]}
from curl_cffi import requests as cr


def get(url, imp="chrome124"):
    try:
        r = cr.get(url, impersonate=imp, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        return r.status_code, r.text
    except Exception as e:
        return 0, "ERR " + str(e)


out_path = W + "/verify25.json"
out = json.load(open(out_path, encoding="utf-8")) if os.path.exists(out_path) else []
done = {r["id"] for r in out}

for i in sys.argv[1:]:
    if i in done:
        continue
    x = by_id[i]
    url = x["url"]
    st, html = get(url)
    rec = {"id": i, "source": x["source"], "cat": x["cat"], "url": url, "status": st,
           "old": {"price": x["price"], "was": x.get("was"), "disc": x.get("disc")}}
    if st != 200:
        rec["error"] = "http %s len %s" % (st, len(html))
        out.append(rec); print(json.dumps(rec, ensure_ascii=False)); time.sleep(0.7); continue
    open(W + "/pages/%s.html" % i, "w", encoding="utf-8").write(html)
    if "ohou.se" in url:
        for k in ("sellingPrice", "regularPrice", "isSoldOut", "isBuyable", "reviewCount", "ratingScore", "isDisplay", "isSellable"):
            m = re.search(r'"%s":\s*("?[^,"}]+"?)' % k, html)
            rec[k] = m.group(1) if m else None
        m = re.search(r'"strikethroughPrice":(\d+)', html)
        rec["strike"] = m.group(1) if m else None
    elif "29cm" in url:
        # 29CM: 화면 표시 가격 요소 기준. JSON-LD는 참고만.
        # Vue/Next 상태의 sale/consumer price 후보
        for k in ("salePrice", "consumerPrice", "normalPrice", "finalPrice", "discountRate", "soldOut", "isSoldOut", "stock", "sellable"):
            mm = re.findall(r'"%s":\s*("?[^,"}]+"?)' % k, html)
            if mm:
                rec[k] = mm[:3]
        # 화면 표시: 본문 텍스트의 "n,nnn원" 순서
        body = html
        m = re.search(r'<meta property="og:title" content="([^"]*)"', html)
        rec["og_title"] = m.group(1) if m else None
        m = re.search(r'<meta property="product:price:amount" content="([^"]*)"', html)
        rec["og_price"] = m.group(1) if m else None
        rec["won_all"] = re.findall(r'([\d,]{3,})\s*원', html)[:8]
        rec["soldout_word"] = ("품절" in html)
    else:
        rec["len"] = len(html)
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        rec["title"] = m.group(1).strip()[:100] if m else None
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(0.7)

json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total recs", len(out))
