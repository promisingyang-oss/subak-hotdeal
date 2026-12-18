import json, re

W = '/workspace/subak-hotdeal/work/20261218-1705'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 13:10'
STAMP = '2026-12-18 17:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
before = json.load(open(W + '/deals.backup.1705_1218.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 11건 재확인 ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    assert reg == x.get('was'), (x['id'], reg, x.get('was'))
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    disc = x['disc']
    assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
    x['sourceNote'] += (' · 12/18 17:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                        % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['checked'] = STAMP
    n_ohou += 1
print('ohou updated', n_ohou)
assert n_ohou == 11, n_ohou

# ---- 2) deals: 29CM 유지 10건 (c2·a6·a9 3건은 가격 인상으로 교체) ----
CM = {
 'new-20261217-c3': (18130, 38900, 53, '품절 표기 없음'),
 'new-20261217-a1': (31250, 52000, 40, '품절 표기 없음'),
 'new-20261217-a2': (39900, 63000, 37, '품절 표기 없음'),
 'new-20261217-a3': (33150, 46000, 28, '품절 표기 없음'),
 'new-20261217-a4': (8400, 35000, 76, '품절 표기 없음'),
 'new-20261217-a5': (17900, 39900, 55, '일부 사이즈 일시품절(90·150), 100~140 판매중·상품 판매중'),
 'new-20261217-a7': (50320, 89000, 43, '품절 표기 없음'),
 'new-20261217-a8': (34900, 50000, 30, '품절 표기 없음'),
 'new-20261217-a10': (22430, 49800, 55, '품절 표기 없음'),
 'new-20261217-a11': (59500, 85000, 30, '품절 표기 없음'),
}
n_cm = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '29CM':
        continue
    if x['id'] not in CM:
        continue
    live, reg, disc, stock = CM[x['id']]
    assert x['price'] == live and x['was'] == reg and x['disc'] == disc, (x['id'], x['price'], live)
    x['sourceNote'] += (' · 12/18 17:10 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·%s → 유지)'
                        % (format(live, ','), format(reg, ','), disc, stock))
    x['checked'] = STAMP
    n_cm += 1
print('29cm updated', n_cm)
assert n_cm == 10, n_cm

# ---- 3) deals: G마켓 c1 재확인 (가격 유지, 배송 문구 정정) ----
c1 = [x for x in d['deals'] if x['id'] == 'new-20261217-c1'][0]
assert c1['checked'] == OLD and c1['source'] == 'G마켓'
assert c1['price'] == 9300 and c1['was'] == 41300 and c1['disc'] == 77
c1['sourceNote'] += (' · 12/18 17:10 재확인(G마켓 9,300원 쿠폰가·기존가 41,300원(77%) 유지·무료배송 한진택배'
                     '·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 94%·제주/도서 3,000원·품절 표기 없음 → 유지)')
c1['condition'] = '41,300 → 9,300원(77%) · 무료배송(한진택배) · 오늘출발 12/21(월) 출발 예정 · 12/22(화) 도착 94% · 제주/도서 3,000원'
c1['checked'] = STAMP
print('gm c1 updated')

# ---- 4) 교체 3건 (같은 키즈 카테고리: 29CM 방한부츠 3건 가격 인상 → G마켓 새 특가 3건) ----
drop_ids = ['new-20261217-c2', 'new-20261217-a6', 'new-20261217-a9']
dropped = [x for x in d['deals'] if x['id'] in drop_ids]
assert len(dropped) == 3
d['deals'] = [x for x in d['deals'] if x['id'] not in drop_ids]

new_items = [
 {
  "id": "new-20261218-4",
  "name": "아동 패딩 털 부츠 키즈 털신 유아 방한 학생 겨울 신발 여아 방한화 초등 어린이 슈즈",
  "brand": "페이퍼플레인키즈",
  "price": 20930,
  "was": 93000,
  "disc": 77,
  "unitLabel": "",
  "unitValue": None,
  "unitBase": None,
  "unitWord": "",
  "badges": ["무료배송"],
  "condition": "93,000 → 20,930원(쿠폰가·77%) · 무료배송(한진택배) · 오늘출발 12/21(월) 출발 예정 · 12/22(화) 도착 94% · 제주/도서 3,000원",
  "source": "G마켓",
  "sourceNote": "2026-12-18 17:10 G마켓 상품 페이지 확인 · 기존가 93,000원·할인률 77%·쿠폰가 20,930원 · 어린이제품 안전인증 · 무료배송(한진택배)·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 94% · 검색 카드 상품평 106·구매 2,984 · 교체 사유: 같은 키즈 카테고리의 [키즈] 웬딘 뽀글이 클리어 방한 부츠(new-20261217-c2)가 30,900원→33,660원(38%→33%) 인상돼 내려 대체 등록",
  "checked": STAMP,
  "url": "https://item.gmarket.co.kr/Item?goodscode=417476544",
  "refUrl": "",
  "note": "페이퍼플레인키즈 아동 패딩 털부츠. 쿠폰가 20,930원, 무료배송.",
  "ages": ["kids"],
  "cat": "키즈",
  "emoji": "🥾",
  "image": "https://gdimg.gmarket.co.kr/417476544/still/1000",
  "addedAt": "2026-12-18T17:10:00+09:00"
 },
 {
  "id": "new-20261218-5",
  "name": "아동 털 방한 슬리퍼 키즈 패딩 부츠 방한화 유아 털신 어린이 여아 주니어 슈즈 신발",
  "brand": "페이퍼플레인키즈",
  "price": 13430,
  "was": 59600,
  "disc": 77,
  "unitLabel": "",
  "unitValue": None,
  "unitBase": None,
  "unitWord": "",
  "badges": ["무료배송"],
  "condition": "59,600 → 13,430원(쿠폰가·77%) · 무료배송(한진택배) · 오늘출발 12/21(월) 출발 예정 · 12/22(화) 도착 93% · 제주/도서 3,000원",
  "source": "G마켓",
  "sourceNote": "2026-12-18 17:10 G마켓 상품 페이지 확인 · 기존가 59,600원·할인률 77%·쿠폰가 13,430원 · 어린이제품 안전인증 · 무료배송(한진택배)·오늘출발 12/21(월) 출발 예정·12/22(화) 도착 93% · 교체 사유: 같은 키즈 카테고리의 착한구두 키즈 셀크스 퍼안감 패딩 방한 부츠(new-20261217-a6)가 20,380원→22,190원(38%→33%) 인상돼 내려 대체 등록",
  "checked": STAMP,
  "url": "https://item.gmarket.co.kr/Item?goodscode=2604852311",
  "refUrl": "",
  "note": "페이퍼플레인키즈 아동 털 방한 슬리퍼형 패딩 부츠. 쿠폰가 13,430원, 무료배송.",
  "ages": ["kids"],
  "cat": "키즈",
  "emoji": "🥾",
  "image": "https://gdimg.gmarket.co.kr/2604852311/still/1000",
  "addedAt": "2026-12-18T17:10:00+09:00"
 },
 {
  "id": "new-20261218-6",
  "name": "(롯데백화점)따뜻한 아동 방수 방한부츠 폴라 ABKSHW4907",
  "brand": "블랙야크키즈",
  "price": 42830,
  "was": 61000,
  "disc": 29,
  "unitLabel": "",
  "unitValue": None,
  "unitBase": None,
  "unitWord": "",
  "badges": ["무료배송"],
  "condition": "61,000 → 42,830원(쿠폰가·29%) · 무료배송 · 12/21(월) 출발 예정 · 12/22(화) 도착 99% · 180~240mm",
  "source": "G마켓",
  "sourceNote": "2026-12-18 17:10 G마켓 상품 페이지 확인 · 기존가 61,000원·할인률 29%·쿠폰가 42,830원 · 블랙야크키즈 폴라 ABKSHW4907(180~240mm, 블랙·라벤다·실버) · 무료배송·12/21(월) 출발 예정·12/22(화) 도착 99% · 교체 사유: 같은 키즈 카테고리의 착한구두 키즈 로몬 퍼안감 패딩 방한 부츠(new-20261217-a9)가 28,230원→28,940원(34%→33%) 인상돼 내려 대체 등록",
  "checked": STAMP,
  "url": "https://item.gmarket.co.kr/Item?goodscode=4912726428",
  "refUrl": "",
  "note": "블랙야크키즈 폴라 방수 방한부츠(180~240mm). 롯데백화점 상품, 쿠폰가 42,830원.",
  "ages": ["kids"],
  "cat": "키즈",
  "emoji": "🥾",
  "image": "https://gdimg.gmarket.co.kr/4912726428/still/1000",
  "addedAt": "2026-12-18T17:10:00+09:00"
 },
]
d['deals'] = new_items + d['deals']
print('deals', len(d['deals']))
assert len(d['deals']) == 100

# ---- 5) lives: 시작 지난 방송 제거 (17:10 기준) ----
NOW = ('2026-12-18', '17:10')
before_n = len(d['lives'])
removed = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
d['lives'] = [l for l in d['lives'] if l not in removed]
print('lives removed', len(removed), [(l['date'], l['time'], l['title'][:30]) for l in removed])

# ---- 6) lives: 네이버 키즈 신규 2건 (12/21 19:00 바르맘, 12/22 11:00 하뚱) ----
new_lives = [
 {
  "id": "lv-20261221-2085304",
  "date": "2026-12-21",
  "time": "19:00",
  "platform": "네이버 쇼핑라이브",
  "title": "멤버십데이 적립🍀바르맘 신제품+임산부 바디필로우 단독 특가!",
  "tag": "멤버십데이 적립 · 단독 특가 · 추가 더블 적립",
  "note": "바르맘 · 바르맘 임산부 바디필로우 F자 베개 임신 축하 만삭 허리통증 선물 170,000원 → 93,800원(44%) · 무료배송 · 바르맘",
  "url": "https://shoppinglive.naver.com/livebridge/2085304",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMTdfMjgx/MDAxNzk3NDc1MzY0ODM2.ulNft48KSO9plAa_pun1noYAVEyMDXzJ06fQpI_8SfEg.hYcqMvto8KjjBKTwN1shf8Lo7liD7fufOCO6U7OBQ-gg.JPEG/image.jpg?type=w600_q90"
 },
 {
  "id": "lv-20261222-2091580",
  "date": "2026-12-22",
  "time": "11:00",
  "platform": "네이버 쇼핑라이브",
  "title": "[단독] 하뚱 홀리데이 마지막 세일❤️병풍/세이펜/자석놀이 단독 최저가!",
  "tag": "하뚱 전 제품 최저가 · 홀리데이 마지막 세일 · 단독",
  "note": "하뚱 · [8단] 하뚱 세이하우스 (아기병풍+자석칠판+안전거울) 세이펜 호환 100,000원 → 89,000원(11%) · 무료배송 · 하뚱",
  "url": "https://shoppinglive.naver.com/livebridge/2091580",
  "image": "https://g-selected.pstatic.net/MjAyNjEyMThfMzcg/MDAxNzk3NTc0NTgyOTgy.VnC7W-Cw6e08OlgBL-nGH1cwKBHgBBDrpD9WqfNzyBMg.d5dWbKvKwIAFT2VeTKv7E1wdRMl_ziBXZhE9M4O_1aog.JPEG/image.jpg?type=w600_q90"
 },
]
have_ids = {l['id'] for l in d['lives']}
have_urls = {l['url'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have_ids and nl['url'] not in have_urls, nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l.get('platform', '')))
print('lives', before_n, '->', len(d['lives']))
bad = [l for l in d['lives'] if l['date'] < NOW[0] or (l['date'] == NOW[0] and l['time'] < NOW[1])]
assert not bad, bad

# ---- 7) 보존 확인: weekend / gonggu 및 메타 필드 불변 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    if k in before:
        assert d.get(k) == before.get(k), k
print('preserved weekend/gonggu/meta')

d['updatedAt'] = '2026-12-18T17:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- 8) 무결성 ----
ids = [x['id'] for x in d['deals']]; urls = [x['url'] for x in d['deals']]
assert len(ids) == len(set(ids)) and len(urls) == len(set(urls))
assert all(x.get('image') for x in d['deals'])
assert all(x['price'] < x['was'] for x in d['deals'] if x.get('was'))
lids = [l['id'] for l in d['lives']]; lurls = [l['url'] for l in d['lives']]
assert len(lids) == len(set(lids)) and len(lurls) == len(set(lurls))
print('written; deals', len(d['deals']), 'lives', len(d['lives']))
