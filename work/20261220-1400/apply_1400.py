import json, datetime
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261220-1400'
PATH = '/workspace/subak-hotdeal/deals.json'
d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1400_1220.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
cand = json.load(open(W + '/cand_ohou_verify.json', encoding='utf-8'))['1844664']
img = json.load(open(W + '/imgcheck.json', encoding='utf-8'))['1844664']
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)

targets = set(json.load(open(W + '/targets.json')))
sel = [x for x in d['deals'] if x['id'] in targets]
assert len(sel) == 25, len(sel)

# ---- 72시간 규칙 ----
EXPIRE_AT = datetime.datetime.fromisoformat('2026-12-17T13:08:00+09:00')
expired = [x for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) == EXPIRE_AT]
exp_ids = sorted(x['id'] for x in expired)
print('expired candidates:', exp_ids, 'elapsed_h', (now - EXPIRE_AT).total_seconds() / 3600)
assert exp_ids == ['new-20261217-c7'], exp_ids
assert (now - EXPIRE_AT).total_seconds() >= 72 * 3600, 'not yet 72h'
# other deals must not be older than 72h
old = [x['id'] for x in d['deals'] if datetime.datetime.fromisoformat(x['addedAt']) < now - datetime.timedelta(hours=72)]
assert old == ['new-20261217-c7'], old

# ---- 25건 순환 점검 ----
kept = 0
for x in sel:
    i = x['id']
    assert x['checked'] in ('2026-12-20 11:12', '2026-12-20 11:21'), (i, x['checked'])
    assert x['source'] == '오늘의집', (i, x['source'])
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    assert abs((reg - live) / reg * 100 - x['disc']) < 1.0, (i, x['disc'])
    note = (' · 12/20 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
            '·구매가능(isBuyable true)·리뷰 %s) → 유지'
            % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['sourceNote'] += note
    x['checked'] = STAMP
    kept += 1
assert kept == 25, kept
print('kept', kept)

# ---- c7 -> new-20261220-c6 교체 ----
assert cand['status'] == 200 and cand['isSoldOut'] is False and cand['isBuyable'] is True and cand['soldword'] is False
assert int(cand['price']) == 8800 and int(cand['listPrice']) == 35900
assert abs((1 - 8800 / 35900) * 100 - 75) < 1.0
assert img['status'] == 200 and min(img['w'], img['h']) >= 640, img
GID = '1844664'
assert GID not in json.dumps([x['url'] for x in d['deals'] if x['id'] != 'new-20261217-c7'])
assert '토마토' not in ' '.join(x['name'] for x in d['deals'] if x['id'] != 'new-20261217-c7')

new_deal = {
    "id": "new-20261220-c6",
    "name": "맛꾼 [산지직송] 스테비아 스윗마토 / 싱싱탱탱 대추방울 토마토 2kg",
    "brand": "맛꾼",
    "price": 8800,
    "was": 35900,
    "disc": 75,
    "unitLabel": "100g당",
    "unitValue": 440,
    "unitBase": 2000,
    "unitWord": "g",
    "badges": ["무료배송"],
    "condition": "35,900 → 8,800원(75%) · 무료배송(제주/도서산간 배송 불가) · 2kg · 100g당 440원 · 12/23(수) 이내 도착 80% · 평점 4.6 · 리뷰 5,537",
    "source": "오늘의집",
    "sourceNote": ("%s 오늘의집 상품 페이지 확인 · 정가 35,900원 → 8,800원(75%%) · 무료배송(제주도/도서산간 지역 배송 불가) · "
                   "옵션: (한정수량100개)대추 방울토마토 2kg 소과(4~5번과) / 대추 방울토마토 2kg 로얄과(1~3번과) / 스테비아 스윗마토 2kg(500g×4팩) · "
                   "100g당 440원 · 12/23(수) 이내 도착 80%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.6·리뷰 5,537(스타일링샷 2,899) · "
                   "이미지 640×640 HTTP 200 확인 · 교체 사유: addedAt 72시간 경과(2026-12-17 13:08) 상품 대체 등록" % STAMP),
    "checked": STAMP,
    "url": "https://store.ohou.se/goods/" + GID,
    "refUrl": "",
    "note": "맛꾼 산지직송 스테비아 스윗마토/대추방울 토마토 2kg. 75% 할인 8,800원, 100g당 440원, 리뷰 5,537(4.6).",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🍅",
    "image": cand['ogimg'],
    "addedAt": NOWISO,
}
idx = [i for i, x in enumerate(d['deals']) if x['id'] == 'new-20261217-c7'][0]
d['deals'][idx] = new_deal
print('replaced c7 at index', idx, '->', new_deal['id'])

# ---- 라이브: 지난 방송 제거 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed), removed)
assert len(d['lives']) == 155, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past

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
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(Counter(x['cat'] for x in d['deals'])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
