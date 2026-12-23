# -*- coding: utf-8 -*-
from curl_cffi import requests as cr
import re, lxml.html, time, json, urllib.parse, os

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W = "/workspace/subak-hotdeal/work/20261223-1100"
s = cr.Session(impersonate='chrome124')

QUERIES = {
    '간식': ['아기 간식', '유아 간식', '아기 과자', '유아 과자', '떡뻥', '아기 쿠키', '어린이 간식', '아이 간식', '과일칩', '아기 젤리', '유아 젤리', '쌀과자', '요거트볼', '견과류', '어린이 과자', '아기 치즈', '키즈 간식', '간식 세트', '아기健康간식', '아기 한과', '아기 캐릭터 떡뻥', '아기롤떡뻥', '아이배냇 과자', '아기 간식 세트', '유아 핑거푸드'],
    '음료·유제품': ['아기 음료', '어린이 음료', '키즈 음료', '유기농 주스', '아기 주스', '우유 24팩', '멸균우유', '아기 요거트', '어린이 치즈', '아기 치즈', '두유', '아몬드브리즈', '유산균 음료', '아기 물', '베이비워터', '어린이 우유', '딸기우유', '바나나우유', '저지방우유', '유기농 우유', '아기 두유', '과채주스', '키즈 주스', '아기 간식 음료'],
    '분유·이유식': ['분유', '이유식', '냉장이유식', '이유식 큐브', '이유식 소스', '아기 밥', '아기 죽', '이유식 세트', '짱죽', '베베쿡', '루솔', '후디스', '남양 분유', '매일 분유', '산양분유', '유기농 분유', '1단계 분유', '2단계 분유', '3단계 분유', '4단계 분유', '성장분유', '이유식 재료', '아기 이유식', '이유식 용기 세트', '아기 반찬'],
    '냉동·간편식': ['냉동 간편식', '주먹밥', '만두', '왕교자', '돈까스', '떡볶이', '치킨', '핫도그', '피자', '어린이 간편식', '소시지', '비비고', '냉동 새우', '완두콩', '컵밥', '간편한끼', '유아식 냉동', '냉동 이유식', '국물 탕', '찌개', '냉동 볶음밥', '냉동 도시락', '아이 간편식', '떡국', '냉동 과일'],
    '과일·채소': ['과일', '사과', '감귤', '배', '샤인머스켓', '딸기', '토마토', '방울토마토', '키위', '바나나', '오렌지', '만감류', '채소', '양파', '상추', '샐러드', '쌈채소', '대추', '포도', '블루베리', '망고', '채소 세트', '과일 세트', '제철 과일', '유기농 채소'],
}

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

outfile = W + '/probe/search_cards.json'
out = json.load(open(outfile, encoding='utf-8')) if os.path.exists(outfile) else {}
done = set()
if os.path.exists(W + '/probe/queries_done.json'):
    done = set(json.load(open(W + '/probe/queries_done.json', encoding='utf-8')))

for cat, qs in QUERIES.items():
    for q in qs:
        if q in done:
            continue
        u = 'https://ohou.se/search/index?query=' + urllib.parse.quote(q) + '&order=popular'
        try:
            r = s.get(u, timeout=30, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
            res = parse(r.text)
            print(cat, q, r.status_code, len(res), flush=True)
            for gid, info in res.items():
                e = out.setdefault(gid, {'txt': info['txt'], 'img': info['img'], 'qs': [], 'cats': []})
                if q not in e['qs']: e['qs'].append(q)
                if cat not in e['cats']: e['cats'].append(cat)
        except Exception as e:
            print(cat, q, 'ERR', str(e)[:100], flush=True)
        done.add(q)
        json.dump(out, open(outfile, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(sorted(done), open(W + '/probe/queries_done.json', 'w', encoding='utf-8'), ensure_ascii=False)
        time.sleep(0.35)
print('total', len(out))
