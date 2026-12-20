# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, json, time, os, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261220-1100"
s = cr.Session(impersonate='chrome124')

ids = """3217301 3449050 3370623 3787703 3791396 3951517 3755348 2427580 3790219 3294875 4185458 4008857 4230073 3876015 3502016 3399548 3204394 3718908
4102046 4101884 3453312 3869109 3873354 2477482 3987594 3739448 3897684 4041878 4171877 3930112 4102017 1566714 4071512 3317147 3433226 2841746 3930101
2950065 3967622 3933372 4018472 3937760 4090111 3118353 3980121 4097232 4199800 4249515
4041706 4228283 4227548 3505717 3476580 3477564 3505753 4278424 3516852 3479454 1981440 4227547
2067772 4055976 3947100 4014953 1674960 2247011 1708417 2581153 1827083 3527255 3444887 4230087 3923921 2062122""".split()

outfile = W + '/probe/verify_cands.json'
res = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}

def getint(pat, h, default=None):
    m = re.search(pat, h)
    return int(m.group(1)) if m else default

for gid in ids:
    if gid in res and res[gid].get('status') == 200 and res[gid].get('price'):
        continue
    url = 'https://store.ohou.se/goods/' + gid
    try:
        r = s.get(url, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        h = r.text
        i = h.find('"id":%s,"type":"Production"' % gid)
        row = {'status': r.status_code, 'len': len(h)}
        if i > 0:
            seg = h[i:i+9000]
            def f(k, typ=str):
                m = re.search(r'"%s":("?[^,}"]*"?)' % k, seg)
                if not m:
                    return None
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
            row['isFreeDelivery'] = f('isFreeDelivery', bool)
            row['isDepartureToday'] = f('isDepartureToday', bool)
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
            # delivery fee text: find keywords in page
            row['free_delivery_word'] = ('무료배송' in h)
            row['soldout_word'] = ('품절' in h)
            row['today_departure_word'] = ('오늘출발' in h)
            # some delivery fee phrase
            m = re.search(r'제주[^<"]{0,40}?(?:원|추가)', h)
            row['jeju_note'] = m.group(0) if m else None
            m = re.search(r'<title>([^<]*)</title>', h)
            row['title'] = m.group(1).replace(' | 오늘의집', '') if m else None
            if row.get('price') and row.get('was'):
                row['disc'] = int((row['was'] - row['price']) / row['was'] * 100)
        res[gid] = row
        print(gid, row.get('status'), row.get('price'), row.get('was'), row.get('disc'), 'sold', row.get('isSoldOut'), 'buy', row.get('isBuyable'), 'free', row.get('isFreeDelivery'), 'rev', row.get('reviewCount'), '|', (row.get('name') or '')[:45], flush=True)
    except Exception as e:
        print(gid, 'ERR', str(e)[:100], flush=True)
        res.setdefault(gid, {})['err'] = str(e)[:100]
    json.dump(res, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(0.35)
print('done', len(res))
