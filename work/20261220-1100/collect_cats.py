# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261220-1100"
s = cr.Session(impersonate='chrome124')

cats = ['31170000', '31170001', '31170002', '31170003', '31170004', '31170005', '31170006', '31170007', '31170008',
        '31200000', '31200004', '31200005', '31210000', '31210001', '31210002', '31210003',
        '31140000', '31140001', '31140002',
        '31130000', '31130001', '31130002', '31130003', '31130004', '31130005', '31130006', '31130009', '31130010', '31130011', '31130012', '31130013',
        '27260000', '27000000']

out = {}
for cid in cats:
    u = 'https://ohou.se/store/category?category_id=%s&order=popular' % cid
    try:
        r = s.get(u, timeout=40, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        h = r.text
        root = lxml.html.fromstring(h)
        title = re.search(r'<title>([^<]*)</title>', h)
        title = title.group(1).replace(' | 오늘의집', '') if title else ''
        n = 0
        for el in root.xpath('//article'):
            a = el.xpath('.//a[contains(@href,"/goods/")]')
            if not a:
                continue
            m = re.search(r'/goods/(\d+)', a[0].get('href'))
            if not m:
                continue
            gid = m.group(1)
            for st in el.xpath('.//style'):
                st.drop_tree()
            txt = ' | '.join(x.strip() for x in el.itertext() if x.strip())
            img = el.xpath('.//img/@src')
            if gid not in out:
                out[gid] = {'cat': title, 'txt': txt, 'img': img[0] if img else ''}
                n += 1
        print(cid, title, r.status_code, 'new', n, flush=True)
    except Exception as e:
        print(cid, 'ERR', str(e)[:100], flush=True)
    time.sleep(0.3)

json.dump(out, open(W + '/probe/cats_collection.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
