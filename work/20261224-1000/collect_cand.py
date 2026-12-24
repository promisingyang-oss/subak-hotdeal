# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261224-1000"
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

queries = ['키즈 기모 실내복', '아동 잠옷 파자마', '키즈 패딩 점퍼', '아동 방한화 부츠', '키즈 실내화', '아동 기모 상하복', '키즈 내복', '아동 목도리 장갑', '키즈 니트', '아동 슬리퍼',
           '아기 목욕용품', '유아 세제', '아기 장난감', '유아 침구', '아기 수유용품', '유아 변기', '아기 체중계', '유아 안전용품', '아기 손톱깎이', '유아 식기']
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
json.dump(out, open(W + '/probe_cand.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(out))
