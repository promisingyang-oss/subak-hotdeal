import json, datetime, time
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261219-0005'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0005_1219.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
OLD = '2026-12-18 20:10'
STAMP = '2026-12-19 00:12'
NOWISO = '2026-12-19T00:12:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))

# 72시간 경과는 2026-12-19 00:12 이후에 성립
target = datetime.datetime(2026, 12, 19, 0, 12, 20, tzinfo=KST)
now = datetime.datetime.now(KST)
if now < target:
    time.sleep((target - now).total_seconds())
print('apply start', datetime.datetime.now(KST).strftime('%Y-%m-%d %H:%M:%S'))

DROP = {'new-20261216-1', 'new-20261216-2'}  # addedAt 2026-12-16 00:12 → 72시간 경과

# ---- 1) 오늘의집 17건 검증 결과 반영 (유지 15 · 72시간 경과 교체 2) ----
n_ohou = 0
for x in d['deals']:
    if x.get('checked') != OLD or x['source'] != '오늘의집':
        continue
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    assert reg == x['was'], (x['id'], reg, x['was'])
    disc = x['disc']
    assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
    if x['id'] in DROP:
        continue
    note = (' · 12/19 00:12 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
            % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n_ohou += 1
print('ohou kept', n_ohou)
assert n_ohou == 15, n_ohou

# ---- 2) G마켓 7건 web_fetch 확인 결과 반영 (전건 유지, 2건 출발·도착 문구 정정) ----
GM = {
 'new-20261218-2': (' · 12/19 00:12 재확인(web_fetch: G마켓 24,570원 쿠폰가·기존가 40,900원(39%) 유지·파파스토이몰·옵션 01 엘리펀트 유아욕조 24,570원·무료배송 롯데택배·제주 3,000/도서 5,000원·주말ㆍ공휴일로 12/21(월) 출발 예정·KC 어린이제품 안전인증·상품평 1·구매 5·품절 표기 없음 → 유지)', None),
 'new-20261218-3': (' · 12/19 00:12 재확인(web_fetch: G마켓 14,750원 쿠폰가·기존가 16,390원(10%) 유지·방그레 공식·무료배송 롯데택배·제주/도서 5,000원·주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 90%·꼭멤버 최대 5% 추가 적립·품절 표기 없음 → 유지)', None),
 'new-20261217-a19': (' · 12/19 00:12 재확인(web_fetch: G마켓 6,720원 쿠폰가·기존가 25,700원(73%) 유지·캐릭토피아(15%쿠폰)·무료배송 한진택배·제주 3,000/도서 5,000원·주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 90%·3개 이상 사면 개당 100원 할인·품절 표기 없음 → 유지)', None),
 'new-20261217-a21': (' · 12/19 00:12 재확인(web_fetch: G마켓 9,900원 할인가·기존가 13,000원(23%) 유지·봉봉e몰·1+1 행사(1개 사면 1개 더)·2개 이상 사면 개당 500원 할인·배송비 2,700원 롯데택배·제주 5,000/도서산간 8,000원·12/22(화) 출발 예정·품절 표기 없음 → 유지 · 출발 문구 12/22(화)로 정정)',
                      '13,000 → 9,900원(23%) · 1+1 행사(1개 사면 1개 더) · 배송비 2,700원 · 12/22(화) 출발 예정'),
 'new-20261217-a22': (' · 12/19 00:12 재확인(web_fetch: G마켓 19,410원 쿠폰가·기존가 29,850원(34%) 유지·공식 바이시유 스타배송·170~210mm(10단위)·블랙/브라운·상품평 3·구매 3·품절 표기 없음 → 유지)', None),
 'new-20261217-a23': (' · 12/19 00:12 재확인(web_fetch: G마켓 40,500원 쿠폰가·기존가 56,900원(28%) 유지·나이키 GTG mall·배송비 3,000원 롯데택배·제주 3,000/도서 6,000원·주말ㆍ공휴일로 12/28(월) 출발 예정·12/29(화)까지 도착 확률 99%·어린이제품 안전인증·품절 표기 없음 → 유지 · 출발·도착 문구 12/28(월) 출발·12/29(화) 도착 99%로 정정)',
                      '56,900 → 40,500원(쿠폰가·28%) · 배송비 3,000원(롯데택배) · 12/28(월) 출발 예정 · 12/29(화) 도착 99%'),
 'new-20261217-a44': (' · 12/19 00:12 재확인(web_fetch: G마켓 34,850원 쿠폰가·기존가 41,000원(15%) 유지·티파타파·무료배송 CJ택배·주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 96%·옵션 01 4팩 34,850원·품절 표기 없음 → 유지)', None),
}
n_gm = 0
for x in d['deals']:
    if x['id'] in GM:
        assert x['checked'] == OLD and x['source'] == 'G마켓', x['id']
        note, cond = GM[x['id']]
        x['sourceNote'] += note
        if cond:
            x['condition'] = cond
        x['checked'] = STAMP
        n_gm += 1
print('gm kept', n_gm)
assert n_gm == 7, n_gm

# ---- 3) 72시간 경과 2건 내리고 같은 기저귀·물티슈 카테고리 새 특가 2건 등록 ----
drop_vals = {x['id']: (x['price'], x['was'], x['addedAt']) for x in d['deals'] if x['id'] in DROP}
assert drop_vals == {'new-20261216-1': (12360, 28720, '2026-12-16T00:12:00+09:00'),
                     'new-20261216-2': (34900, 50900, '2026-12-16T00:12:00+09:00')}, drop_vals
d['deals'] = [x for x in d['deals'] if x['id'] not in DROP]

new_items = [
 {
  "id": "new-20261219-1",
  "name": "앙블랑 아기물티슈 80gsm 네오 네이비 캡형 70매×20팩 (26년 3~9월 제조)",
  "brand": "앙블랑",
  "price": 37900,
  "was": 76000,
  "disc": 50,
  "unitLabel": "1매당",
  "unitValue": 27,
  "unitBase": 1400,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": "76,000 → 37,900원(50%) · 무료배송(제주/도서 3,000원) · 70매×20팩(1,400매)·1매당 27원 · 12/23(수) 이내 도착 99% · 리뷰 174(4.9)",
  "source": "오늘의집",
  "sourceNote": "2026-12-19 00:12 오늘의집 상품 페이지 확인 · 정가 76,000원 → 37,900원(50%) · 80gsm 70매×20팩(1,400매)·1매당 27원 · 무료배송(일반택배, 제주/도서 3,000원) · 12/23(수) 이내 도착 99% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 174 · 26년 3~9월 제조 · 교체 사유: addedAt 72시간 경과(2026-12-16 00:12)한 베베앙 라이트 캡형 물티슈 100매 10팩(new-20261216-1)을 내려 같은 기저귀·물티슈 카테고리의 새 특가로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/3787963",
  "refUrl": "",
  "note": "앙블랑 네오 네이비 80gsm 70매×20팩(1,400매). 50% 할인 37,900원, 1매당 27원. 리뷰 174.",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-427388581572736.jpg?w=1200",
  "addedAt": NOWISO
 },
 {
  "id": "new-20261219-2",
  "name": "킨도 오슬림 에어 팬티형 기저귀 4단계 ~ 7단계 1BOX(4팩)",
  "brand": "킨도",
  "price": 63500,
  "was": 89000,
  "disc": 28,
  "unitLabel": "1팩당",
  "unitValue": 15875,
  "unitBase": 4,
  "unitWord": "팩",
  "badges": ["무료배송"],
  "condition": "89,000 → 63,500원(28%) · 무료배송(제주/도서 5,000원) · 1BOX 4팩 · 12/23(수) 이내 도착 96% · 리뷰 1,504(5.0) · 일회용·수영장기저귀 구매 3위",
  "source": "오늘의집",
  "sourceNote": "2026-12-19 00:12 오늘의집 상품 페이지 확인 · 정가 89,000원 → 63,500원(28%) · 4단계~7단계 1BOX(4팩)·1팩당 15,875원 · 무료배송(일반택배, 제주/도서 5,000원) · 지금 주문 시 12/21(월) 출발·12/23(수) 이내 도착 96% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 1,504 · 최대 10% 카카오페이 결제할인 · 구매 3위 · 교체 사유: addedAt 72시간 경과(2026-12-16 00:12)한 쿠잉 에어드라이 풀커버 팬티형 기저귀 대형 26매 4팩(new-20261216-2)을 내려 같은 기저귀·물티슈 카테고리의 새 특가로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/4137119",
  "refUrl": "",
  "note": "킨도 오슬림 에어 팬티형 4~7단계 1BOX(4팩). 28% 할인 63,500원, 1팩당 15,875원. 리뷰 1,504(5.0).",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧷",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-538769090916480.jpg?w=1200",
  "addedAt": NOWISO
 }
]
ids_now = {x['id'] for x in d['deals']}
urls_now = {x['url'] for x in d['deals']}
for n in new_items:
    assert n['id'] not in ids_now and n['url'] not in urls_now, n['id']
d['deals'] = new_items + d['deals']
assert len(d['deals']) == 100, len(d['deals'])

# ---- 4) 72시간 경과 재확인 ----
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (datetime.datetime.fromisoformat(NOWISO) - a).total_seconds() / 3600
    assert age <= 72, (x['id'], x['addedAt'], age)
print('max age h', max((datetime.datetime.fromisoformat(NOWISO) - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() / 3600 for x in d['deals']))

d['updatedAt'] = NOWISO

# ---- 5) 라이브: 지난 방송 제거(00:12 기준) + 12/26 카카오 2건 보충 ----
cut = datetime.datetime(2026, 12, 19, 0, 12, tzinfo=KST)
removed = [l for l in d['lives'] if datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00') <= cut]
print('lives removed', [(l['id'], l['date'], l['time']) for l in removed])
assert removed == [], removed
assert len(d['lives']) == 167, len(d['lives'])

new_lives = [
 {"id": "lv-20261226-62709", "date": "2026-12-26", "time": "10:00", "platform": "카카오 쇼핑라이브",
  "title": "12/26 신세계푸드 라이브", "tag": "퀴즈+주문인증 이벤트",
  "note": "신세계푸드 · [중앙해장] 서울맛집 양해장국 4팩/사태곰탕 35,900 → 29,900원(16%) · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/62709",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261204102615_591166eb933a44feab735b08a00a5fc4.png?type=thumb&opt=R1080x1080"},
 {"id": "lv-20261226-63053", "date": "2026-12-26", "time": "11:30", "platform": "카카오 쇼핑라이브",
  "title": "[돈시몬 X 티니핑] 소용량 100% 착즙주스 LIVE", "tag": "구매인증 돈시몬 제품 증정",
  "note": "돈시몬 공식몰 · 100% NFC 착즙주스 200ml·125ml 어린이주스 소용량팩(토마토/오렌지/사과/파인애플포도 등) 55,000원 · 무료배송",
  "url": "https://shoppinglive.kakao.com/live/63053",
  "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261215195428_d43e468051404d1c8d8a5cbf8794b4d4.jpg?type=thumb&opt=R1080x1080"}
]
lids = {l['id'] for l in d['lives']}
lurls = {l['url'] for l in d['lives']}
for l in new_lives:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut
    assert l['id'] not in lids and l['url'] not in lurls
d['lives'] = d['lives'] + new_lives
assert len(d['lives']) == 169, len(d['lives'])
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
    assert '2026-12-19' <= l['date'] <= '2026-12-26', l['date']
# 정렬 확인 (날짜·시간)
key = [(l['date'], l['time']) for l in d['lives']]
assert key == sorted(key), 'lives not sorted'

# ---- 6) 보존 필드 확인 ----
for k in ['weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt', 'note']:
    assert d.get(k) == backup.get(k), k
print('preserved fields ok')

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written. deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
print('cats', Counter(x['cat'] for x in d['deals']))
print('sources', Counter(x['source'] for x in d['deals']))
print('checked', Counter(x['checked'] for x in d['deals']))
print('lives by date', Counter(l['date'] for l in d['lives']))
ids = [x['id'] for x in d['deals']]; urls = [x['url'] for x in d['deals']]
print('dup deal ids', len(ids) - len(set(ids)), 'dup deal urls', len(urls) - len(set(urls)))
lids2 = [l['id'] for l in d['lives']]; lurls2 = [l['url'] for l in d['lives']]
print('dup live ids', len(lids2) - len(set(lids2)), 'dup live urls', len(lurls2) - len(set(lurls2)), 'no image', sum(1 for l in d['lives'] if not l.get('image')))
print('price>=was', sum(1 for x in d['deals'] if x.get('was') and x['price'] >= x['was']))
print('no image deals', sum(1 for x in d['deals'] if not x.get('image')))
