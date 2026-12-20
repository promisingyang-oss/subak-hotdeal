import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-0000'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0000_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29_summary.json', encoding='utf-8'))
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
STAMP_SHORT = STAMP[11:]
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 0, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 24, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 12, '29CM': 7, 'G마켓': 5}

# ---- 72시간 규칙 ----
old = [(x['id'], x['addedAt']) for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) < now - datetime.timedelta(hours=72)]
print('older than 72h:', old)
assert old == [], old
oldest = min(x['addedAt'] for x in d['deals'])
print('oldest addedAt', oldest, 'elapsed_h', round((now - datetime.datetime.fromisoformat(oldest)).total_seconds() / 3600, 2))

GM = {
    'new-20261218-4': dict(price=20930, was=93000, disc=77,
        note='무료배송 한진택배·오늘출발 오후 4시 전 주문 시·12/22 94%·12/23 99%·12/24 99%·제주/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음'),
    'new-20261218-5': dict(price=13430, was=59600, disc=77,
        note='무료배송 한진택배·오늘출발 오후 4시 전 주문 시·12/22 94%·12/23 99%·12/24 99%·제주/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음'),
    'new-20261218-6': dict(price=42830, was=61000, disc=29,
        note='판매가 61,000원·판매자할인 -13,420원·[12월] 온라인몰 10% 할인쿠폰 -4,750원 → 42,830원·무료배송·12/22(화) 출발 예정·12/23(수) 99%·30일 내 최저가·상품평 0개·품절 표기 없음'),
    'new-20261218-2': dict(price=24570, was=40900, disc=39,
        note='옵션 01 엘리펀트 유아욕조 24,570원·옵션 02 베이블퓨어리 16,060원·무료배송 롯데택배·오늘출발 오후 2시 전 주문 시·12/22 86%·12/23 96%·12/24 99%·제주도 3,000원/도서산간 5,000원·KC 어린이제품 안전인증·원산지 중국·상품평 1·구매 5·품절 표기 없음'),
    'new-20261218-3': dict(price=14750, was=16390, disc=10,
        note='무료배송 롯데택배·오늘출발 오후 4시 전 주문 시·12/22 90%·12/23 99%·12/24 99%·제주/도서산간 5,000원·꼭멤버 최대 5% 추가 적립·상품평 0개·품절 표기 없음'),
}
GM['new-20261218-2']['note'] = GM['new-20261218-2']['note'].replace('베베블퓨어리', '베이블퓨어리')

def num(s):
    return int(re.sub(r'[^0-9]', '', s))

kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] == '2026-12-20 20:05', (i, x['checked'])
    if x['source'] == '오늘의집':
        v = ver[i]
        assert str(v['status']) == '200', (i, v)
        assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
        assert v['sold_word'] is False, (i, v)
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        note = (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc'], v['rev']))
    elif x['source'] == '29CM':
        v = ver29[i]
        assert v['imp'] == 'chrome110', (i, v)
        live = num(v['price']); reg = num(v['strike'][0])
        assert live == x['price'], (i, live, x['price'])
        assert reg == x['was'], (i, reg, x['was'])
        assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
        if i == 'new-20261220-a5':
            assert v['soldout'] is True
            note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·일부 옵션 1개만 일시품절(사이즈 190 SOLD_OUT·나머지 5개 ON_STOCK)·상품 판매중) → 유지'
                    % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc']))
        elif i == 'new-20261220-a7':
            assert v['soldout'] is False
            note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 5개 모두 ON_STOCK(앞서 일시품절이던 사이즈 130 재고 복귀)·품절 표기 없음) → 유지'
                    % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc']))
        elif i == 'new-20261220-a3':
            assert v['soldout'] is False
            note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·상품 재고 ON_STOCK(frontItemStockStatus)·품절 표기 없음) → 유지'
                    % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc']))
        else:
            assert v['soldout'] is False
            note = (' · 12/21 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음) → 유지'
                    % (STAMP_SHORT, format(live, ','), format(reg, ','), x['disc']))
    elif x['source'] == 'G마켓':
        v = GM[i]
        assert v['price'] == x['price'], (i, v['price'], x['price'])
        assert v['was'] == x['was'], (i, v['was'], x['was'])
        assert v['disc'] == x['disc'], (i, v['disc'], x['disc'])
        note = (' · 12/21 %s 재확인(web_fetch: G마켓 %s원 쿠폰가·기존가 %s원(%s%%) 유지·%s) → 유지'
                % (STAMP_SHORT, format(v['price'], ','), format(v['was'], ','), v['disc'], v['note']))
    else:
        raise AssertionError(x['source'])
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 24, kept
print('kept', kept)

# ---- 라이브: 지난 방송 제거 (현재 시각 이전 방송 없음) ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 0, removed
assert len(d['lives']) == 147, len(d['lives'])

