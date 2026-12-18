import json, re, datetime

W = '/workspace/subak-hotdeal/work/20261218-1205'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 08:13'
STAMP = '2026-12-18 12:10'
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

# ---- 1) deals: 오늘의집 18건 재확인 ----
n_up = 0
for x in list(d['deals']):
    if x.get('checked') != OLD:
        continue
    if x['source'] == '오늘의집':
        v = ver[x['id']]
        live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
        assert live == x['price'] and reg == x.get('was'), (x['id'], live, reg)
        assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
        disc = round((reg - live) / reg * 100) if reg else x['disc']
        x['sourceNote'] += (' · 12/18 12:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·품절 아님·구매 가능·후기 %s) → 유지'
                            % (format(live, ','), format(reg, ','), disc, v['rev']))
        x['checked'] = STAMP
        n_up += 1
print('ohou updated', n_up)

# ---- 2) G마켓 5건 재확인 (a19·a21·a22·a23·a44) ----
GM = {
 'new-20261217-a19': '12/18 12:10 재확인(G마켓 기존가 25,700원·할인률 73%·쿠폰가 6,720원 유지·무료배송 한진택배·오늘출발 14시 전·12/19(토) 도착 90%·3개 이상 사면 개당 100원 할인) → 유지',
 'new-20261217-a21': '12/18 12:10 재확인(G마켓 기존가 13,000원·할인률 23%·판매가 9,900원 유지·1+1 행사·배송비 2,700원 롯데택배·12/21(월) 출발 예정) → 유지',
 'new-20261217-a22': '12/18 12:10 재확인(G마켓 기존가 29,850원·할인률 34%·쿠폰가 19,410원 유지·구매가능·상품평 3(4.0)·판매자 스타배송 12/22(화) 도착보장·무료배송) → 유지',
 'new-20261217-a23': '12/18 12:10 재확인(G마켓 기존가 56,900원·할인률 28%·쿠폰가 40,500원 유지·배송비 3,000원 롯데택배·12/26(토) 도착 99%) → 유지',
 'new-20261217-a44': '12/18 12:10 재확인(G마켓 기존가 41,000원·할인률 15%·쿠폰가 34,850원 유지·무료배송 CJ택배·12/21(월) 출발 예정·12/22(화) 도착 96%) → 유지',
}
COND = {
 'new-20261217-a22': '29,850 → 19,410원(34%) · 판매자 스타배송(12/22(화) 도착보장) · 무료배송 · 170~210mm · 상품평 3',
 'new-20261217-a44': '41,000 → 34,850원(쿠폰가·15%) · 무료배송(CJ) · 12/21(월) 출발 예정 · 12/22(화) 도착 96%',
}
for x in d['deals']:
    if x['id'] in GM:
        assert x['checked'] == OLD, x['id']
        x['sourceNote'] += ' · ' + GM[x['id']]
        x['checked'] = STAMP
        if x['id'] in COND:
            x['condition'] = COND[x['id']]
print('gm updated', len(GM))

# ---- 3) 교체 2건 ----
drop_ids = ['new-20261217-a35', 'new-20261217-a45']
dropped = [x for x in d['deals'] if x['id'] in drop_ids]
assert len(dropped) == 2
d['deals'] = [x for x in d['deals'] if x['id'] not in drop_ids]

