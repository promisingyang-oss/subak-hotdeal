# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1300'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 13, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1300_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: first 25 of the 11:20 checked group ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-23 11:20' for x in sel)
assert [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 11:20'][:25] == targets

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

# verify all 25 targets
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
        assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))
    elif x['source'] == '29CM':
        pid = x['url'].split('/products/')[1].split('?')[0]
        v = v29[pid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['totalDiscountedItemPrice'] == x['price'] and v['consumerPrice'] == x['was'] and v['totalDiscountedRate'] == x['disc'], (i, v['totalDiscountedItemPrice'], x['price'], v['consumerPrice'], x['was'], v['totalDiscountedRate'], x['disc'])
        assert v['avail'] == 'InStock' and v['soldOutOpt'] == 0 and not v['soldword'], (i, v.get('avail'), v.get('soldOutOpt'), v.get('soldword'))
    else:
        raise AssertionError((i, x['source']))

# ---------- 2) update sourceNote + checked for the 25 verified targets ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    else:  # 29CM
        pid = x['url'].split('/products/')[1].split('?')[0]
        v = v29[pid]
        if v.get('reviews'):
            rev = '리뷰 %s(%s)' % (format(int(v['reviews']), ','), v.get('rating'))
        else:
            rev = '리뷰 없음'
        txt = '12/23 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], rev)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert past == [], [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

# ---------- 4) add new Naver live (컬리N마트 홈파티, 12/24 11:00) ----------
NEWLIVE = {
    "id": "lv-20261224-2121699",
    "date": "2026-12-24",
    "time": "11:00",
    "platform": "네이버 쇼핑라이브",
    "title": "컬리N마트 홈파티 준비 끝! 최대40%+쿠폰할인🎄",
    "tag": "라이브 단독 최대 54% 할인 · 선착순 24% 쿠폰 · 구매인증 30명 Npay 3,000원 추첨",
    "note": "컬리N마트 · 1+ 한우 채끝(300g)·안심 스테이크·홈파티 밀키트·제철 과일 등 14종 · 방송 중 최대 54% 할인(안심 스테이크 12,260원·1+한우 샤브샤브 9,110원 등) · 2만원 이상 무료배송(네이버플러스 멤버십) · 12/24 11:00~12:00 단 60분 (12/23 13:07 네이버 캘린더 dc:2 푸드 신규 확인)",
    "url": "https://shoppinglive.naver.com/livebridge/2121699",
    "image": "https://g-selected.pstatic.net/MjAyNjEyMjFfOSAg/MDAxNzk3ODIwMDcxMDAy.3t2KyCvshqaohwlKYXbhHlqixPsbl24RgPJU6qg1eq4g.JTx3zJCdZwzkbo_J4wj3RpRnOgUHjyOJ46tNJzM_Si0g.PNG/image.png?type=w600_q90",
}
assert not any(l['id'] == NEWLIVE['id'] or l['url'] == NEWLIVE['url'] for l in d['lives'])
assert live_dt(NEWLIVE) > NOW
ins = 0
for idx, l in enumerate(d['lives']):
    if (l['date'], l['time']) <= (NEWLIVE['date'], NEWLIVE['time']):
        ins = idx + 1
d['lives'].insert(ins, NEWLIVE)
print('inserted new live at', ins, NEWLIVE['id'])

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
# untouched 75 deals identical
for old in backup['deals']:
    if old['id'] in tset:
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
# targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in tset:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# lives
assert len(d['lives']) == len(backup['lives']) + 1
assert [l for l in d['lives'] if l['id'] == NEWLIVE['id']] == [NEWLIVE]
assert all(l in backup['lives'] for l in d['lives'] if l['id'] != NEWLIVE['id'])
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
assert not [l for l in d['lives'] if not l.get('image')]
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('live dates:', sorted(collections.Counter(x['date'] for x in d['lives']).items()))
json.dump({'checked': CHECKED, 'stamp': STAMP, 'leaves': [l['id'] for l in past], 'added_lives': [NEWLIVE['id']]},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
