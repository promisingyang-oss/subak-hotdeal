# -*- coding: utf-8 -*-
import json, datetime, re
from collections import Counter

W = '/workspace/subak-hotdeal/work/20261221-1900'
PATH = '/workspace/subak-hotdeal/deals.json'
KST = datetime.timezone(datetime.timedelta(hours=9))

d = json.load(open(PATH, encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1900_1221.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
cands = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
now = datetime.datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
NOWISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('apply start', now.strftime('%Y-%m-%d %H:%M:%S'), 'STAMP', STAMP)
assert now.strftime('%Y-%m-%d') == '2026-12-21' and now.hour == 19, now

targets = json.load(open(W + '/targets.json'))
assert len(targets) == 26 and len(set(targets)) == 26
tset = set(targets)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == 26, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 26}, Counter(x['source'] for x in sel)
assert all(x['checked'] == '2026-12-21 15:05' for x in sel)

# ---- 72시간 규칙: 이번 회차 도래 2건 (new-20261218-7 · new-20261218-8) ----
expired = [x for x in d['deals'] if (now - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', [(x['id'], x['cat']) for x in expired])
assert [x['id'] for x in expired] == ['new-20261218-7', 'new-20261218-8'], [x['id'] for x in expired]
for o in sorted(d['deals'], key=lambda x: x['addedAt'])[:6]:
    print('  next', o['id'], o['addedAt'], round((now - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---- 순환 점검 26건 (오늘의집) — 유지 26 ----
kept = 0
for x in sel:
    i = x['id']
    v = ver[i]
    assert str(v['status']) == '200', (i, v)
    live = int(v['price']); reg = int(v['reg']) if v['reg'] else None
    assert live == x['price'], (i, live, x['price'])
    assert reg == x['was'], (i, reg, x['was'])
    calc = (reg - live) / reg * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], calc)
    assert v['sold'] == 'false' and v['buy'] == 'true', (i, v)
    assert v['sold_word'] is False, (i, v)
    x['sourceNote'] += (' · 12/21 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)'
                        '·구매가능(isBuyable true)·리뷰 %s) → 유지'
                        % (STAMP[11:], format(live, ','), format(reg, ','), x['disc'], v['rev']))
    x['checked'] = STAMP
    kept += 1
assert kept == 26, kept
print('ohou kept', kept)

# ---- 교체 1: new-20261218-7(72시간 경과) → new-20261221-12 한스웰 시치미 쓱 데일리 엠보싱 물티슈 100매 10팩 ----
c = cands['2070133']
assert c['price'] == 11900 and c['was'] == 22900 and c['disc'] == 48, c
assert c['isSoldOut'] is False and c['isBuyable'] is True and c['soldout_word'] is False, c
assert c['isSelling'] is True and c['isFreeDelivery'] is True, c
assert c['img_status'] == 200 and c['img_size'] == [1000, 1000], c
new_wipe = {
    "id": "new-20261221-12",
    "name": "한스웰 시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩 EWG 올그린 저자극 레이온",
    "brand": "한스웰",
    "price": 11900,
    "was": 22900,
    "disc": 48,
    "unitLabel": "1매당",
    "unitValue": 12,
    "unitBase": 1000,
    "unitWord": "매",
    "badges": ["무료배송"],
    "condition": "22,900 → 11,900원(48%) · 무료배송(제주 3,000원·도서산간 5,000원) · 100매×10팩(1,000매)·1매당 12원 · 520g·프리미엄 엠보싱원단 50gsm · 지금 주문 시 내일 출발 · 12/23(수) 이내 도착 92% · 리뷰 147(4.9) · 구매 TOP 50 물티슈",
    "source": "오늘의집",
    "sourceNote": ("2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 22,900원 → 11,900원(48%%) · 시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩"
                   " (EWG 올그린 저자극 레이온·520g·프리미엄 엠보싱원단 50gsm) · 무료배송(제주 3,000원·도서산간 5,000원)"
                   " · 지금 주문 시 내일 출발·12/23(수) 이내 도착 92%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)"
                   " · 평점 4.9·리뷰 147·스크랩 146·구매 TOP 50 물티슈 순위"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: addedAt 72시간 경과(2026-12-18 18:10)한 베베앙 아기물티슈 [오늘의집 단독] 오늘에 캡형 100매 10팩(new-20261218-7)을 내려 같은 기저귀·물티슈 카테고리의 새 특가로 대체 등록") % STAMP,
    "checked": STAMP,
    "url": "https://store.ohou.se/goods/2070133",
    "refUrl": "",
    "note": "한스웰 시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩(EWG 올그린 저자극 레이온). 48% 할인 11,900원, 1매당 12원, 무료배송, 리뷰 147(4.9).",
    "ages": ["infant", "toddler"],
    "cat": "기저귀·물티슈",
    "emoji": "🧻",
    "image": c['og_image'],
    "addedAt": NOWISO,
}
idx = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261218-7')
old_w = d['deals'][idx]
d['deals'][idx] = new_wipe
print('replaced', old_w['id'], '->', new_wipe['id'], 'at index', idx)

# ---- 교체 2: new-20261218-8(72시간 경과) → new-20261221-13 서울우유 멸균우유 200mlx48개 ----
c = cands['3858922']
assert c['price'] == 37570 and c['was'] == 52900 and c['disc'] == 28, c
assert c['isSoldOut'] is False and c['isBuyable'] is True and c['soldout_word'] is False, c
assert c['isSelling'] is True and c['isFreeDelivery'] is True, c
assert c['img_status'] == 200 and c['img_size'] == [1000, 1000], c
new_milk = {
    "id": "new-20261221-13",
    "name": "서울우유 멸균우유 200mlx48개",
    "brand": "서울우유",
    "price": 37570,
    "was": 52900,
    "disc": 28,
    "unitLabel": "1팩당",
    "unitValue": 783,
    "unitBase": 48,
    "unitWord": "팩",
    "badges": ["무료배송"],
    "condition": "52,900 → 37,570원(28%) · 무료배송(제주도/도서산간 7,000원) · 200ml×48개 · 1팩당 783원 · 지금 주문 시 내일 출발 · 12/23(수) 이내 도착 84% · 리뷰 695(4.9) · 구매 TOP 50 우유·두유",
    "source": "오늘의집",
    "sourceNote": ("2026-12-21 %s 오늘의집 상품 페이지 확인 · 정가 52,900원 → 37,570원(28%%) · 서울우유 멸균우유 200ml×48개(1팩당 783원)"
                   " · 무료배송(제주도/도서산간 7,000원) · 지금 주문 시 내일 출발·12/23(수) 이내 도착 84%%"
                   " · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·평점 4.9·리뷰 695·스크랩 328·구매 TOP 50 우유·두유 순위"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: addedAt 72시간 경과(2026-12-18 18:10)한 매일두유 고단백+고단백 검은콩 혼합구성 190ml 총 48팩(new-20261218-8)을 내려 같은 음료·유제품 카테고리의 새 특가로 대체 등록") % STAMP,
    "checked": STAMP,
    "url": "https://store.ohou.se/goods/3858922",
    "refUrl": "",
    "note": "서울우유 멸균우유 200ml 48개(1팩당 783원). 28% 할인 37,570원, 무료배송, 리뷰 695(4.9).",
    "ages": ["family", "kids"],
    "cat": "음료·유제품",
    "emoji": "🥛",
    "image": c['og_image'],
    "addedAt": NOWISO,
}
idx = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261218-8')
old_m = d['deals'][idx]
d['deals'][idx] = new_milk
print('replaced', old_m['id'], '->', new_milk['id'], 'at index', idx)

# ---- 라이브: 지난 방송 제거 & 신규 보충 ----
removed = []
for l in list(d['lives']):
    dt = datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)
    if dt <= now:
        removed.append((l['id'], l['date'], l['time'], l['platform'], l['title'][:40]))
        d['lives'].remove(l)
print('lives removed', len(removed))
for r in sorted(removed, key=lambda r: (r[1], r[2], r[0])):
    print('  ', r)
expected_removed = ['lv-20261221-2123549', 'lv-20261221-2085304', 'lv-20261221-2094464', 'lv-20261221-2121789', 'lv-20261221-2132548', 'lv-20261221-63137']
assert sorted(r[0] for r in removed) == sorted(expected_removed), removed

new_live = {
    "id": "lv-20261221-63241",
    "date": "2026-12-21",
    "time": "20:00",
    "platform": "카카오 쇼핑라이브",
    "title": "[첫출하] 달달한 황금향 중과 맛없으면 반품! 만원대",
    "tag": "라이브 구매시 무료 사이즈업",
    "note": "땡이아빠 땡마켓 · [맛 없으면 환불] 제주 하우스 만감류 5종 한라봉 천혜향 홍매향 황금향 레드향 38,900원 → 9,900원(톡딜 74%%) · 무료배송 · 식품 (12/21 %s 카카오 캘린더 12/21 식품 탭 신규 확인)" % STAMP[11:],
    "url": "https://shoppinglive.kakao.com/live/63241",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261221184806_19eaca1eaae846108adcc53d9035df21.jpg?type=thumb&opt=R1080x1080",
}
assert not any(l['id'] == new_live['id'] or l['url'] == new_live['url'] for l in d['lives']), new_live['id']
d['lives'].append(new_live)
d['lives'].sort(key=lambda l: (l['date'], l['time'], l['id']))

assert len(d['lives']) == 125, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
past = [l for l in d['lives'] if datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST) <= now]
assert not past, past
assert all('2026-12-21' <= l['date'] <= '2026-12-28' for l in d['lives'])
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('earliest live now:', earliest['id'], earliest['date'], earliest['time'], earliest['title'][:50])

# ---- 보존 필드 ----
for k in ('weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt',
          'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt'):
    assert d[k] == backup[k], k

d['updatedAt'] = NOWISO

# ---- 최종 검증 ----
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    a = datetime.datetime.fromisoformat(x['addedAt'])
    assert (now - a).total_seconds() / 3600 < 72, (x['id'], x['addedAt'])
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'], round((x['was'] - x['price']) / x['was'] * 100))
print('checked dist:', dict(sorted(Counter(x['checked'] for x in d['deals']).items())))
print('cats:', dict(sorted(Counter(x['cat'] for x in d['deals']).items(), key=lambda kv: -kv[1])))
print('sources:', dict(Counter(x['source'] for x in d['deals'])))
print('lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('lives date dist:', dict(sorted(Counter(l['date'] for l in d['lives']).items())))
print('lives platform:', dict(Counter(l['platform'] for l in d['lives'])))

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('written', NOWISO, STAMP)
