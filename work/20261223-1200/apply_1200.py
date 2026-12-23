# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1200'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 12, 12, tzinfo=KST):
    sys.exit('too early: 72h batch (12:12) not yet due')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1200_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
vc = json.load(open(W + '/verify_cands.json', encoding='utf-8'))
imgc = json.load(open(W + '/imgcheck.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


def disc_of(r):
    return int((r['was'] - r['price']) / r['was'] * 100)


# ---------- 1) targets: 25 items checked before 11:20 ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] < '2026-12-23 11:20' for x in sel)
assert [x['id'] for x in d['deals'] if x['checked'] < '2026-12-23 11:20'] == targets

# 72h overdue at NOW
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
overdue_set = set(overdue)
print('overdue >=72h:', overdue)
assert overdue == ['new-20261220-c1', 'new-20261220-c3', 'new-20261220-c4', 'new-20261220-c5'], overdue
assert overdue_set <= tset
kept_targets = [x for x in sel if x['id'] not in overdue_set]
assert len(kept_targets) == 21

# verify kept targets (20 오늘의집 + 1 G마켓)
for x in kept_targets:
    i = x['id']
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (i, v, x['price'], x['was'], x['disc'])
        assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))
    else:
        assert i == 'new-20261221-2' and x['source'] == 'G마켓', i

# also confirm the overdue 4 still matched before replacement (record only)
for x in sel:
    if x['id'] in overdue_set and x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (x['id'], v['price'])
        print('  overdue item still at same price:', x['id'], gid, x['price'], '-> replacing')

# ---------- 2) build 4 replacement deals ----------
KEYS = ["id", "name", "brand", "price", "was", "disc", "unitLabel", "unitValue", "unitBase", "unitWord",
        "badges", "condition", "source", "sourceNote", "checked", "url", "refUrl", "note", "ages", "cat", "emoji", "image", "addedAt"]


def new_item(gid, nid, cat, old_id, brand, name, emoji, ages, badges, cond, note, sn_body):
    r = vc[gid]
    assert r['status'] == 200 and r['isSoldOut'] is False and r['isBuyable'] is True and not r['soldout_word'], gid
    price, was = r['price'], r['was']
    disc = disc_of(r)
    assert disc == r['disc'], (gid, disc, r['disc'])
    assert price < was
    img = imgc[gid]
    assert img['ok'] and img['status'] == 200 and min(img['w'], img['h']) >= 640, (gid, img)
    assert len(name) <= 60, (gid, len(name))
    m = re.match(r'(\d\.\d)', str(r['reviewAvg']))
    rating = m.group(1) if m else str(r['reviewAvg'])
    rev = ('평점 %s·리뷰 %s' % ('%.1f' % float(r['reviewAvg']), format(r['reviewCount'], ','))) if r.get('reviewCount') else '리뷰 0'
    sn = '%s 오늘의집 상품 페이지 확인 · 정가 %s원 → %s원(%d%%) · %s · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · %s · 이미지 og:image HTTP 200·%d×%d(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-20 12:12) 상품 대체 등록(구 %s)' % (
        CHECKED, comma(was), comma(price), disc, sn_body, rev, img['w'], img['h'], old_id)
    row = dict(zip(KEYS, [
        nid, name, brand, price, was, disc, "", None, None, "",
        badges, cond, "오늘의집", sn, CHECKED, "https://store.ohou.se/goods/%s" % gid, "", note, ages, cat, emoji,
        img['url'], STAMP]))
    return row


NEW = {}
NEW['new-20261220-c1'] = new_item(
    '1455885', 'new-20261223-c1', '키즈', 'new-20261220-c1', '알콩단잠',
    '알콩단잠 3~14세 어린이잠옷 앙리마티스 순면파자마 여아 남아 실내복 세트', '🌙', ['toddler', 'kids'], ['무료배송'],
    '45,000 → 29,900원(33%) · 무료배송(제주/도서 3,000원) · 3~14세 · 면 100% · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 · 리뷰 3(4.7)',
    '알콩단잠 앙리마티스 순면 어린이잠옷(3~14세, 면 100%). 33% 할인 29,900원, 무료배송, 리뷰 3(4.7).',
    '3~14세 어린이잠옷 앙리마티스 순면파자마 여아 남아 실내복 세트(아이보리/블루·면 100%·베트남) · 무료배송(제주도/도서산간 3,000원) · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정')

