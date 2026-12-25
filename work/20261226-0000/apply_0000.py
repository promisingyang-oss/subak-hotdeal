# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261226-0000'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if not (datetime.datetime(2026, 12, 26, 0, 0, tzinfo=KST) <= NOW < datetime.datetime(2026, 12, 26, 1, 0, tzinfo=KST)):
    sys.exit('outside 00:xx window')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0000_1226.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-25 20:12 group (28) ----------
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-25 20:12']
assert len(group) == 28, len(group)
assert targets == group, set(targets) ^ set(group)
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 28, len(sel)
assert all(x['checked'] == '2026-12-25 20:12' for x in sel)
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 28}, src_cnt
assert set(oh.keys()) == tset, set(oh.keys()) ^ tset

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600]
print('next due <=12h:', len(soon), sorted(soon)[:2], sorted(soon)[-1:])

# ---------- 3) verify 28 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    assert x['source'] == '오늘의집', i
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    rev = int(v['rev'])
    txt = ('12/26 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
    kept.append(i)
assert len(kept) == 28
print('kept verified:', len(kept))

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past), [l['id'] for l in past])
assert past == [], past
assert len(d['lives']) == 61

# ---------- 4b) add 2 new Kakao food broadcasts found in the newly opened 1/3 calendar ----------
kk = json.load(open(W + '/live/kk_all.json', encoding='utf-8'))
HM = CHECKED[11:]

def mk(cid, date, time, title, tag, note):
    c = kk[cid]
    ymd = date.replace('-', '')
    assert str(c['liveContentId']) == cid
    assert c['liveStartAt'][:8] == ymd and c['liveStartAt'][8:10] == time[:2] and c['liveStartAt'][10:12] == time[3:]
    assert c['liveStatus'] == 'BEFORE'
    assert c['categoryName'] == '식품'
    return {
        'id': 'lv-%s-%s' % (ymd, cid),
        'date': date, 'time': time, 'platform': '카카오 쇼핑라이브',
        'title': title, 'tag': tag, 'note': note,
        'url': 'https://shoppinglive.kakao.com/live/%s' % cid,
        'image': c['imageUrl'],
    }

added = [
    mk('63303', '2027-01-03', '17:00',
       '[브리오쉬 파스키에] holiday 홈파티 디저트',
       '이벤트 사은품 증정',
       '파스키에 · "홈카페 디저트 추천" 프렌치 클래식 마카롱 24구 세트 20,900원 · 무료배송 (12/26 %s 카카오 캘린더 1/3 식품 탭 신규 확인)' % HM),
    mk('63148', '2027-01-03', '19:00',
       '신년맞이 널담 특가! 고단백 저당으로 식단관리',
       '라이브 중 이벤트!',
       '널담 · [대용량팩] 널담 고단백 저당 베이글&바게트 13+13, 총 26개 골라담기 28,900원 · 무료배송 (12/26 %s 카카오 캘린더 1/3 식품 탭 신규 확인)' % HM),
]
byid = {l['id']: l for l in d['lives']}
for a in added:
    assert a['id'] not in byid, a['id']
    assert a['url'] not in {l['url'] for l in d['lives']}, a['url']
    d['lives'].append(a)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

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
assert list(d.keys()) == list(backup.keys())

for oldx in backup['deals']:
    oid = oldx['id']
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

# old lives preserved, new lives appended
old_by_id = {l['id']: l for l in backup['lives']}
cur_by_id = {l['id']: l for l in d['lives']}
for lid, oldl in old_by_id.items():
    assert cur_by_id[lid] == oldl, lid
assert len(d['lives']) == 63
assert len(cur_by_id) == 63
assert len({l['url'] for l in d['lives']}) == 63
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
for a in added:
    assert cur_by_id[a['id']] == a

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'replaced': {}, 'removed_lives': [],
    'added_lives': [a['id'] for a in added],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
