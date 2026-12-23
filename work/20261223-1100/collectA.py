# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse, os, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261223-1100"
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
    '키즈': ['키즈 실내복', '아동 잠옷', '아동 패딩', '키즈 패딩점퍼', '아동 방한화', '키즈 부츠', '아동 슬리퍼', '키즈 실내화',
           '아동 상하복', '키즈 기모 상하복', '아동 내복', '키즈 목도리', '아동 장갑', '키즈 니트', '아동 방한모', '키즈 점퍼',
           '아동 후드집업', '키즈 맨투맨', '아동 바지', '아동 신발', '키즈 운동화', '아동 모자', '키즈 양말', '아동 패딩조끼',
           '키즈 롱패딩', '아동 항공점퍼', '키즈 가방', '아동 어그부츠', '키즈 털부츠', '아동 기모팬츠'],
    '유아용품': ['아기 식판', '아기 빨대컵', '이유식 용기', '아기 이유식 용기', '아기 침낭', '아기 목욕용품', '아기 장난감', '유아 변기',
             '아기 손톱정리', '아기 세제', '아기 로션', '아기 칫솔', '아기 턱받이', '유아 매트', '아기 수유쿠션', '아기 체온계',
             '아기 젖병', '아기 침대', '유아 식탁의자', '아기 모빌', '아기 소음방지', '유아 안전문', '아기 빗', '아기 물티슈워머',
             '아기 손수건', '아기 수저세트', '아기 흡착볼', '유아 목욕의자', '아기 기저귀정리함', '아기 가습기'],
    '기저귀·물티슈': ['물티슈', '아기 물티슈', '기저귀', '팬티 기저귀', '밴드 기저귀', '물티슈 캡형', '아기 물티슈 20팩', '킨도', '하기스',
                '베베앙', '슈퍼대디', '아망떼', '나비잠', '물티슈 리필', '물티슈 10팩', '물티슈 20팩', '기저귀 팬티', '기저귀 박스',
                '요소기저귀', '수영장 기저귀'],
}

outfile = W + '/probe/a_cards.json'
out = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}
donefile = W + '/probe/a_queries_done.json'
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