NEW['new-20261220-c3'] = new_item(
    '1971647', 'new-20261223-c2', '유아용품', 'new-20261220-c3', '이오맘',
    '이오맘 자기주도 실리콘 아기식판 유아 이유식 식판 흡착식판 간식접시 트레이 용기', '🍽️', ['infant', 'toddler', 'kids'], [],
    '35,000 → 15,900원(54%) · 배송비 3,000원(제주/도서 5,000원) · 1세~7세 · 220×172×25mm(약 310g) · 5colors · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 · 리뷰 8(4.9)',
    '이오맘 자기주도 실리콘 흡착식판(1~7세, 5colors). 54% 할인 15,900원, 리뷰 8(4.9).',
    '자기주도 실리콘 아기식판(220×172×25mm·약 310g·다크레드/라이트핑크/망고/블루/그린 5colors·사용연령 1세~7세·프리미엄 실리콘) · 배송비 3,000원 선결제(제주도/도서산간 5,000원) · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정')

NEW['new-20261220-c4'] = new_item(
    '2506949', 'new-20261223-c3', '과일·채소', 'new-20261220-c4', '맛꾼',
    '맛꾼 새콤달콤 논산 하우스 설향 딸기 350g 700g 1팩 2팩', '🍓', ['family', 'kids'], ['무료배송'],
    '65,900 → 23,900원(63%) · 무료배송(제주/도서산간 배송 불가) · 논산 설향 딸기 350g/700g·1팩/2팩 선택 · 12/29(화) 이내 도착 예정 · 리뷰 13(4.9)',
    '맛꾼 논산 하우스 설향 딸기 350g/700g. 63% 할인 23,900원, 무료배송, 리뷰 13(4.9).',
    '새콤달콤 논산 하우스 설향 딸기 350g/700g·1팩/2팩 선택(원산지 논산) · 무료배송(일반택배, 제주도/도서산간 지역 배송 불가) · 12/29(화) 이내 도착 예정')

NEW['new-20261220-c5'] = new_item(
    '4333350', 'new-20261223-c4', '간식', 'new-20261220-c5', 'HOKO 레어치즈',
    'HOKO 레어치즈 [일본디저트] 레어치즈 디저트 푸딩 케이크 4종', '🍮', ['kids', 'family'], ['무료배송'],
    '35,900 → 17,900원(50%) · 무료배송(제주/도서산간 배송 불가) · 70g×4종(일본 수입) · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 99% · 리뷰 4(5.0) · 구매 7위 간식빵·디저트',
    'HOKO 레어치즈 디저트 푸딩 케이크 4종(70g×4). 50% 할인 17,900원, 무료배송, 리뷰 4(5.0), 구매 7위 간식빵·디저트.',
    'HOKO 레어치즈 디저트 푸딩 케이크 4종(70g·일본 제조 HOKO, LTD.·수입식품) · 무료배송(일반택배, 제주도/도서산간 지역 배송 불가) · 평일 12:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 99% · 구매 7위 간식빵·디저트')

# replace in place
for idx, x in enumerate(d['deals']):
    if x['id'] in NEW:
        d['deals'][idx] = NEW[x['id']]
        print('  replaced', x['id'], '->', NEW[x['id']]['id'], x['cat'], NEW[x['id']]['name'][:44])

# ---------- 3) update the 21 verified kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in tset or i in overdue_set:
        continue
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    else:  # G마켓 web_fetch
        txt = '12/23 %s 재확인(G마켓 상품 페이지 web_fetch: 9,290원 쿠폰가·기존가 39,600원(76%%) 유지·토토헤로스·무료배송 한진택배·내일 12/24(목) 출발 예정·12/26(토)까지 도착 확률 88%%·제주도 3,000원/도서산간 5,000원·품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert [l['id'] for l in past] == ['lv-20261223-62815'], [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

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
ids = {x['id'] for x in deals}
assert not (ids & overdue_set)
assert {v['id'] for v in NEW.values()} <= ids
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
# untouched 75 deals identical
touched = tset
for old in backup['deals']:
    if old['id'] in touched:
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
# kept targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in tset and old['id'] not in overdue_set:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ')
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# lives
assert len(d['lives']) == len(backup['lives']) - len(past)
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
assert not [l for l in d['lives'] if not l.get('image')]

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'])
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('live dates:', sorted(collections.Counter(x['date'] for x in d['lives']).items()))
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in sorted(d['lives'], key=lambda x: (x['date'], x['time']))[:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'leaves': [l['id'] for l in past]},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
