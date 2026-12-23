# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, json, time, os

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261223-2200"
s = cr.Session(impersonate='chrome124')

D = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
tids = set(json.load(open(W + '/targets_ohou.json')))
gids = []
for x in D['deals']:
    if x['id'] in tids:
        gids.append(x['url'].split('/goods/')[1].split('?')[0])

outfile = W + '/verify_ohou.json'
res = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}

for gid in gids:
    if gid in res and res[gid].get('price'):
        continue
    url = 'https://store.ohou.se/goods/' + gid
    try:
        r = s.get(url, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        h = r.text
        open(W + '/pages/ohou_%s.html' % gid, 'w', encoding='utf-8').write(h)
        i = h.find('"id":%s,"type":"Production"' % gid)
        row = {'status': r.status_code, 'len': len(h)}
        if i > 0:
            seg = h[i:i + 12000]
            def f(k, typ=str):
                m = re.search(r'"%s":(\"?[^,}\"]*\"?)' % k, seg)
                if not m: return None
                v = m.group(1).strip('"')
                if typ is int:
                    try: return int(float(v))
                    except: return None
                if typ is bool:
                    return v == 'true'
                return v
            row['name'] = f('name')
            m = re.search(r'"brand":\{"id":\d+,"name":"([^"]+)"', seg)
            row['brand'] = m.group(1) if m else None
            row['price'] = f('sellingPrice', int)
            row['was'] = f('originalPrice', int)
            row['reviewAvg'] = f('reviewAvg')
            row['reviewCount'] = f('reviewCount', int)
            row['scrapCount'] = f('scrapCount', int)
            row['isSoldOut'] = f('isSoldOut', bool)
            row['isBuyable'] = f('isBuyable', bool)
            row['isSelling'] = f('isSelling', bool)
            mgs = re.search(r'"goodsStatus":"([^"]+)"', seg)
            row['goodsStatus'] = mgs.group(1) if mgs else None
            row['isFreeDelivery'] = f('isFreeDelivery', bool)
            row['isDepartureToday'] = f('isDepartureToday', bool)
            m = re.search(r'"deliveryStartAt":\{"template":\{"text":"([^"]+)","values":\["([^"]*)"\]', seg)
            row['depText'] = m.group(1).replace('%s', m.group(2)) if m else None
            m = re.search(r'"deliveryExpectation":\{"primary":\{"percentage":(\d+),"dateString":"([^"]+)"\}', seg)
            if m: row['expPct'] = int(m.group(1)); row['expDate'] = m.group(2)
            m = re.search(r'"deliveryExpectationDate":"([^"]+)"', seg)
            row['expDateFull'] = m.group(1) if m else None
            m = re.search(r'"originalImageUrl":"([^"]+)"', seg)
            row['image'] = m.group(1) if m else None
            m = re.search(r'"categories":\[(.*?)\]', seg)
            row['categories'] = re.findall(r'"title":"([^"]+)"', m.group(1)) if m else []
            m = re.search(r'"interestFree":\{"month":(\d+)', seg)
            row['interestFree'] = int(m.group(1)) if m else None
            m = re.search(r'"benefits":\{"point":\{"value":(\d+)', seg)
            row['point'] = int(m.group(1)) if m else None
            row['soldout_word'] = ('품절' in h)
            m = re.search(r'제주[^<"]{0,40}?(?:원|추가)', h)
            row['jeju_note'] = m.group(0) if m else None
            m = re.search(r'"deliveryFee":\{"value":(\d+)', seg)
            row['delivFee'] = int(m.group(1)) if m else None
            if row.get('price') and row.get('was'):
                row['disc'] = int((row['was'] - row['price']) / row['was'] * 100)
            opts = re.findall(r'"name":"([^"]{1,40})","(?:stock|price)', seg)
            row['opts_sample'] = opts[:6]
            m = re.search(r'<meta property="og:image" content="([^"]+)"', h)
            row['ogimg'] = m.group(1) if m else None
        res[gid] = row
        print(gid, row.get('status'), row.get('price'), row.get('was'), row.get('disc'), 'sold', row.get('isSoldOut'), 'buy', row.get('isBuyable'), 'free', row.get('isFreeDelivery'), 'rev', row.get('reviewCount'), '|', (row.get('name') or '')[:42], '|', ','.join(row.get('categories', [])[:4]), flush=True)
    except Exception as e:
        print(gid, 'ERR', str(e)[:100], flush=True)
        res.setdefault(gid, {})['err'] = str(e)[:100]
    json.dump(res, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(0.35)
print('done', len(res))
