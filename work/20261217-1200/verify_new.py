#!/usr/bin/env python3
"""오늘의집 신규 후보 검증: 가격/할인/배송/품절 + 대표 이미지 픽셀."""
import json, re, sys, io
from curl_cffi import requests as cr
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
out = []
for gid in sys.argv[1:]:
    u = f"https://store.ohou.se/goods/{gid}"
    try:
        r = cr.get(u, impersonate="chrome124", timeout=40, headers={"User-Agent": UA})
    except Exception as e:
        print(gid, "ERR", e); continue
    h = r.text
    rec = {"id": gid, "status": r.status_code}
    m = re.search(r'"name":"([^"]{5,120})"', h)
    rec["name"] = m.group(1) if m else None
    for k in ("sellingPrice", "originalPrice", "isSoldOut", "isBuyable", "reviewCount", "isFreeDelivery"):
        mm = re.search(r'"%s":\s*("?[^,"}]+"?)' % k, h)
        rec[k] = mm.group(1).strip('"') if mm else None
    mm = re.search(r'"discountRate":(\d+)', h)
    rec["discountRate"] = mm.group(1) if mm else None
    mm = re.search(r'<meta name="description" content="([^"]{0,200})"', h)
    rec["desc"] = mm.group(1) if mm else None
    mm = re.search(r'"originalImageUrl":"([^"]+)"', h)
    img = mm.group(1) if mm else None
    rec["image"] = img
    if img:
        try:
            ir = cr.get(img, impersonate="chrome124", timeout=40, headers={"User-Agent": UA})
            rec["img_status"] = ir.status_code
            im = Image.open(io.BytesIO(ir.content))
            rec["img_size"] = im.size
        except Exception as e:
            rec["img_err"] = str(e)
            # 1200 사이즈 시도
            try:
                ir = cr.get(img + "?w=1200", impersonate="chrome124", timeout=40, headers={"User-Agent": UA})
                im = Image.open(io.BytesIO(ir.content))
                rec["img2"] = img + "?w=1200"; rec["img2_status"] = ir.status_code; rec["img2_size"] = im.size
            except Exception as e2:
                rec["img2_err"] = str(e2)
    out.append(rec)
    print(json.dumps(rec, ensure_ascii=False))
json.dump(out, open("/workspace/subak-hotdeal/work/20261217-1200/new_candidates.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
