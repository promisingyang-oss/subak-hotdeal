# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse, os, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261223-1200"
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
            res[gid] = {'txt': txt[:400], 'img': img[0] if img else ''}
    return res

QUERIES = {
    '키즈': ['키즈 실내복', '아동 잠옷', '아동 상하복', '키즈 패딩점퍼', '아동 방한화', '키즈 부츠', '아동 슬리퍼', '키즈 니트', '아동 기모팬츠', '키즈 후드집업'],
    '유아용품': ['아기 식판', '아기 빨대컵', '이유식 용기', '아기 침낭', '아기 목욕용품', '아기 장난감', '유아 변기', '아기 세제', '아기 로션', '아기 칫솔', '유아 매트', '아기 손톱정리'],
    '과일·채소': ['과일', '사과', '감귤', '배', '샤인머스켓', '딸기', '토마토', '키위', '만감류', '채소', '샐러드', '제철 과일'],
    '간식': ['아기 간식', '유아 간식', '아기 과자', '유아 과자', '떡뻥', '아기 쿠키', '어린이 간식', '과일칩', '아기 치즈', '쌀과자', '견과류', '아기 젤리'],
}

outfile = W + '/probe/cards.json'
out = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}
donefile = W + '/probe/queries_done.json'
done = set(json.load(open(donefile, encoding='utf-8'))) if os.path.exists(donefile) else set()
catf = sys.argv[1] if len(sys.argv) > 1 else None

for cat, qs in QUERIES.items():
    if catf and cat != catf: continue
    for q in qs:
        key = cat + '|' + q
        if key in done: continue
        u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
        try:
            r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
            res = parse(r.text)
            n = 0
            for gid, info in res.items():
                e = out.setdefault(gid, {'txt': info['txt'], 'img': info['img'], 'qs': [], 'cats': []})
                if q not in e['qs']: e['qs'].append(q)
                if cat not in e['cats']: e['cats'].append(cat)
                n += 1
            print(cat, q, r.status_code, len(res), flush=True)
        except Exception as e:
            print(cat, q, 'ERR', str(e)[:80], flush=True)
        done.add(key)
        json.dump(out, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(sorted(done), open(donefile, 'w', encoding='utf-8'), ensure_ascii=False)
        time.sleep(0.3)
print('total', len(out))