new_items = [
 {
  "id": "new-20261218-2",
  "name": "엘리펀트 유아욕조 신생아 아기욕조 KC안전욕조",
  "brand": "파파스토이",
  "price": 24570,
  "was": 40900,
  "disc": 39,
  "unitLabel": "",
  "unitValue": None,
  "unitBase": None,
  "unitWord": "",
  "badges": ["무료배송"],
  "condition": "40,900 → 24,570원(쿠폰가·39%) · 무료배송(롯데택배) · 오늘출발(14시 전) · 12/22(화) 도착 82% · KC 안전인증",
  "source": "G마켓",
  "sourceNote": "2026-12-18 12:10 G마켓 상품 페이지 확인 · 기존가 40,900원·할인률 39%·쿠폰가 24,570원(옵션 01 엘리펀트 유아욕조) · KC 어린이제품 안전인증 · 무료배송(롯데택배)·오늘출발 오후 2시 전 주문 시·12/22(화) 도착 82% · 교체 사유: 같은 유아용품 카테고리의 그린핑거 베베그로우 PPSU 트윈팩(new-20261217-a35)이 쿠폰 축소로 38,900원→39,910원(22%→20%) 인상돼 내려 대체 등록",
  "checked": STAMP,
  "url": "https://item.gmarket.co.kr/Item?goodscode=1985706185",
  "refUrl": "",
  "note": "KC 안전인증 신생아 아기욕조. 쿠폰가 24,570원, 무료배송.",
  "ages": ["infant"],
  "cat": "유아용품",
  "emoji": "🛁",
  "image": "https://gdimg.gmarket.co.kr/1985706185/still/1000",
  "addedAt": "2026-12-18T12:10:00+09:00"
 },
 {
  "id": "new-20261218-3",
  "name": "방그레 라이트 캡형 100매 20팩 물티슈 아기물티슈",
  "brand": "방그레",
  "price": 14750,
  "was": 16390,
  "disc": 10,
  "unitLabel": "1매당",
  "unitValue": 7,
  "unitBase": 2000,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": "16,390 → 14,750원(쿠폰가·10%) · 100매×20팩(2,000매)·1매당 7원 · 무료배송(롯데택배) · 오늘출발(16시 전) · 12/19(토) 도착 90%",
  "source": "G마켓",
  "sourceNote": "2026-12-18 12:10 G마켓 상품 페이지 확인 · 기존가 16,390원·할인률 10%·쿠폰가 14,750원 · 100매×20팩(2,000매, 1매당 7원) · 방그레 공식 · 무료배송(롯데택배)·오늘출발 오후 4시 전 주문 시·12/19(토) 도착 90% · 교체 사유: 같은 기저귀·물티슈 카테고리의 베베앙 시그니처플러스 10팩(new-20261217-a45)이 쿠폰 축소로 10,630원→10,880원(33%→31%) 인상돼 내려 대체 등록",
  "checked": STAMP,
  "url": "https://item.gmarket.co.kr/Item?goodscode=882092234",
  "refUrl": "",
  "note": "100매×20팩(2,000매) 1매당 7원. 방그레 공식 쿠폰가, 무료배송.",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://gdimg.gmarket.co.kr/882092234/still/1000",
  "addedAt": "2026-12-18T12:10:00+09:00"
 },
]
# 최신 addedAt 순서 유지: 앞쪽에 삽입
d['deals'] = new_items + d['deals']
print('deals', len(d['deals']))

# ---- 4) lives: 시작 지난 방송 제거 ----
before = len(d['lives'])
rm = [l for l in d['lives'] if l['date'] < '2026-12-18' or (l['date'] == '2026-12-18' and l['time'] < '12:10')]
d['lives'] = [l for l in d['lives'] if l not in rm]
print('lives removed', len(rm), [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in rm])

# ---- 5) lives: 카카오 식품 신규 2건 ----
new_lives = [
 {
  "id": "lv-20261221-63154",
  "date": "2026-12-21",
  "time": "11:00",
  "platform": "카카오 쇼핑라이브",
  "title": "반건시 곶감 330gx2팩",
  "tag": "천원 할인 혜택 · 무료배송",
  "note": "명품식감 상주 건시 반건시 곶감 30,000원 → 13,900원(53%) · 과일특공대 · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/63154",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218120128_b04c7bfc0e7243b1a77461b5d3bc018b.jpg?type=thumb&opt=R1080x1080"
 },
 {
  "id": "lv-20261224-62948",
  "date": "2026-12-24",
  "time": "08:30",
  "platform": "카카오 쇼핑라이브",
  "title": "빌리엔젤 생딸기 와르르 출시 · 프리미엄 프레시 딸기 가득",
  "tag": "카카오 오리지널 · 빌리엔젤(선물)",
  "note": "빌리엔젤 생딸기 와르르 케이크 57,000원 · 카카오 선물하기 · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/62948",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218114627_6db7bf404d0d46e5bd5d43f054a14336.jpg?type=thumb&opt=R1080x1080"
 },
]
have = {l['id'] for l in d['lives']}
for nl in new_lives:
    assert nl['id'] not in have
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time']))
print('lives', before, '->', len(d['lives']))

d['updatedAt'] = '2026-12-18T12:10:00+09:00'
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written')
