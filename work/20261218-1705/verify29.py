#!/usr/bin/env python3
"""29CM: 여러 impersonation으로 200 받아 화면 표시 요소(id=pdp_product_price, line-through)에서 판매가/정가 확인."""
import json, re, sys, time
from curl_cffi import requests as cr

W = "/workspace/subak-hotdeal/work/20261218-1705"
D = json.load(open("/workspace/subak-hotdeal/deals.json", encoding="utf-8"))
by_id = {x["id"]: x for x in D["deals"]}
imp = ["chrome110", "safari184", "chrome133a", "chrome120", "chrome131", "chrome99", "safari170"]

rows = []
for i in sys.argv[1:]:
    x = by_id[i]
    u = x["url"]
    rec = {"id": i, "url": u, "old": {"price": x["price"], "was": x.get("was"), "disc": x.get("disc")}}
    ok = False
    for im in imp:
        try:
            r = cr.get(u, impersonate=im, timeout=40, allow_redirects=True,
                       headers={"Accept-Language": "ko-KR,ko;q=0.9"})
            if r.status_code == 200 and len(r.text) > 20000:
                html = r.text
                open(W + "/pages/%s.html" % i, "w", encoding="utf-8").write(html)
                rec["imp"] = im
                rec["len"] = len(html)
                m = re.search(r'id="pdp_product_price"[^>]*>(.*?)</', html, re.S)
                if m:
                    rec["price_raw"] = re.sub(r"<[^>]+>", "", m.group(1)).strip()[:40]
                m = re.search(r'id="pdp_product_price"(.{0,600}?)</div>\s*</div>', html, re.S)
                if m:
                    blk = re.sub(r"<[^>]+>", " ", m.group(1))
                    rec["price_block"] = re.sub(r"\s+", " ", blk).strip()[:200]
                rec["strike"] = [re.sub(r"\s+", "", s) for s in re.findall(r'<[^>]*line-through[^>]*>(.*?)</', html, re.S)][:4]
                rec["soldout"] = ("품절" in html)
                ctx = []
                for mm in re.finditer("품절", html):
                    ctx.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html[max(0, mm.start()-90):mm.start()+40]))[:130])
                rec["soldout_ctx"] = ctx[:2]
                ok = True
                break
            else:
                rec.setdefault("tries", []).append((im, r.status_code, len(r.text)))
        except Exception as e:
            rec.setdefault("tries", []).append((im, "ERR", str(e)[:60]))
        time.sleep(0.6)
    if not ok:
        rec["error"] = "no 200"
    rows.append(rec)
    print(json.dumps({k: rec.get(k) for k in ("id", "imp", "price_raw", "strike", "soldout")}, ensure_ascii=False), flush=True)
    time.sleep(0.4)

json.dump(rows, open(W + "/verify29.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
