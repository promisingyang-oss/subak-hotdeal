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
queries = ['트루맘', '비오타민', '하이키드', '킨더밀쉬', '아이엠마더', '유기농 분유', '특수분유', '분유 800g', '분유 3캔 세트',
           '분유 대용량', '이유식 세트', '베베쿡', '이유식 배달', '분유 6캔', '매일유업 분유', '일동후디스 분유', '후디스 앙팡',
           '임페리얼 3캔', '앱솔루트 3캔', '아이꼬야', '아이배냇', '베이비본죽', '미야미', '이유식 완료기', '이유식 후기', '분유 리필',
           '남양 분유', '산양분유 3캔', '프리미엄 분유', '아기 분유 3캔', '분유 기획세트', '이유식 10팩', '유아식', '아기 간식 이유식']
out = json.load(open(W + '/cand_search.json', encoding='utf-8'))
before = set(out)
for q in queries:
    u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
    try:
        r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
        res = parse(r.text)
        new = [g for g in res if g not in out]
        print(q, r.status_code, len(res), 'new', len(new), flush=True)
        for gid, info in res.items():
            if gid not in out:
                info['q'] = q
                out[gid] = info
    except Exception as e:
        print(q, 'ERR', str(e)[:80], flush=True)
    time.sleep(0.4)
json.dump(out, open(W + '/cand_search.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out), 'added', len(set(out)-before))
