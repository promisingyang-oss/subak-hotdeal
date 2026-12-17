#!/usr/bin/env python3
"""2026-12-17 15시 회차: checked 가장 오래된 25건 실제 페이지 확인."""
import json, re, sys, time

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
TARGET_IDS = sys.argv[1:]
W = "/workspace/subak-hotdeal/work/20261217-1500"
d = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by_id = {x["id"]: x for x in d["deals"]}

from curl_cffi import requests as cr

def get(url, imp="chrome124"):
    try:
        r = cr.get(url, impersonate=imp, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        return r.status_code, r.text
    except Exception as e:
        return 0, "ERR " + str(e)

def ldjson(html):
    m = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception:
        return None

out = []
for i in TARGET_IDS:
    x = by_id[i]
    url = x["url"]
    st, html = get(url)
    rec = {"id": i, "source": x["source"], "cat": x["cat"], "url": url, "status": st,
           "old": {"price": x["price"], "was": x.get("was"), "disc": x.get("disc")}}
    if st != 200:
        rec["error"] = "http %s len %s" % (st, len(html))
        out.append(rec)
        print(json.dumps(rec, ensure_ascii=False))
        continue
    open(W + "/pages/%s.html" % i, "w", encoding="utf-8").write(html)
    if "ohou.se" in url:
        ld = ldjson(html)
        if ld:
            off = ld.get("offers") or {}
            if isinstance(off, list):
                off = off[0]
            rec["name"] = ld.get("name")
            rec["ld_price"] = off.get("price")
            rec["avail"] = (off.get("availability") or "").split("/")[-1]
        for k in ("sellingPrice", "regularPrice", "isSoldOut", "isBuyable", "reviewCount", "isDisplay", "isSellable"):
            m = re.search(r'"%s":\s*("?[^,"}]+"?)' % k, html)
            rec[k] = m.group(1) if m else None
        m = re.search(r'"strikethroughPrice":(\d+)', html)
        rec["strike"] = m.group(1) if m else None
        m = re.search(r'"ratingScore":([\d.]+)', html)
        rec["rating"] = m.group(1) if m else None
    elif "29cm" in url:
        ld = ldjson(html)
        if ld:
            off = ld.get("offers") or {}
            if isinstance(off, list):
                off = off[0]
            rec["name"] = ld.get("name")
            rec["ld_price"] = off.get("price")
            rec["avail"] = (off.get("availability") or "").split("/")[-1]
            img = ld.get("image")
            if isinstance(img, list) and img:
                img = img[0].get("contentUrl") if isinstance(img[0], dict) else img[0]
            rec["img"] = img
        origs = re.findall(r'"(?:consumerPrice|normalPrice|listPrice|originalPrice)":(\d+)', html)
        rec["orig"] = origs[:3]
        # 29CM 화면 표시 가격(요소)
        for pat, key in [(r'class="[^"]*pdp_price[^"]*"[^>]*>\s*([\d,]+)\s*원', "ui_price"),
                         (r'([\d,]+)\s*원</span>', "won_span")]:
            mm = re.findall(pat, html)
            if mm:
                rec[key] = mm[:3]
        rec["soldout_word"] = ("품절" in html)
    else:
        # G마켓
        rec["len"] = len(html)
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        rec["title"] = m.group(1).strip()[:100] if m else None
        for pat, key in [(r'"price":\s*"?(\d+)', "price_json"),
                         (r'"salePrice":\s*"?(\d+)', "sale_json"),
                         (r'"normalPrice":\s*"?(\d+)', "normal_json"),
                         (r'id="price_display"[^>]*>([\d,]+)', "price_display")]:
            mm = re.findall(pat, html)
            if mm:
                rec[key] = mm[:3]
        rec["soldout_word"] = ("품절" in html)
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
    time.sleep(0.8)

json.dump(out, open(W + "/verify25.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
