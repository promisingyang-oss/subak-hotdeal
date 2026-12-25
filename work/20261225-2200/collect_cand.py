# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261225-2200"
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
queries = ['기저귀', '기저귀 특가', '밤보 기저귀', '하기스 기저귀', '팸퍼스 기저귀', '킨도 기저귀', '아기 기저귀', '밴드형 기저귀', '팬티 기저귀',
           '분유', '분유 특가', '아기 분유', '압타밀', '힙 분유', '매일유업 앱솔루트', '남양 임페리얼', '일동후디스', '이유식', '짱죽', '베베쿡 이유식',
           '아기 물티슈', '물티슈 특가', '분유 3캔', '산양분유']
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
json.dump(out, open(W + '/cand_search.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
