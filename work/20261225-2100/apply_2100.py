# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261225-2100'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if not (datetime.datetime(2026, 12, 25, 21, 0, tzinfo=KST) <= NOW < datetime.datetime(2026, 12, 25, 22, 0, tzinfo=KST)):
    sys.exit('outside 21:xx window')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2100_1225.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-25 17:12 group (27) ----------
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-25 17:12']
assert len(group) == 27, len(group)
assert targets == group, set(targets) ^ set(group)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 27, len(sel)
assert all(x['checked'] == '2026-12-25 17:12' for x in sel)
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 27}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261222-4', 'new-20261222-5'], overdue
soon = sorted([(x['addedAt'], x['id']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600])
print('next due <=12h:', soon)

# ---------- 3) verify 27 targets ----------
kept = []
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        v = oh[i]
        assert v['status'] == 200, (i, v.get('status'))
        assert int(v['price']) == x['price'], (i, v['price'], x['price'])
        assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
        assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
        assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
        rev = int(v['rev'])
        txt = ('12/25 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
    else:
        raise AssertionError(('unexpected source', i, x['source']))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
    kept.append(i)
assert len(kept) == 27
print('kept verified:', len(kept))
assert all(oh[i]['status']==200 and oh[i]['status2']=='ON_SALE' and oh[i]['selling']=='true' and oh[i]['sold']=='false' and oh[i]['buy']=='true' and oh[i]['soldout_text']==0 for i in kept)
assert all(int(oh[i]['price'])==next(x['price'] for x in sel if x['id']==i) for i in kept)
assert all(int(oh[i]['reg'])==next(x['was'] for x in sel if x['id']==i) for i in kept)

# ---------- 4) 72h replacement deals (과일·채소) ----------
REPLACE = {'new-20261222-4': 'new-20261225-4', 'new-20261222-5': 'new-20261225-5'}
assert not any(x['id'] in REPLACE.values() for x in d['deals'])

old_apple = next(x for x in d['deals'] if x['id'] == 'new-20261222-4')
new_apple = {
    "id": "new-20261225-4",
    "name": "산해직송 [시즌오픈] 첫수확 햇 홍로사과 2kg / 3kg / 5kg 경북직송 가정용",
    "brand": "산해직송",
    "price": 9900,
    "was": 26000,
    "disc": 61,
    "unitLabel": "100g당",
    "unitValue": 495,
    "unitBase": 2000,
    "unitWord": "g",
    "badges": ["무료배송"],
    "condition": ("26,000 → 9,900원(61%) · 무료배송(제주/도서산간 5,000원) · 경북 꿀사과 2~10kg·과 크기별 20개 옵션(최저가 옵션 2kg 꼬마과 기준) · "
                  "100g당 495원 · 12/30(수) 이내 도착 예정 87% · 리뷰 628(4.3)"),
    "source": "오늘의집",
    "sourceNote": (f"{CHECKED} 오늘의집 상품 페이지 확인 · 정가 26,000원 → 9,900원(61%) · 산해직송 [시즌오픈] 첫수확 햇 홍로사과 2kg / 3kg / 5kg 경북직송 가정용"
                   "(경북 꿀사과·2kg/3kg/5kg/10kg 및 선물세트·과 크기별 20개 옵션·최저가 옵션 '경북 꿀사과 2kg / 꼬마과(14-18과 내외) *맛보기*' 9,900원 기준) · "
                   "무료배송(제주도/도서산간 5,000원) · 12/30(수) 이내 도착 예정 87% · 10P 적립(WELCOME 0.1%) · "
                   "재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                   "평점 4.3·리뷰 628·스타일링샷 457·스크랩 619·문의 14 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · "
                   "교체 사유: addedAt 72시간 경과(2026-12-22 21:09)한 산해직송 [산지직송] 시나노골드 햇 사과 5kg 실중량 외 사이즈 / 중량 선택가능(new-20261222-4, 8,900원)을 내려 "
                   "같은 과일·채소 카테고리 새 특가로 대체 등록"),
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/2524234",
    "refUrl": "",
    "note": "산해직송 첫수확 햇 홍로사과(2~10kg·과 크기 선택 20개 옵션). 61% 할인 9,900원(2kg 꼬마과부터), 100g당 495원, 무료배송, 리뷰 628(4.3).",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🍎",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-420314976481280.jpg?w=1200",
    "addedAt": STAMP,
}
oi = next(k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261222-4')
assert d['deals'][oi]['cat'] == new_apple['cat'] == '과일·채소'
d['deals'][oi] = new_apple

old_salad = next(x for x in d['deals'] if x['id'] == 'new-20261222-5')
new_salad = {
    "id": "new-20261225-5",
    "name": "산지노트 [스마트팜] 한정물량 국내산 유러피안 상추 믹스 3종 / 4종 1kg 실중량",
    "brand": "산지노트",
    "price": 6600,
    "was": 19900,
    "disc": 66,
    "unitLabel": "100g당",
    "unitValue": 660,
    "unitBase": 1000,
    "unitWord": "g",
    "badges": ["무료배송"],
    "condition": ("19,900 → 6,600원(66%) · 무료배송(제주도/도서산간 3,000원) · 유러피안 상추믹스 3종 1kg 한정수량 외 5개 옵션(최저가 옵션 기준) · "
                  "100g당 660원 · 지금 주문 시 12/28(월) 출발 · 12/30(수) 이내 도착 예정 83% · 리뷰 550(4.7) · 구매 13위 쌀·채소 · 쿠폰 할인가 5,940원"),
    "source": "오늘의집",
    "sourceNote": (f"{CHECKED} 오늘의집 상품 페이지 확인 · 정가 19,900원 → 6,600원(66%) · 산지노트 [스마트팜] 한정물량 국내산 유러피안 상추 믹스 3종 / 4종 1kg 실중량"
                   "(국내산·프릴아이스/로메인/버터헤드/바타비아 4종 믹스·옵션 유러피안 상추믹스 2-3종 500g 6,600원 / 3종 1kg 한정수량 6,600원 / 3종 2kg 15,900원 / "
                   "바타비아 4kg 24,900원 / 프릴아이스 4kg 24,900원 5개·최저가 옵션 기준) · 무료배송(제주도/도서산간 3,000원) · "
                   "지금 주문 시 12/28(월) 출발·12/30(수) 이내 도착 예정 83% · 7P 적립(WELCOME 0.1%) · 쿠폰 할인가 5,940원 · "
                   "재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                   "평점 4.7·리뷰 550·스타일링샷 400·스크랩 446·문의 7 · 구매 13위 쌀·채소 순위 · 이미지 og:image HTTP 200·1200×991(640px 이상) · "
                   "교체 사유: addedAt 72시간 경과(2026-12-22 21:09)한 농협 [농협선별] 유러피안 샐러드 1kg 4종 대용량 야채믹스 / 채소믹스 / 프릴아이스(new-20261222-5, 8,900원)를 내려 "
                   "같은 과일·채소 카테고리 새 특가로 대체 등록"),
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4015643",
    "refUrl": "",
    "note": "산지노트 스마트팜 유러피안 상추 믹스 3종/4종 1kg(프릴아이스·로메인·버터헤드·바타비아). 66% 할인 6,600원, 100g당 660원, 무료배송, 리뷰 550(4.7), 구매 13위 쌀·채소.",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🥬",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-488214749810816.png?w=1200",
    "addedAt": STAMP,
}
oi = next(k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261222-5')
assert d['deals'][oi]['cat'] == new_salad['cat'] == '과일·채소'
d['deals'][oi] = new_salad

# ---------- 5) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past), [l['id'] for l in past])
assert past == [], past
assert len(d['lives']) == 61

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
assert list(d.keys()) == list(backup.keys())
assert d['lives'] == backup['lives']

for oldx in backup['deals']:
    oid = oldx['id']
    if oid in REPLACE:
        assert not any(x['id'] == oid for x in deals), oid
        assert any(x['id'] == REPLACE[oid] for x in deals), oid
        continue
    cur = next(x for x in deals if x['id'] == oid)
    if oid in tset:
        a = dict(oldx); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, oid
        assert cur['checked'] == CHECKED, oid
        assert cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), oid
        assert cur['sourceNote'].count(' · ') == oldx['sourceNote'].count(' · ') + 1, oid
    else:
        assert cur == oldx, oid

assert len(d['lives']) == 61
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'replaced': REPLACE,
    'removed_lives': [], 'added_lives': [],
    'images': json.load(open(W + '/image_check.json', encoding='utf-8')),
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
