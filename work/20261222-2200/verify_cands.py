# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, json, time, os, sys, io
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261222-2200"
s = cr.Session(impersonate='chrome124')
ids = sys.argv[1:]
outfile = W + '/probe/verify_cands.json'
res = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}

for gid in ids:
    url = 'https://store.ohou.se/goods/' + gid
    try:
        r = s.get(url, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        h = r.text
        open(W + '/pages/cand_%s.html' % gid, 'w', encoding='utf-8').write(h)
        i = h.find('"id":%s,"type":"Production"' % gid)
        row = {'status': r.status_code, 'len': len(h)}
        if i > 0:
            seg = h[i:i+9000]
            def f(k, typ=str):
                m = re.search(r'"%s":("?[^,}"]*"?)' % k, seg)
                if not m: return None
                v = m.group(1).strip('"')
                if typ is int:
                    try: return int(float(v))
                    except: return None
                if typ is bool: return v == 'true'
                return v
            row['name'] = f('name')
            m = re.search(r'"brand":\{"id":\d+,"name":"([^"]+)"', seg); row['brand'] = m.group(1) if m else None
            row['price'] = f('sellingPrice', int); row['was'] = f('originalPrice', int)
            row['regularPrice'] = f('regularPrice', int)
            row['reviewAvg'] = f('reviewAvg'); row['reviewCount'] = f('reviewCount', int)
            row['scrapCount'] = f('scrapCount', int)
            row['isSoldOut'] = f('isSoldOut', bool); row['isBuyable'] = f('isBuyable', bool); row['isSelling'] = f('isSelling', bool)
            row['isFreeDelivery'] = f('isFreeDelivery', bool); row['isDepartureToday'] = f('isDepartureToday', bool)
            m = re.search(r'"deliveryStartAt":\{"template":\{"text":"([^"]+)","values":\["([^"]*)"\]', seg)
            row['depText'] = m.group(1).replace('%s', m.group(2)) if m else None
            m = re.search(r'"deliveryExpectation":\{"primary":\{"percentage":(\d+),"dateString":"([^"]+)"\}', seg)
            if m: row['expPct'] = int(m.group(1)); row['expDate'] = m.group(2)
            m = re.search(r'"categories":\[(.*?)\]', seg); row['categories'] = re.findall(r'"title":"([^"]+)"', m.group(1)) if m else []
            og = re.search(r'<meta property="og:image" content="([^"]+)"', h); row['og_image'] = og.group(1).replace('&amp;','&') if og else None
            m = re.search(r'<meta name="description" content="([^"]+)"', h); row['desc'] = m.group(1)[:300] if m else None
            m = re.search(r'<title>([^<]*)</title>', h); row['title'] = m.group(1).replace(' | 오늘의집', '') if m else None
            row['soldout_word'] = ('품절' in h)
            if row.get('price') and row.get('was'):
                row['disc'] = int((row['was'] - row['price']) / row['was'] * 100)
            # image check
            ogimg = row.get('og_image')
            if ogimg:
                try:
                    ir = s.get(ogimg, timeout=30, headers={"User-Agent": UA})
                    im = Image.open(io.BytesIO(ir.content))
                    row['img_status'] = ir.status_code; row['img_size'] = list(im.size); row['img_bytes'] = len(ir.content)
                except Exception as e:
                    row['img_err'] = str(e)[:80]
        res[gid] = row
        print(gid, row.get('status'), row.get('price'), row.get('was'), row.get('disc'), 'sold', row.get('isSoldOut'), 'buy', row.get('isBuyable'), 'free', row.get('isFreeDelivery'), 'rev', row.get('reviewCount'), row.get('reviewAvg'), 'img', row.get('img_status'), row.get('img_size'), '|', row.get('brand'), '|', (row.get('name') or '')[:50], flush=True)
    except Exception as e:
        print(gid, 'ERR', str(e)[:100], flush=True)
    json.dump(res, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(0.4)
print('done')
