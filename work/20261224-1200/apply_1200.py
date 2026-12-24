# -*- coding: utf-8 -*-
import json, datetime, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1200'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 12, 10, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1200_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 08:11 group, 25 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-24 08:11' for x in sel)
assert all(x['source'] == '오늘의집' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 08:11']
assert len(group) == 25 and group == targets, group

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert set(overdue) == {'new-20261221-5', 'new-20261221-6'}, overdue
# next due soon after: new-20261221-7..10 at 13:12 (not due yet)
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 2 * 3600]
print('next due <=2h:', soon)

# ---------- 3) verify 25 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    kept.append(i)
assert len(kept) == 25
print('kept verified:', len(kept))

# update sourceNote + checked for kept targets
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = '12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ','))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace 72h overdue items (same category, no duplicates) ----------
# new-20261221-5 (유아용품) -> new-20261224-6 (타카타카 방수매트리스커버, 오늘의집 107013)
old5 = next(x for x in d['deals'] if x['id'] == 'new-20261221-5')
assert old5['cat'] == '유아용품' and old5['source'] == '오늘의집'
new6 = {
    "id": "new-20261224-6",
    "name": "타카타카 new39컬러 유아KC인증 솔리드/스트라이프패턴 WP워터쉴드 방수매트리스커버 13사이즈",
    "brand": "타카타카",
    "price": 9900, "was": 23900, "disc": 58,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["무료배송"],
    "condition": "23,900 → 9,900원(58%) · 무료배송(제주도/도서산간 5,000원) · 13사이즈·39컬러 · 유아KC인증 · 방수매트리스커버 1장 · 이면 PU방수코팅 · 12/29(화) 이내 도착 90% · 리뷰 102,596(4.8)",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 23,900원 → 9,900원(58%%) · 타카타카 new39컬러 유아KC인증 솔리드/스트라이프패턴 WP워터쉴드 방수매트리스커버 13사이즈(구성 방수매트리스커버 1장·윗면 WP울트라파인화이바(폴리에스터 100%%)·이면 PU방수코팅·측면 울트라파인화이바·13사이즈·39컬러) · 무료배송(제주도/도서산간 5,000원) · 12/29(화) 이내 도착 예정 90%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 4.8·리뷰 102,596 · 이미지 og:image HTTP 200·750×750(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 12:10)한 슈너글 국민 아기욕조(온도감지 배수플러그)(new-20261221-5)를 내려 같은 유아용품 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/107013",
    "refUrl": "",
    "note": "타카타카 유아KC인증 방수매트리스커버(13사이즈·39컬러). 58% 할인 9,900원, 무료배송, 리뷰 102,596(4.8).",
    "ages": ["infant", "toddler"],
    "cat": "유아용품",
    "emoji": "🛏️",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571050813681792.jpg?w=1200",
    "addedAt": STAMP,
}
# new-20261221-6 (기저귀·물티슈) -> new-20261224-7 (아망떼 볼드 75gsm 72매 20팩, 오늘의집 3167470)
old6 = next(x for x in d['deals'] if x['id'] == 'new-20261221-6')
assert old6['cat'] == '기저귀·물티슈' and old6['source'] == '오늘의집'
new7 = {
    "id": "new-20261224-7",
    "name": "아망떼물티슈 부드럽고 두꺼운 대용량 물티슈 볼드 75gsm 고평량 72매 20팩",
    "brand": "아망떼물티슈",
    "price": 31900, "was": 79000, "disc": 59,
    "unitLabel": "1매당", "unitValue": 22, "unitBase": 1440, "unitWord": "매",
    "badges": ["무료배송"],
    "condition": "79,000 → 31,900원(59%) · 무료배송(제주도/도서산간 8,000원) · 72매×20팩(1,440매)·1매당 22원 · 75gsm·1팩당 445g · 평일 14:00까지 결제 시 오늘 출발 · 12/30(수) 이내 도착 99% · 리뷰 1,240(4.8)",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 79,000원 → 31,900원(59%%) · 아망떼물티슈 부드럽고 두꺼운 대용량 물티슈 볼드 75gsm 고평량 72매 20팩(75gsm·72매×20팩=1,440매·1팩당 445g·1매당 22원) · 무료배송(제주도/도서산간 8,000원) · 평일 14:00까지 결제 시 오늘 출발·12/30(수) 이내 도착 예정 99%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 4.8·리뷰 1,240 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 12:10)한 디어커스 일장백 빅사이즈 캡형 무향 엠보싱 도톰한 아기물티슈 80매 10팩(new-20261221-6)을 내려 같은 기저귀·물티슈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3167470",
    "refUrl": "",
    "note": "아망떼 볼드 고평량 아기물티슈 75gsm 72매×20팩(1,440매, 1매당 22원). 59% 할인 31,900원, 무료배송, 리뷰 1,240(4.8).",
    "ages": ["infant", "toddler"],
    "cat": "기저귀·물티슈",
    "emoji": "🧻",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-361954173214784.jpg?w=1200",
    "addedAt": STAMP,
}
for new in (new6, new7):
    assert abs(round((1 - new['price'] / new['was']) * 100) - new['disc']) <= 1, new['id']
    assert new['id'] not in {x['id'] for x in d['deals']}
    assert new['url'] not in {x['url'] for x in d['deals']}
    assert new['name'] not in {x['name'] for x in d['deals']}
