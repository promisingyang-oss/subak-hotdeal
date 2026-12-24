# -*- coding: utf-8 -*-
import json, datetime, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1400'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 14, 10, tzinfo=KST):
    sys.exit('too early (before 14:10)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1400_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 10:13 group remaining 22 (17 오늘의집 + 5 29CM) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 22, len(sel)
assert all(x['checked'] == '2026-12-24 10:13' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 10:13']
assert len(oldest) == 22 and set(oldest) == tset, oldest

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 5 * 3600]
print('next due <=5h:', soon)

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
        kept.append(i)
    elif x['source'] == '29CM':
        pid = x['url'].split('/products/')[1]
        v = v29[pid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['avail'] == 'InStock' and v['soldOutOpt'] == 0 and not v['soldword'], (i, v.get('avail'), v.get('soldOutOpt'), v.get('soldword'))
        assert v['totalDiscountedItemPrice'] == x['price'] and v['consumerPrice'] == x['was'] and v['totalDiscountedRate'] == x['disc'], \
            (i, v['totalDiscountedItemPrice'], x['price'], v['consumerPrice'], x['was'], v['totalDiscountedRate'], x['disc'])
        kept.append(i)
    else:
        raise AssertionError((i, x['source']))

assert len(kept) == 22
print('kept verified:', len(kept))

# ---------- 2) update sourceNote + checked for all 22 kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = ('12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ',')))
    else:
        pid = x['url'].split('/products/')[1]
        v = v29[pid]
        if v.get('reviews') is not None:
            rev = '리뷰 %s(%s)' % (v['reviews'], v.get('rating'))
        else:
            rev = '리뷰 없음'
        txt = '12/24 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], rev)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) lives: remove started broadcasts (<= NOW), add new 카카오 감귤 방송 ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 1 and past[0]['id'] == 'lv-20261224-2105372', [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_lv = {
    "id": "lv-20261229-63370",
    "date": "2026-12-29",
    "time": "19:00",
    "platform": "카카오 쇼핑라이브",
    "title": "2026년 제주 노지감귤 제주 서귀포 산지직송~!",
    "tag": "구매 인증 이벤트!!",
    "note": "월간제철 · 제주 서귀포 노지조생 감귤 3kg 소과/로열과 산지 직송 당도 선별 랜덤과 5kg 등 17,900원 · 무료배송",
    "url": "https://shoppinglive.kakao.com/live/63370",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261224131319_a69207b01f7d40eaa62cf293c61e608a.jpg?type=thumb&opt=R1080x1080",
}
assert new_lv['id'] not in {l['id'] for l in d['lives']}
assert new_lv['url'] not in {l['url'] for l in d['lives']}
# insert keeping date/time ascending order (after last entry with earlier date/time)
ins = 0
for i, l in enumerate(d['lives']):
    if (l['date'], l['time']) <= (new_lv['date'], new_lv['time']):
        ins = i + 1
d['lives'].insert(ins, new_lv)
print('inserted new live at', ins)

# sort check
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

d['updatedAt'] = STAMP

# ---------- 4) validations ----------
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

# untouched deals identical (except checked/sourceNote of kept)
for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        a = dict(old); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, old['id']
    else:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur == old, old['id']

# lives diff check: only removed 1 and added 1
old_lives = [l for l in backup['lives'] if l['id'] != 'lv-20261224-2105372']
assert [l['id'] for l in d['lives'] if l['id'] != 'lv-20261229-63370'] == [l['id'] for l in old_lives]
assert len(d['lives']) == 54, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 54
assert len({l['url'] for l in d['lives']}) == 54
assert all(l.get('image') for l in d['lives'])
# no live started <= NOW
assert all(live_dt(l) > NOW for l in d['lives'])

# distributions
import collections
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
    'removed_lives': [l['id'] for l in past], 'added_lives': [new_lv['id']],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
