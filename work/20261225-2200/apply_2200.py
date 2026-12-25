# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261225-2200'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if not (datetime.datetime(2026, 12, 25, 22, 0, tzinfo=KST) <= NOW < datetime.datetime(2026, 12, 25, 23, 0, tzinfo=KST)):
    sys.exit('outside 22:xx window')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2200_1225.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))
cand = json.load(open(W + '/cand_check.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-25 18:13 group (22) ----------
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-25 18:13']
assert len(group) == 22, len(group)
assert targets == group, set(targets) ^ set(group)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 22, len(sel)
assert all(x['checked'] == '2026-12-25 18:13' for x in sel)
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 17, '29CM': 5}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261222-6', 'new-20261222-7'], overdue

# ---------- 3) verify 22 targets ----------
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
    elif x['source'] == '29CM':
        pid = x['url'].rstrip('/').split('/')[-1]
        v = v29[pid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['totalDiscountedItemPrice'] == x['price'], (i, v['totalDiscountedItemPrice'], x['price'])
        assert v['consumerPrice'] == x['was'], (i, v['consumerPrice'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
        assert v['avail'] == 'InStock', (i, v.get('avail'))
        assert v['soldOutOpt'] == 0 and not v['soldword'], (i, v.get('soldOutOpt'), v.get('soldword'))
        revtxt = ('리뷰 %s(%s)' % (v['reviews'], v['rating'])) if v.get('reviews') else '리뷰 없음'
        txt = ('12/25 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], revtxt))
    else:
        raise AssertionError(('unexpected source', i, x['source']))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
    kept.append(i)
assert len(kept) == 22
print('kept verified:', len(kept))

# ---------- 4) 72h replacement deals ----------
REPLACE = {'new-20261222-6': 'new-20261225-6', 'new-20261222-7': 'new-20261225-7'}
assert not any(x['id'] in REPLACE.values() for x in d['deals'])

old_diaper = next(x for x in d['deals'] if x['id'] == 'new-20261222-6')
cd = cand['923450']
assert cd['status'] == 200 and int(cd['price']) == 62900 and int(cd['reg']) == 160000
assert cd['status2'] == 'ON_SALE' and cd['selling'] == 'true' and cd['sold'] == 'false' and cd['buy'] == 'true' and cd['soldout'] == 0
assert cd['img_status'] == 200 and min(cd['dims']) >= 640
new_diaper = {
    "id": "new-20261225-6",
    "name": "밤보그린 기저귀 5단계 대용량 밴드형 44매x3팩 1박스",
    "brand": "bambo",
    "price": 62900,
    "was": 160000,
    "disc": 60,
    "unitLabel": "1팩당",
    "unitValue": 20967,
    "unitBase": 3,
    "unitWord": "팩",
    "badges": ["무료배송"],
    "condition": ("160,000 → 62,900원(60%) · 무료배송 · 5단계 밴드형 44매×3팩 1박스(132매·1팩당 20,967원) · "
                  "12/29(화) 이내 도착 예정 · 리뷰 20(4.8) · 6개월 무이자할부 (월 10,484원)"),
    "source": "오늘의집",
    "sourceNote": (f"{CHECKED} 오늘의집 상품 페이지 확인 · 정가 160,000원 → 62,900원(60%) · bambo 밤보그린 기저귀 5단계 대용량 밴드형 44매×3팩 1박스"
                   "(132매·1팩당 20,967원·목재펄프·흰색·옵션 단품) · 무료배송(일반택배) · 12/29(화) 이내 도착 예정 · 63P 적립(WELCOME 0.1%) · "
                   "월 10,484원(6개월) 무이자할부 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                   "평점 4.8·리뷰 20·스타일링샷 10·스크랩 11·문의 8 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · "
                   "교체 사유: addedAt 72시간 경과(2026-12-22 22:09)한 bambo 밤보그린 기저귀 2단계 밴드형 30매x6팩 1박스(new-20261222-6, 52,900원)를 내려 "
                   "같은 기저귀·물티슈 카테고리 새 특가로 대체 등록"),
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/923450",
    "refUrl": "",
    "note": "bambo 밤보그린 기저귀 5단계 대용량 밴드형 44매×3팩 1박스(132매, 1팩당 20,967원). 60% 할인 62,900원, 무료배송, 리뷰 20(4.8).",
    "ages": ["infant", "toddler"],
    "cat": "기저귀·물티슈",
    "emoji": "🧷",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/14486840/1706585515798.jpg?w=1200",
    "addedAt": STAMP,
}
oi = next(k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261222-6')
assert d['deals'][oi]['cat'] == new_diaper['cat'] == '기저귀·물티슈'
d['deals'][oi] = new_diaper

old_formula = next(x for x in d['deals'] if x['id'] == 'new-20261222-7')
cf = cand['4278422']
assert cf['status'] == 200 and int(cf['price']) == 46100 and int(cf['reg']) == 89400
assert cf['status2'] == 'ON_SALE' and cf['selling'] == 'true' and cf['sold'] == 'false' and cf['buy'] == 'true' and cf['soldout'] == 0
assert cf['img_status'] == 200 and min(cf['dims']) >= 640
new_formula = {
    "id": "new-20261225-7",
    "name": "일동후디스 트루맘 헤모틴틴 플러스 90g 3캔",
    "brand": "일동후디스",
    "price": 46100,
    "was": 89400,
    "disc": 48,
    "unitLabel": "1캔당",
    "unitValue": 15367,
    "unitBase": 3,
    "unitWord": "캔",
    "badges": ["무료배송"],
    "condition": ("89,400 → 46,100원(48%) · 무료배송(도서산간 3,000원·제주 배송 불가) · 90g×3캔 · 1캔당 15,367원 · "
                  "12/31(목) 이내 도착 예정 · 리뷰 46(5.0)"),
    "source": "오늘의집",
    "sourceNote": (f"{CHECKED} 오늘의집 상품 페이지 확인 · 정가 89,400원 → 46,100원(48%) · 일동후디스 트루맘 헤모틴틴 플러스 90g×3캔"
                   "(옵션: 트루맘 헤모틴틴 플러스 90g 3캔·1캔당 15,367원) · 무료배송(일반택배, 도서산간 3,000원·제주도 배송 불가) · "
                   "12/31(목) 이내 도착 예정 · 47P 적립(WELCOME 0.1%) · "
                   "재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · "
                   "평점 5.0·리뷰 46·스타일링샷 27·스크랩 1 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · "
                   "교체 사유: addedAt 72시간 경과(2026-12-22 22:09)한 일동후디스 트루맘 비오타민 플러스 90g 3캔(new-20261222-7, 35,700원)을 내려 "
                   "같은 분유·이유식 카테고리 새 특가로 대체 등록"),
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4278422",
    "refUrl": "",
    "note": "일동후디스 트루맘 헤모틴틴 플러스 90g×3캔(1캔당 15,367원). 48% 할인 46,100원, 무료배송, 리뷰 46(5.0).",
    "ages": ["toddler", "kids"],
    "cat": "분유·이유식",
    "emoji": "🍼",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-538768652468288.jpg?w=1200",
    "addedAt": STAMP,
}
oi = next(k for k, x in enumerate(d['deals']) if x['id'] == 'new-20261222-7')
assert d['deals'][oi]['cat'] == new_formula['cat'] == '분유·이유식'
d['deals'][oi] = new_formula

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
    'images': {k: {'status': cand[k]['img_status'], 'dims': cand[k]['dims'], 'og': cand[k]['og']} for k in ('923450', '4278422')},
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
