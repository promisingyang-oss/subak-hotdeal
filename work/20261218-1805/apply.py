import json, datetime

W = '/workspace/subak-hotdeal/work/20261218-1805'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
OLD = '2026-12-18 14:10'
STAMP = '2026-12-18 18:10'
NOWISO = '2026-12-18T18:10:00+09:00'
KST = datetime.timezone(datetime.timedelta(hours=9))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1805_1218.json', encoding='utf-8'))

# ---- 1) deals: 24건 재확인 유지 (25건 중 b16 1건 가격 인상 → 교체) ----
DROP_DEAL = {'new-20261217-b16'}   # 20,800 -> 25,900 (42% -> 28%)
n_ok = 0
for x in d['deals']:
    if x.get('checked') != OLD:
        continue
    v = ver[x['id']]
    assert v['status'] == 200 and v['sold'] == 'false' and v['buy'] == 'true', (x['id'], v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    if x['id'] in DROP_DEAL:
        assert live == 25900 and reg == 36000 and x['price'] == 20800, (x['id'], live, reg, x['price'])
        continue
    assert live == x['price'], (x['id'], live, x['price'])
    if x.get('was') is None:
        assert reg in (None, live), (x['id'], reg, live)
        note_txt = (' · 12/18 18:10 재확인(오늘의집 %s원 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s → 유지)' % (format(live, ','), v['rev']))
    else:
        assert reg == x['was'], (x['id'], reg, x['was'])
        disc = x['disc']
        assert abs((reg - live) / reg * 100 - disc) < 1.0, (x['id'], disc)
        note_txt = (' · 12/18 18:10 재확인(오늘의집 %s원·정가 %s원(%d%%) 유지·재고 있음(isSoldOut false)'
                    '·구매가능(isBuyable true)·리뷰 %s → 유지)'
                    % (format(live, ','), format(reg, ','), disc, v['rev']))
    x['sourceNote'] += note_txt
    x['checked'] = STAMP
    n_ok += 1
print('deals kept+rechecked', n_ok)
assert n_ok == 24, n_ok

# ---- 2) 교체 2건 ----
drop_ids = ['new-20261215-2', 'new-20261217-b16']
dropped = [x for x in d['deals'] if x['id'] in drop_ids]
assert len(dropped) == 2, [x['id'] for x in dropped]
d['deals'] = [x for x in d['deals'] if x['id'] not in drop_ids]

new_items = [
 {
  "id": "new-20261218-7",
  "name": "베베앙 아기물티슈 [오늘의집 단독] 오늘에 캡형 100매 10",
  "brand": "베베앙 아기물티슈",
  "price": 8900,
  "was": 28800,
  "disc": 69,
  "unitLabel": "1매당",
  "unitValue": 9,
  "unitBase": 1000,
  "unitWord": "매",
  "badges": ["무료배송"],
  "condition": "28,800 → 8,900원(69%) · 무료배송(제주/도서 3,000원) · 100매×10팩(1,000매) · 지금 주문 시 12/21(월) 출발 · 12/22(화) 이내 도착 90% · 리뷰 12,030(4.8)",
  "source": "오늘의집",
  "sourceNote": "2026-12-18 18:10 오늘의집 상품 페이지 확인 · 정가 28,800원 → 8,900원(69%) · 100매×10팩(1,000매)·1매당 9원 · 무료배송(일반택배, 제주/도서 3,000원) · 지금 주문 시 12/21(월) 출발·12/22(화) 이내 도착 90% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.8·리뷰 12,030 · 최대 10% 카카오페이 결제할인 · 교체 사유: addedAt 72시간 경과(2026-12-15 17:12)한 bambo 밤보그린 기저귀 2단계 밴드형 30매×6팩(new-20261215-2)을 내려 같은 기저귀·물티슈 카테고리의 새 특가로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/2431516",
  "refUrl": "",
  "note": "베베앙 오늘에 캡형 100매 10팩. 69% 할인 8,900원, 1매당 9원. 리뷰 12,030.",
  "ages": ["infant", "toddler"],
  "cat": "기저귀·물티슈",
  "emoji": "🧻",
  "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/169881627981116305.jpg?w=1200",
  "addedAt": NOWISO
 },
 {
  "id": "new-20261218-8",
  "name": "매일두유 고단백+고단백 검은콩 혼합구성 190ml 총 48팩",
  "brand": "매일유업",
  "price": 34900,
  "was": 79200,
  "disc": 55,
  "unitLabel": "1팩당",
  "unitValue": 727,
  "unitBase": 48,
  "unitWord": "팩",
  "badges": ["무료배송"],
  "condition": "79,200 → 34,900원(55%) · 무료배송(제주/도서 5,000원) · 190ml 48팩(24팩+24팩) · 지금 주문 시 12/21(월) 출발 · 12/22(화) 이내 도착 90% · 리뷰 506(5.0)",
  "source": "오늘의집",
  "sourceNote": "2026-12-18 18:10 오늘의집 상품 페이지 확인 · 정가 79,200원 → 34,900원(55%) · 190ml 48팩(24팩+24팩)·1팩당 727원 · 무료배송(일반택배, 제주/도서 5,000원) · 지금 주문 시 12/21(월) 출발·12/22(화) 이내 도착 90% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 5.0·리뷰 506 · 가공두유 · 교체 사유: 오가닉디노 NFC 100% 감귤 착즙주스 제주디노 100ml 20팩(new-20261217-b16)이 20,800원→25,900원(42%→28%) 인상돼 내려 같은 음료·유제품 카테고리의 새 특가로 대체 등록",
  "checked": STAMP,
  "url": "https://store.ohou.se/goods/4101716",
  "refUrl": "",
  "note": "매일두유 고단백+고단백 검은콩 190ml 48팩. 55% 할인 34,900원, 1팩당 727원.",
  "ages": ["family"],
  "cat": "음료·유제품",
  "emoji": "🥛",
  "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-576329056440384.jpg?w=1200",
  "addedAt": NOWISO
 }
]
# 중복 확인
ids_now = {x['id'] for x in d['deals']}
urls_now = {x['url'] for x in d['deals']}
for n in new_items:
    assert n['id'] not in ids_now and n['url'] not in urls_now, n['id']
d['deals'] = new_items + d['deals']
assert len(d['deals']) == 100, len(d['deals'])
d['updatedAt'] = NOWISO

# ---- 3) lives: 18:04 이전 방송 3건 제거 ----
cut = datetime.datetime(2026, 12, 18, 18, 4, tzinfo=KST)
removed_lives = []
keep_lives = []
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    if dt <= cut:
        removed_lives.append(l)
    else:
        keep_lives.append(l)
print('lives removed', [(l['id'], l['date'], l['time'], l['title'][:30]) for l in removed_lives])
assert sorted(l['id'] for l in removed_lives) == sorted(['lv-20261218-63049', 'lv-20261218-1800', 'lv-20261218-63121'])
d['lives'] = keep_lives
assert len(d['lives']) == 171, len(d['lives'])
# 남은 라이브 중 지난 방송 0
for l in d['lives']:
    dt = datetime.datetime.fromisoformat(l['date'] + 'T' + l['time'] + ':00+09:00')
    assert dt > cut, (l['id'], l['date'], l['time'])
# 날짜 범위 확인
for l in d['lives']:
    assert '2026-12-18' <= l['date'] <= '2026-12-25', l['date']

# ---- 4) weekend/gonggu 등 나머지 필드 보존 확인 ----
for k in ['weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt', 'note']:
    assert d.get(k) == backup.get(k), k
print('preserved fields ok')

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written. deals', len(d['deals']), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
from collections import Counter
print('cats', Counter(x['cat'] for x in d['deals']))
print('sources', Counter(x['source'] for x in d['deals']))
print('checked', Counter(x['checked'] for x in d['deals']))
