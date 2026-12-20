# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse, sys, os

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261220-1100"
s = cr.Session(impersonate='chrome124')

def parse(h):
    root = lxml.html.fromstring(h)
    res = {}
    for a in root.xpath('//a[contains(@href,"/goods/")]'):
        m = re.search(r'/goods/(\d+)', a.get('href', ''))
        if not m:
            continue
        gid = m.group(1)
        li = a.xpath('ancestor::li[1]')
        el = li[0] if li else a
        for st in el.xpath('.//style'):
            st.drop_tree()
        txt = ' | '.join(x.strip() for x in el.itertext() if x.strip())
        img = el.xpath('.//img/@src')
        if gid not in res and txt:
            res[gid] = {'txt': txt, 'img': img[0] if img else ''}
    return res

queries = {
    '간식': ['아기 과자', '유아 간식', '떡뻥', '아기 치즈', '요거트볼', '아기 푸딩', '어린이 과자', '키즈 간식', '과일칩', '아이배냇', '상하치즈', '베베쿡'],
    '음료·유제품': ['배도라지', '아기 주스', '유기농 주스', '멸균 우유', '두유', '아이 음료', '유제품', '아몬드 브리즈', '요거트', '키즈 음료'],
    '과일·채소': ['감귤', '한라봉', '딸기', '사과', '배', '고구마', '토마토', '바나나', '포도', '오렌지', '파인애플', '채소'],
    '분유·이유식': ['분유', '앱솔루트', '임페리얼', '짱죽', '이유식', '아기밥', '산양분유', '아기 죽'],
    '냉동·간편식': ['냉동 만두', '아기 만두', '돈까스', '볶음밥', '떡갈비', '어묵', '치킨 너겟', '핫도그', '간편식', '밀키트'],
}

outfile = W + '/probe/collection.json'
out = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}
donefile = W + '/probe/collection_done.json'
done = set(json.load(open(donefile, encoding='utf-8'))) if os.path.exists(donefile) else set()

cat_filter = sys.argv[1] if len(sys.argv) > 1 else None
for cat, qs in queries.items():
    if cat_filter and cat != cat_filter:
        continue
    for q in qs:
        key = cat + '|' + q
        if key in done:
            continue
        u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
        try:
            r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
            res = parse(r.text)
            n = 0
            for gid, info in res.items():
                if gid not in out:
                    out[gid] = info
                    n += 1
            print(cat, q, r.status_code, len(res), 'new', n, flush=True)
        except Exception as e:
            print(cat, q, 'ERR', str(e)[:80], flush=True)
        done.add(key)
        json.dump(out, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(sorted(done), open(donefile, 'w', encoding='utf-8'), ensure_ascii=False)
        time.sleep(0.3)
print('total', len(out))
