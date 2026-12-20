# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, json, time, os, lxml.html

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261220-1100"
os.makedirs(W + '/probe/goods', exist_ok=True)
s = cr.Session(impersonate='chrome124')
final = json.load(open(W + '/probe/final_ids.json', encoding='utf-8'))
ids = [g for c in final.values() for g in c]
outfile = W + '/probe/final_details.json'
out = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}

for gid in ids:
    if gid in out and out[gid].get('ok'):
        continue
    url = 'https://store.ohou.se/goods/' + gid
    r = s.get(url, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
    h = r.text
    open(W + '/probe/goods/%s.html' % gid, 'w', encoding='utf-8').write(h)
    row = {'ok': r.status_code == 200, 'status': r.status_code, 'len': len(h)}
    i = h.find('"id":%s,"type":"Production"' % gid)
    row['has_main'] = i > 0
    if i > 0:
        seg = h[i:i + 12000]
        def fs(k):
            m = re.search(r'"%s":"([^"]*)"' % k, seg)
            return m.group(1) if m else None
        def fi(k):
            m = re.search(r'"%s":(-?\d+)' % k, seg)
            return int(m.group(1)) if m else None
        def fb(k):
            m = re.search(r'"%s":(true|false)' % k, seg)
            return (m.group(1) == 'true') if m else None
        row['name'] = fs('name')
        m = re.search(r'"brand":\{"id":\d+,"name":"([^"]+)"', seg)
        row['brand'] = m.group(1) if m else None
        row['price'] = fi('sellingPrice')
        row['was'] = fi('originalPrice')
        row['reviewAvg'] = fi('reviewAvg')
        row['reviewCount'] = fi('reviewCount')
        row['isSoldOut'] = fb('isSoldOut')
        row['isBuyable'] = fb('isBuyable')
        row['isSelling'] = fb('isSelling')
        row['isFreeDelivery'] = fb('isFreeDelivery')
        row['isDepartureToday'] = fb('isDepartureToday')
        row['goodsStatus'] = fs('goodsStatus')
        m = re.search(r'"deliveryStartAt":\{"template":\{"text":"([^"]+)","values":\["([^"]*)"\]', seg)
        row['depText'] = m.group(1).replace('%s', m.group(2)) if m else None
        m = re.search(r'"deliveryExpectation":\{"primary":\{"percentage":(\d+),"dateString":"([^"]+)"\}', seg)
        if m:
            row['expPct'] = int(m.group(1)); row['expDate'] = m.group(2)
        m = re.search(r'"deliveryExpectation":\{.*?"all":\[(.*?)\]', seg)
        if m:
            row['expAll'] = re.findall(r'"percentage":(\d+),"dateString":"([^"]+)"', m.group(1))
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
        if row['price'] and row['was']:
            row['disc'] = int((row['was'] - row['price']) / row['was'] * 100)
    # JSON-LD shipping
    m = re.search(r'"shippingRate":\{"@type":"MonetaryAmount","currency":"KRW","minValue":(\d+),"maxValue":(\d+)\}', h)
    if m:
        row['shipMin'] = int(m.group(1)); row['shipMax'] = int(m.group(2))
    # visible text
    try:
        root = lxml.html.fromstring(h)
        for el in root.xpath('//script|//style'):
            el.drop_tree()
        txt = ' '.join(x.strip() for x in root.text_content().split() if x.strip())
    except Exception:
        txt = ''
    row['textlen'] = len(txt)
    # snippet lines containing shipping/delivery/options/weight
    kws = ['배송비', '배송', '도착', '출발', '제주', '도서산간', '개입', '중량', '용량', '구성', '옵션', '1팩', '1봉', '1개당', '교환']
    sents = re.split(r'(?<=[.!?])\s+|\|', txt)
    hits = []
    for sn in sents:
        if any(k in sn for k in kws) and len(sn) < 220:
            if sn not in hits:
                hits.append(sn)
    row['hits'] = hits[:40]
    out[gid] = row
    print(gid, 'ok' if row['ok'] else 'BAD', row.get('name'), '| ship', row.get('shipMin'), row.get('shipMax'), '| hits', len(hits), flush=True)
    json.dump(out, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(0.35)
print('done', len(out))
