# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1900'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 19, 10, tzinfo=KST):
    sys.exit('too early (before 19:10)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1900_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-24 15:10 group, 26 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 26, len(sel)
assert all(x['checked'] == '2026-12-24 15:10' for x in sel)
assert all(x['source'] == '오늘의집' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 15:10']
assert len(group) == 26 and set(group) == tset, group

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261221-12', 'new-20261221-13'], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 3 * 3600]
print('next due <=3h:', soon)

# ---------- 3) verify 26 targets: all kept ----------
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
assert len(kept) == 26
print('kept verified:', len(kept))

# update sourceNote + checked for all 26 kept targets
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = ('12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ',')))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace 2 72h-overdue items (same category, no duplicates) ----------
new13 = {
    "id": "new-20261224-13",
    "name": "베베앙 아기물티슈 라이트 캡형 물티슈 100매 10팩",
    "brand": "베베앙 아기물티슈",
    "price": 12360, "was": 28720, "disc": 56,
    "unitLabel": "1매당", "unitValue": 12, "unitBase": 1000, "unitWord": "매",
    "badges": ["무료배송"],
    "condition": "28,720 → 12,360원(56%) · 무료배송(제주도/도서산간 3,000원) · 100매×10팩(1,000매)·1매당 12원 · 지금 주문 시 12/28(월) 출발 · 12/29(화) 이내 도착 90% · 리뷰 24,217 · 구매 12위 물티슈 순위",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 28,720원 → 12,360원(56%%) · 베베앙 아기물티슈 라이트 캡형 물티슈 100매 10팩(100매×10팩=1,000매·1매당 12원·제조국 대한민국·제조 주식회사 순수코리아) · 무료배송(제주도/도서산간 3,000원) · 지금 주문 시 12/28(월) 출발·12/29(화) 이내 도착 예정 90%% · 최대 10%% 결제할인(카카오페이) · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 24,217·스크랩 13,222·문의 346·구매 12위 물티슈 순위 · 이미지 og:image HTTP 200·1200×1200(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 19:06)한 한스웰 시치미 쓱 데일리 엠보싱 물티슈 대용량 캡형 100매 10팩 EWG 올그린 저자극 레이온(new-20261221-12)을 내려 같은 기저귀·물티슈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/868752",
    "refUrl": "",
    "note": "베베앙 라이트 캡형 아기물티슈 100매×10팩(1,000매, 1매당 12원). 56% 할인 12,360원, 무료배송, 리뷰 24,217.",
    "ages": ["infant", "toddler"],
    "cat": "기저귀·물티슈",
    "emoji": "🧻",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-510529932849152.jpg?w=1200",
    "addedAt": STAMP,
}
new14 = {
    "id": "new-20261224-14",
    "name": "정식품 베지밀 담백한 A /달콤한 B 두유 190ml 48팩",
    "brand": "정식품",
    "price": 18000, "was": 24900, "disc": 27,
    "unitLabel": "1팩당", "unitValue": 375, "unitBase": 48, "unitWord": "팩",
    "badges": ["무료배송"],
    "condition": "24,900 → 18,000원(27%) · 무료배송(제주도/도서산간 7,000원) · 190ml×48팩 · 1팩당 375원 · 12/29(화) 이내 도착 85% · 리뷰 177 · 구매 4위 우유·두유 순위",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 24,900원 → 18,000원(27%%) · 정식품 베지밀 담백한 A /달콤한 B 두유 190ml 48팩(190ml×48팩·1팩당 375원) · 무료배송(제주도/도서산간 7,000원) · 12/29(화) 이내 도착 예정 85%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 177·스크랩 79·문의 4·구매 4위 우유·두유 순위 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 19:06)한 서울우유 멸균우유 200mlx48개(new-20261221-13)를 내려 같은 음료·유제품 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4197746",
    "refUrl": "",
    "note": "정식품 베지밀 담백한 A/달콤한 B 두유 190ml×48팩(1팩당 375원). 27% 할인 18,000원, 무료배송, 리뷰 177.",
    "ages": ["family", "kids"],
    "cat": "음료·유제품",
    "emoji": "🥛",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-542783257841664.jpg?w=1200",
    "addedAt": STAMP,
}
repl = {'new-20261221-12': new13, 'new-20261221-13': new14}
for oldid, new in repl.items():
    old = next(x for x in d['deals'] if x['id'] == oldid)
    assert old['cat'] == new['cat'], (oldid, old['cat'], new['cat'])
    assert old['source'] == new['source'] == '오늘의집'
    assert abs(round((1 - new['price'] / new['was']) * 100) - new['disc']) <= 1, new['id']
    assert new['id'] not in {x['id'] for x in d['deals']}
    assert new['url'] not in {x['url'] for x in d['deals']}
    assert new['name'] not in {x['name'] for x in d['deals']}
    idx = next(i for i, x in enumerate(d['deals']) if x['id'] == oldid)
    d['deals'][idx] = new
    print('replaced', oldid, '->', new['id'])

# ---------- 5) lives: remove started broadcasts (<= NOW); no new candidates since 18:00 ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert [l['id'] for l in past] == ['lv-20261224-62789', 'lv-20261224-62951'], [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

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

for oldx in backup['deals']:
    oid = oldx['id']
    if oid in repl:
        cur = next(x for x in deals if x['id'] == repl[oid]['id'])
        assert cur == repl[oid]
    elif oid in tset:
        cur = next(x for x in deals if x['id'] == oid)
        a = dict(oldx); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, oid
        assert cur['checked'] == CHECKED, oid
        assert cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), oid
        assert cur['sourceNote'].count(' · ') == oldx['sourceNote'].count(' · ') + 1, oid
    else:
        cur = next(x for x in deals if x['id'] == oid)
        assert cur == oldx, oid

old_lives = [l for l in backup['lives'] if l['id'] not in ('lv-20261224-62789', 'lv-20261224-62951')]
assert [l['id'] for l in d['lives']] == [l['id'] for l in old_lives]
assert len(d['lives']) == 58, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 58
assert len({l['url'] for l in d['lives']}) == 58
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))
print('live platforms:', dict(collections.Counter(l['platform'] for l in d['lives'])))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'replaced': {k: v['id'] for k, v in repl.items()},
    'removed_lives': [l['id'] for l in past], 'added_lives': [],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