assert round(new7['price'] / new7['unitBase']) == new7['unitValue']
idx5 = next(i for i, x in enumerate(d['deals']) if x['id'] == 'new-20261221-5')
d['deals'][idx5] = new6
idx6 = next(i for i, x in enumerate(d['deals']) if x['id'] == 'new-20261221-6')
d['deals'][idx6] = new7
print('replaced new-20261221-5 -> new-20261224-6 ; new-20261221-6 -> new-20261224-7')

# ---------- 5) lives ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
# earliest live
print('earliest live:', min(d['lives'], key=live_dt)['id'], min(live_dt(l) for l in d['lives']))

new_lives = [
    {
        "id": "lv-20261229-2088976",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]레드루트 네이버 단독향 런칭 세탁세제 특가 LIVE",
        "tag": "최대 56% · 네이버 단독향 올데이런드리 1,000원 중복 할인 쿠폰 · 알림받기 10% 최대 3만원 장바구니 쿠폰",
        "note": "레드루트 · 올데이런드리 세탁세제 1L / 섬유유연제 1L 네이버 단독향(탑 프루츠·미들 플로럴 우디·베이스 머스크 우디) 최대 56%% 할인 · 식물 유래 세정성분 100%%·2중 효소·저자극 중성세제 · 알림받기 10%% 최대 3만원 장바구니 쿠폰(10만원 이상 구매 시)·네이버 멤버십 4%% 적립·슈퍼적립 상품 최대 10%% 추가 적립 · 구매인증 선착순 10명 레드루트 주방세제 1P·6명 네이버페이 5천원 쿠폰·소통왕 3명 메가커피 아메리카노 쿠폰 · 상품 17종 (12/24 %s 네이버 캘린더 12/29 키즈 신규 확인 · 예고 포스터 판독)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2088976",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfMTQ5/MDAxNzk4MDc0NDE5NDk4.yAcD8CEW5jLDnY_BNSr2q-MnXi2ecDomQvE-e0k5wvsg.8XHTA23bGgjZtOpUZ7UHm-GjeN5M18tKLKlJ9jEnH0kg.PNG/image.png?type=w600_q90",
    },
]
for nl in new_lives:
    assert nl['id'] not in {l['id'] for l in d['lives']}
    assert nl['url'] not in {l['url'] for l in d['lives']}
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = STAMP

# ---------- 6) validations ----------
deals = d['deals']
assert len(deals) == 100, len(deals)
assert len({x['id'] for x in deals}) == 100
assert len({x['url'] for x in deals}) == 100
assert len({x['name'] for x in deals}) == 100
assert all(x.get('image') for x in deals)
assert not [x for x in deals if x['was'] and x['price'] >= x['was']]
for x in deals:
    if x['was'] and x.get('disc') is not None:
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, x['id']
for x in deals:
    assert datetime.datetime.fromisoformat(x['addedAt']) > NOW - datetime.timedelta(hours=72), x['id']
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
changed_ids = set(kept) | {'new-20261221-5', 'new-20261221-6'}
for oldx in backup['deals']:
    if oldx['id'] in changed_ids:
        continue
    cur = next(x for x in deals if x['id'] == oldx['id'])
    assert cur == oldx, oldx['id']
assert {x['id'] for x in deals} == ({x['id'] for x in backup['deals']} - {'new-20261221-5', 'new-20261221-6'}) | {'new-20261224-6', 'new-20261224-7'}
for oldx in backup['deals']:
    if oldx['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == oldx['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), oldx['id']
        for k in oldx:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == oldx[k], (oldx['id'], k)
assert old5['cat'] == new6['cat'] == '유아용품'
assert old6['cat'] == new7['cat'] == '기저귀·물티슈'

old_lives = {l['id']: l for l in backup['lives']}
cur_lives = {l['id']: l for l in d['lives']}
assert set(cur_lives) == set(old_lives) | {'lv-20261229-2088976'}
for lid, l in old_lives.items():
    assert cur_lives[lid] == l, lid
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)
assert all(l.get('image') for l in d['lives'])

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('lives by date:', dict(sorted(collections.Counter(l['date'] for l in d['lives']).items())))
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'replaced': {'new-20261221-5': 'new-20261224-6', 'new-20261221-6': 'new-20261224-7'},
           'removed_lives': [], 'added_lives': [nl['id'] for nl in new_lives]},
          open(W + '/apply_meta.json', 'w'), ensure_ascii=False, indent=1)
