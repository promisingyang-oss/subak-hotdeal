# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1500'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 15, 10, tzinfo=KST):
    sys.exit('too early (before 15:10)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1500_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 11:16 group, 26 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 26, len(sel)
assert all(x['checked'] == '2026-12-24 11:16' for x in sel)
assert all(x['source'] == '오늘의집' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 11:16']
assert len(group) == 26 and set(group) == tset, group

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 5 * 3600]
print('next due <=5h:', soon)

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

# ---------- 4) lives: remove started broadcasts (<= NOW), add new Naver 삼다수X광동 live ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_lv = {
    "id": "lv-20261228-2130855",
    "date": "2026-12-28",
    "time": "10:00",
    "platform": "네이버 쇼핑라이브",
    "title": "삼다수X광동 🎄26년 연말감사제, 1시간 최대 혜택🎄",
    "tag": "장바구니 쿠폰(최대 5%) · 구매 인증 NPAY 1,000원(40명)·카피바라 가방(5명)",
    "note": "광동제약 직영스토어 · 삼다수&음료 2026 광동 연말감사제(올해 BEST 음료 특가·쿠폰·사은품) · 라이브 쿠폰 장바구니 쿠폰(최대 5%%) · 구매 인증 NPAY 1,000원(40명)·삼다수 구매 인증 카피바라 가방(5명) · 가격 방송 중 공개 · 12/24 %s 네이버 캘린더 dc:2 푸드 신규 확인" % CHECKED[11:],
    "url": "https://shoppinglive.naver.com/livebridge/2130855",
    "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfNzQg/MDAxNzk4MDc5MTM4ODEy.KFj39Vbo9mVKrigxZgAUdXolT3gB_h9VQYtorbqHUq4g.qYcxXCMtJJPG4Dw0MaWldkPNKQgTErRd7j6Fsy2rzE8g.JPEG/image.jpg?type=w600_q90",
}
assert new_lv['id'] not in {l['id'] for l in d['lives']}
assert new_lv['url'] not in {l['url'] for l in d['lives']}
ins = 0
for i, l in enumerate(d['lives']):
    if (l['date'], l['time']) <= (new_lv['date'], new_lv['time']):
        ins = i + 1
d['lives'].insert(ins, new_lv)
print('inserted new live at', ins)

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

d['updatedAt'] = STAMP

# ---------- 5) validations ----------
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

for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        a = dict(old); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, old['id']
        assert cur['checked'] == CHECKED, old['id']
        assert cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), old['id']
        assert cur['sourceNote'].count(' · ') == old['sourceNote'].count(' · ') + 1, old['id']
    else:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur == old, old['id']

old_lives = [l for l in backup['lives']]
assert [l['id'] for l in d['lives'] if l['id'] != 'lv-20261228-2130855'] == [l['id'] for l in old_lives]
assert len(d['lives']) == 55, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 55
assert len({l['url'] for l in d['lives']}) == 55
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
    'removed_lives': [l['id'] for l in past], 'added_lives': [new_lv['id']],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
