# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261225-2100"
s = cr.Session(impersonate='chrome124')
def parse(h):
    root = lxml.html.fromstring(h)
    res = {}
    for a in root.xpath('//a[contains(@href,"/goods/")]'):
        m = re.search(r'/goods/(\d+)', a.get('href', ''))
        if not m: continue
        gid = m.group(1)
        li = a.xpath('ancestor::li[1]')
        el = li[0] if li else a
        for st in el.xpath('.//style'): st.drop_tree()
        txt = ' | '.join(x.strip() for x in el.itertext() if x.strip())
        img = el.xpath('.//img/@src')
        if gid not in res and txt:
            res[gid] = {'txt': txt, 'img': img[0] if img else ''}
    return res
queries = ['과일 특가', '사과 특가', '새벽배송 채소', '샐러드 채소', '감자 대용량', '당근 대용량', '대파', '양파',
           '딸기 특가', '포도 특가', '오렌지 특가', '바나나', '시금치', '브로콜리', '고구마', '방울토마토',
           '사과 대용량', '귤', '만감류', '채소 세트', '과일 세트', '배 특가', '키위', '블루베리']
out = {}
for q in queries:
    u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
    try:
        r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        res = parse(r.text)
        print(q, r.status_code, len(res), flush=True)
        for gid, info in res.items():
            info.setdefault('q', q)
            out.setdefault(gid, info)
    except Exception as e:
        print(q, 'ERR', str(e)[:80], flush=True)
    time.sleep(0.4)
json.dump(out, open(W + '/fruit_cand.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