# ---- 라이브: 12/28 신규 8건 보충 (네이버 5 · 카카오 3) ----
nv_suffix = ' · 12/21 %s 네이버 캘린더(dc:6 키즈·dc:2 푸드) 확인' % STAMP_SHORT
kk_suffix = ' (12/21 %s 카카오 캘린더 12/28 식품 탭 신규 오픈 확인)' % STAMP_SHORT
new_lives = [
    {
        "id": "lv-20261228-2125747",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "GOOD BYE 2026_페넬로페 라이브",
        "tag": "혜택플러스(12/28 23:59까지)",
        "note": "페넬로페 · GOOD BYE 2026 연말 라이브(상품 20종) · 혜택플러스(12/28 23:59까지)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2125747",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMDlfNTkg/MDAxNzk2NzkwNTk5OTA0.0BMHg7es7VwqGMM1TeQk7gRhQBF9j7VFeCp3pKUIE1Ug.AskSxcshACyi8skyDzHPuBgMt_6i1dvuMognecJlFGcg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261228-2125593",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "빙그레X브랜드데이 단 하루! 역대급 할인+구매 적립 혜택까지",
        "tag": "단 1시간, 역대급 혜택",
        "note": "빙그레 본사직영몰 · 빙그레X브랜드데이 단 하루(상품 12종) · 혜택플러스(12/28 23:59까지)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2125593",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMTg4/MDAxNzk3NDg5Nzk3MTA4.RHj-z7T8R3AAFY2FyzvzRGAe_4wErxGMXeMgGOgy6Bwg.jfMFX0gF_jzphv1jgljJnFuhZMmMXWoRM1c9e1gVOaEg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261228-2130054",
        "date": "2026-12-28",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "CJ제일제당 아듀 2026년! 마지막 라이브🏆",
        "tag": "라이브 특가 쿠폰·구매인증 이벤트",
        "note": "CJ제일제당 · 비비고 갓동치미 1KG+열무물김치 1KG 26,800원 → 20,800원(23%) · 햇반 백미 36개 기획팩·비비고 만두세트 10봉·비비고 냉동 순살 고등어/삼치구이·햇반 파로 누룽지차 1.5L 12개·밸런스밀 치아바타 샌드위치 1+1 · 구매인증 네이버페이 10,000원(10명 추첨)·퀴즈 5천원 할인쿠폰(10명 추첨)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2130054",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMTc1/MDAxNzk3NDczMTc5NTMy.0kxSCFgESOTDX8qniDVXiY25Mi6wQRKGWcvkgAA2zsEg.GYyHeaH--j5lXna2l6IOEGrDiyiWxIuOXiqA5_el9d4g.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261228-2131529",
        "date": "2026-12-28",
        "time": "12:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[하루의온도X거산고구마] 달콤한 26년 햇고구마 특가🍠",
        "tag": "선착순 고구마 말랭이 증정",
        "note": "오쇼라 · 하루의온도X거산고구마 26년 햇고구마 특가(상품 1종) · 혜택플러스(12/28 23:59까지)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2131529",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMTQy/MDAxNzk3NDk2NTQ4OTAw.i2R3yLs-n_aSA-7dJvK4V1QBXtwo10lkgmgBKNoUmPwg.xsNnsM2YNaXCQyzy_4o6mjaz5PvbdX9bvNVTtB4e7ZMg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261228-2104936",
        "date": "2026-12-28",
        "time": "18:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[단군마켓] 단 1시간! 해리포터X빙그레 특별 에디션 공개!",
        "tag": "단 1시간, 역대급 혜택",
        "note": "빙그레 본사직영몰 · 단군마켓 해리포터X빙그레 특별 에디션 공개(단 1시간·상품 9종) · 혜택플러스(12/28 23:59까지)" + nv_suffix,
        "url": "https://shoppinglive.naver.com/livebridge/2104936",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfNDQg/MDAxNzk3NDg5NjU1ODY1.xx5EzdB0zbbAWysW61wMnU-mKeNQYgeiyzd-NTiimt4g.Lb87qqlFXZySg6r4yYLgqbRDknp83GIB17pi6PR2qn4g.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261228-62766",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "이클립스 라이브 혜택 ON 2026 인기간식 연말결산!",
        "tag": "최대 40% 할인 + 사은품",
        "note": "한국마즈온라인공식몰 · 이클립스 민트 캔디 8종/플러스 허브 캔디 2종 8개입 18,400원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62766",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261216130611_a8cf990fd1634b1786cc62a6dea3f9bb.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261228-62775",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "우고래빗 BEST 하루견과 2026 마지막 특가 라이브",
        "tag": "구매 사은품+주문인증이벤트",
        "note": "우고래빗 · 프로틴온 하루견과 (20g×100봉) 75,900원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62775",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261207160353_9a0af3dbab574789bf1ed84c83b9f466.jpg?type=thumb&opt=R1080x1080",
    },
    {
        "id": "lv-20261228-62848",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "카카오 쇼핑라이브",
        "title": "CJ제일제당 올해의 인기밥상 햇반 그리카야 외 골라담기",
        "tag": "주문인증 경품/추가 할인",
        "note": "그리카야 · 무가당 저당 그릭요거트 & 콩포트 (각 5입) 27,900원 · 무료배송" + kk_suffix,
        "url": "https://shoppinglive.kakao.com/live/62848",
        "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261208174245_b407780100b743b49f6fe7057ff879f7.png?type=thumb&opt=R1080x1080",
    },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids, nl['id']
    assert nl['url'] not in have_urls, nl['url']
    d['lives'].append(nl)
print('lives added', len(new_lives))
assert len(d['lives']) == 155, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# final checks
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
print('lives 12/28:', [(l['time'], l['platform'], l['title'][:40]) for l in d['lives'] if l['date'] == '2026-12-28'])

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
