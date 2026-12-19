import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261219-2200'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2200_1219.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
OLD = '2026-12-19 18:04'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-19' and now.hour == 22, now

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 1) 오늘의집 11건 ----
n = 0
for x in sel:
    if x['source'] != '오늘의집':
        continue
    assert x['checked'] == OLD, x['id']
    v = ver[x['id']]
    assert str(v['status']) == '200', (x['id'], v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (x['id'], live, x['price'])
    if x['was'] is not None:
        assert reg == x['was'], (x['id'], reg, x['was'])
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc, (reg - live) / reg * 100)
    note = (' · 12/19 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s → 유지)'
            % (STAMP[11:], format(live, ','), format(reg, ',') if reg else '-',
               x['disc'] if x['disc'] is not None else '-', v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('ohou kept', n)
assert n == 11, n

# ---- 2) 29CM 10건 ----
n = 0
for x in sel:
    if x['source'] != '29CM':
        continue
    assert x['checked'] == OLD, x['id']
    r = v29[x['id']]
    assert r.get('imp') and r.get('price_raw'), (x['id'], r)
    live = int(r['price_raw'].replace(',', '').replace('원', '').strip())
    assert live == x['price'], (x['id'], live, x['price'])
    strike = r.get('strike') or []
    reg = int(strike[0].replace(',', '').replace('원', '')) if strike else x['was']
    assert reg == x['was'], (x['id'], reg, x['was'])
    if x['id'] == 'new-20261217-a5':
        note = (' · 12/19 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·일부 사이즈 일시품절(90·150), '
                '100~140 판매중·상품 판매중) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    else:
        note = (' · 12/19 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%d%%) 유지·품절 표기 없음) → 유지'
                % (STAMP[11:], format(live, ','), format(reg, ','), x['disc']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    n += 1
print('29cm kept', n)
assert n == 10, n

# ---- 3) G마켓 4건 (web_fetch 확인) ----
GM = {
 'new-20261218-4': " · 12/19 %s 재확인(web_fetch: G마켓 20,930원 쿠폰가·기존가 93,000원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)" % STAMP[11:],
 'new-20261218-5': " · 12/19 %s 재확인(web_fetch: G마켓 13,430원 쿠폰가·기존가 59,600원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 안전인증·상품평 0개·품절 표기 없음 → 유지)" % STAMP[11:],
 'new-20261218-6': " · 12/19 %s 재확인(web_fetch: G마켓 42,830원 쿠폰가·기존가 61,000원(29%%) 유지·롯데백화점·블랙야크키즈 폴라 ABKSHW4907(180~240mm)·무료배송·12/22(화) 출발 예정·12/23(수)까지 도착 확률 99%%·상품평 0개·품절 표기 없음 → 유지)" % STAMP[11:],
 'new-20261217-c1': " · 12/19 %s 재확인(web_fetch: G마켓 9,300원 쿠폰가·기존가 41,300원(77%%) 유지·페이퍼플레인키즈·무료배송 한진택배·오늘출발 주말ㆍ공휴일로 12/21(월) 출발 예정·12/22(화)까지 도착 확률 94%%·12/23(수) 99%%·제주도/도서산간 3,000원·어린이제품 공급자적합성확인·상품평 0개·품절 표기 없음 → 유지)" % STAMP[11:],
}
n = 0
for x in sel:
    if x['source'] != 'G마켓':
        continue
    assert x['id'] in GM and x['checked'] == OLD, x['id']
    x['sourceNote'] += GM[x['id']]
    x['checked'] = STAMP
    n += 1
print('gm kept', n)
assert n == 4, n
assert n + 11 + 10 == 25

# ---- 4) 라이브: 지난 방송(<= now) 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(removed) == 0, removed
assert len(d['lives']) == 157, len(d['lives'])

# ---- 5) 보존 필드 확인 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

# ---- 6) 72시간 경과 → 교체 2건 ----
expired = []
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    age = (now - a).total_seconds() / 3600
    if age >= 72:
        expired.append((x['id'], x['addedAt'], round(age, 2)))
print('expired >=72h:', expired)
assert sorted(e[0] for e in expired) == ['new-20261216-3', 'new-20261216-4'], expired

drop_ids = ['new-20261216-3', 'new-20261216-4']
dropped = [x for x in d['deals'] if x['id'] in drop_ids]
assert len(dropped) == 2
d['deals'] = [x for x in d['deals'] if x['id'] not in drop_ids]

new_items = [
 {
  "id": "new-20261219-3",
  "name": "꿈토리 뉴 넉넉한 점프 엠보싱 캡형 55gsm 100매 10팩",
  "brand": "꿈토리",
  "price": 8900,
  "was": 14900,
  "disc": 40,
  "unitLabel": "1매당",
  "unitValue": 9,
  "unitBase": 1000,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": "14,900 → 8,900원(40%) · 무료배송(제주/도서 7,000원) · 100매×10팩(1,000매)·1매당 9원 · 지금 주문 시 12/21(월) 출발 · 12/23(수) 이내 도착 90% · 리뷰 14,287(4.7)",
  "source": "오늘의집",
  "sourceNote": "2026-12-19 " + STAMP[11:] + " 오늘의집 상품 페이지 확인 · 정가 14,900원 → 8,900원(40%) · 55gsm 엠보싱 캡형 100매×10팩(1,000매)·1매당 9원 · 무료배송(일반택배, 제주/도서산간 7,000원) · 지금 주문 시 12/21(월) 출발·12/23(수) 이내 도착 90% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.7·리뷰 14,287 · 물티슈 랭킹 22위 · 최대 5% 쿠폰 · 교체 사유: addedAt 72시간 경과(2026-12-16 21:11)한 시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩(new-20261216-3, 11,900원·1매당 12원)을 내려 같은 기저귀·물티슈 카테고리의 더 저렴한 새 특가(8,900원·1매당 9원)로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/819647",
  "refUrl": "",
  "note": "꿈토리 뉴 넉넉한 점프 엠보싱 캡형 100매 10팩. 40% 할인 8,900원, 1매당 9원. 리뷰 14,287(4.7).",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/164316159571512927.jpg?w=1200",
  "addedAt": NOWISO
 },
 {
  "id": "new-20261219-4",
  "name": "남양유업 임페리얼XO 골드 800g 1단계 2단계 3단계 6개입",
  "brand": "남양유업",
  "price": 123440,
  "was": 174000,
  "disc": 29,
  "unitLabel": "1캔당",
  "unitValue": 20573,
  "unitBase": 6,
  "unitWord": "캔",
  "badges": ["무료배송"],
  "condition": "174,000 → 123,440원(29%) · 무료배송(제주/도서 3,000원) · 800g×6캔(1캔당 20,573원) · 6개월 무이자할부 · 지금 주문 시 12/21(월) 출발 · 12/23(수) 이내 도착 87% · 리뷰 100(5.0)",
  "source": "오늘의집",
  "sourceNote": "2026-12-19 " + STAMP[11:] + " 오늘의집 상품 페이지 확인 · 정가 174,000원 → 123,440원(29%) · 800g×6캔(1캔당 20,573원) · 무료배송(일반택배, 제주/도서산간 3,000원) · 지금 주문 시 12/21(월) 출발·12/23(수) 이내 도착 87% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 100 · 분유 랭킹 6위 · 옵션: 1단계 / 2단계 / 3단계 / A/F · 6개월 무이자할부 · 교체 사유: addedAt 72시간 경과(2026-12-16 21:11)한 남양유업 첫 100일 분유 산양/아이엠마더/임페리얼OX 택1 360g 3개입(new-20261216-4, 27,240원)을 내려 같은 분유·이유식 카테고리의 새 특가로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/4227549",
  "refUrl": "",
  "note": "남양 임페리얼XO 골드 800g 6캔(1·2·3단계·A/F 선택). 29% 할인 123,440원, 1캔당 20,573원. 리뷰 100(5.0).",
  "ages": ["infant", "toddler"],
  "cat": "분유·이유식",
  "emoji": "🍼",
  "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/27831695/1789469102631.jpg?w=1200",
  "addedAt": NOWISO
 }
]
ids_now = {x['id'] for x in d['deals']}
urls_now = {x['url'] for x in d['deals']}
names_now = {x['name'] for x in d['deals']}
for ni in new_items:
    assert ni['id'] not in ids_now and ni['url'] not in urls_now and ni['name'] not in names_now, ni['id']
d['deals'] = new_items + d['deals']
assert len(d['deals']) == 100, len(d['deals'])

# ---- 7) updatedAt ----
d['updatedAt'] = NOWISO

# ---- 8) 검증 ----
deals = d['deals']
assert len(deals) == 100
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert all(x['image'] for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
for x in deals:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
print('checked dist:', dict(sorted(Counter(x['checked'] for x in deals).items())))
print('cats:', dict(Counter(x['cat'] for x in deals)))
print('sources:', dict(Counter(x['source'] for x in deals)))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))
print('oldest addedAt:', sorted((x['addedAt'], x['id']) for x in deals)[:3])

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

print('written', NOWISO, STAMP)
