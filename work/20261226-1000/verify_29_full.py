import json, re, time, sys, html as H, os
from curl_cffi import requests as cr
W = "/workspace/subak-hotdeal/work/20261226-1000"
ids = [x.strip() for x in open(sys.argv[1]) if x.strip()]
s = cr.Session(impersonate='chrome110')
res = json.load(open(f'{W}/verify29full.json', encoding='utf-8')) if os.path.exists(f'{W}/verify29full.json') else {}
for pid in ids:
    try:
        r = s.get(f'https://www.29cm.co.kr/products/{pid}', timeout=40, headers={'Accept-Language': 'ko-KR,ko;q=0.9'})
        h = r.text; open(f'{W}/pages/c29full_{pid}.html', 'w', encoding='utf-8').write(h)
    except Exception as e:
        print(pid, 'ERR', e, flush=True); continue
    row = {'status': r.status_code, 'len': len(h)}
    m = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    try:
        d = json.loads(m.group(1)) if m else {}
    except Exception:
        d = {}
    off = d.get('offers', {}) or {}
    row['name'] = d.get('name'); row['brand'] = (d.get('brand') or {}).get('name'); row['desc'] = d.get('description')
    row['price'] = off.get('price'); row['avail'] = (off.get('availability') or '').split('/')[-1]
    img = d.get('image'); row['image'] = img[0]['contentUrl'] if isinstance(img, list) and img and isinstance(img[0], dict) else (img[0] if isinstance(img, list) and img else img)
    sd = off.get('shippingDetails') or {}
    row['shipRate'] = (sd.get('shippingRate') or {}).get('value')
    ar = d.get('aggregateRating') or {}
    row['rating'] = ar.get('ratingValue'); row['reviews'] = ar.get('reviewCount')
    u = h.replace('\\\\"', '"').replace('\\"', '"')
    for key, pat in [('sellPrice', r'"sellPrice":(\d+)'), ('consumerPrice', r'"consumerPrice":(\d+)'), ('discountRate', r'"discountRate":(\d+)')]:
        m = re.search(pat, u); row[key] = int(m.group(1)) if m else None
    for key, pat in [('totalDiscountedItemPrice', r'"totalDiscountedItemPrice":(\d+)'), ('totalDiscountedRate', r'"totalDiscountedRate":(\d+)'), ('visPrice', r'"finalPrice":(\d+)')]:
        m = re.search(pat, u); row[key] = int(m.group(1)) if m else None
    row['onStock'] = len(re.findall(r'"optionStatusTypeName":"ON_STOCK"', u)); row['soldOutOpt'] = len(re.findall(r'"optionStatusTypeName":"SOLD_OUT"', u))
    row['optOther'] = sorted(set(re.findall(r'"optionStatusTypeName":"([A-Z_]+)"', u)))
    m = re.search(r'"couponType":"([A-Z_]+)"', u); row['couponType'] = m.group(1) if m else None
    m = re.search(r'<meta property="og:image" content="([^"]+)"', h); row['ogimg'] = H.unescape(m.group(1)) if m else None
    txt = re.sub(r'<[^>]+>', ' ', h); txt = H.unescape(re.sub(r'\s+', ' ', txt))
    row['shipTexts'] = list(dict.fromkeys(re.findall(r'[\d,]+원 \([^)]{0,30}무료배송\)|[\d,]+원 이상 [^,]{0,10}무료배송|무료배송', txt)))[:4]
    row['soldword'] = ('품절' in txt)
    res[pid] = row
    print(pid, 'http', row['status'], 'price', row['sellPrice'], row.get('totalDiscountedItemPrice'), 'was', row['consumerPrice'], 'disc', row['discountRate'], row.get('totalDiscountedRate'), 'avail', row['avail'], 'stock', row['onStock'], 'soldopt', row['soldOutOpt'], row['optOther'], 'rev', row['reviews'], row['rating'], 'ship', row['shipRate'], 'soldword', row['soldword'], '|', (row['name'] or '')[:44], flush=True)
    time.sleep(0.4)
json.dump(res, open(f'{W}/verify29full.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
