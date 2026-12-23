# -*- coding: utf-8 -*-
import json, datetime, re, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261223-1600'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 23, 16, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1600_1223.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
vc = json.load(open(W + '/verify_cands.json', encoding='utf-8'))
imgc = json.load(open(W + '/imgcheck.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(n, ',')


# ---------- 1) targets: checked 12:12 group, 24 items (23 오늘의집 + 1 G마켓) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 24, len(sel)
assert all(x['checked'] == '2026-12-23 12:12' for x in sel)
oldest = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-23 12:12']
assert len(oldest) == 24 and set(oldest) == tset
oh_sel = [x for x in sel if x['source'] == '오늘의집']
gm_sel = [x for x in sel if x['source'] == 'G마켓']
assert len(oh_sel) == 23 and [x['id'] for x in gm_sel] == ['new-20261221-2']

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

REPLACE_ID = 'new-20261223-c3'
for x in oh_sel:
    i = x['id']
    gid = x['url'].split('/goods/')[1].split('?')[0]
    v = oh[gid]
    page = open(W + '/pages/ohou_%s.html' % gid, encoding='utf-8').read()
    gsm0 = re.search(r'"goodsStatus":"([^"]+)"', page)
    if i == REPLACE_ID:
        assert gsm0 and gsm0.group(1) == 'STOPPED' and v['isSelling'] is False, (i, gsm0.group(1) if gsm0 else None, v.get('isSelling'))
        continue
    gsm = re.search(r'"goodsStatus":"([^"]+)"', page)
    gs = gsm.group(1) if gsm else None
    assert v['status'] == 200, (i, v.get('status'))
    assert gs == 'ON_SALE' and v['isSelling'] is True, (i, gs, v.get('isSelling'))
    assert v['price'] == x['price'] and v['was'] == x['was'] and v['disc'] == x['disc'], (i, v['price'], x['price'], v['was'], x['was'], v['disc'], x['disc'])
    assert v['isSoldOut'] is False and v['isBuyable'] is True and not v['soldout_word'], (i, v.get('isSoldOut'), v.get('isBuyable'), v.get('soldout_word'))

# G마켓 new-20261221-2: web_fetch 결과(76%·기존가 39,600원·9,290원 쿠폰가·무료배송 한진택배·12/24 출발·12/26 도착 88%·제주 3,000/도서산간 5,000·새상품·품절 표기 없음)
gm = gm_sel[0]
assert gm['price'] == 9290 and gm['was'] == 39600 and gm['disc'] == 76

# ---------- 2) update sourceNote + checked for the 24 verified targets ----------
for x in d['deals']:
    i = x['id']
    if i not in tset or i == REPLACE_ID:
        continue
    if x['source'] == '오늘의집':
        gid = x['url'].split('/goods/')[1].split('?')[0]
        v = oh[gid]
        txt = '12/23 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(v['reviewCount'], ','))
    else:
        txt = '12/23 %s 재확인(web_fetch 직접 확인 · 9,290원 쿠폰가·기존가 39,600원(76%%) 유지 · 무료배송 한진택배 · 12/24(목) 출발 예정 · 12/26(토)까지 도착 확률 88%% · 제주 3,000원/도서산간 5,000원 · 품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) replace STOPPED new-20261223-c3 with new-20261223-c6 (감귤) ----------
KEYS = ["id", "name", "brand", "price", "was", "disc", "unitLabel", "unitValue", "unitBase", "unitWord",
        "badges", "condition", "source", "sourceNote", "checked", "url", "refUrl", "note", "ages", "cat", "emoji", "image", "addedAt"]

GID = '3794862'
r = vc[GID]
img = imgc[GID]
assert r['status'] == 200 and r['goodsStatus'] == 'ON_SALE' and r['isSelling'] is True, GID
assert r['isSoldOut'] is False and r['isBuyable'] is True and not r['soldout_word'], GID
price, was = r['price'], r['was']
disc = int((was - price) / was * 100)
assert disc == r['disc'] == 89, (disc, r['disc'])
assert img['ok'] and img['status'] == 200 and min(img['w'], img['h']) >= 640, img
assert price == 8900 and was == 83900
assert r['reviewCount'] == 43 and str(r['reviewAvg']) == '4.6', (r['reviewCount'], r['reviewAvg'])

NEW_ID = 'new-20261223-c6'
assert not any(x['id'] == NEW_ID for x in d['deals'])
assert not any(x['url'] == 'https://store.ohou.se/goods/%s' % GID for x in d['deals'])

new_row = dict(zip(KEYS, [
    NEW_ID,
    '식식한상 제주직송 조생 노지감귤 9kg 외 감귤 만감류',
    '식식한상',
    price,
    was,
    disc,
    '',
    None,
    None,
    '',
    ['무료배송'],
    '83,900 → 8,900원(89%) · 무료배송(제주/도서산간 5,000원) · 노지감귤 3kg/4.5kg/9kg × 중대과·소과·로얄과·프리미엄과 12개 옵션(최저가 옵션 기준) · 평일 12:00까지 결제 시 · 12/28(월) 이내 도착 예정 · 평점 4.6 · 리뷰 43',
    '오늘의집',
    '%s 오늘의집 상품 페이지 확인 · 정가 83,900원 → 8,900원(89%%) · 식식한상 제주직송 조생 노지감귤 9kg 외 감귤 만감류(원산지 제주특별자치도·감귤 국내산·노지감귤 3kg/4.5kg/9kg × 중대과 L/2L·소과 2S·로얄과 S/M·프리미엄과 S 12개 옵션·최저가 옵션 기준) · 무료배송(일반택배, 제주도/도서산간 지역 5,000원) · 평일 12:00까지 결제 시 · 12/28(월) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 4.6·리뷰 43·스크랩 23 · 이미지 og:image HTTP 200·%d×%d(640px 이상) · 교체 사유: 판매 중지(goodsStatus STOPPED·isSelling false)된 맛꾼 새콤달콤 논산 하우스 설향 딸기(new-20261223-c3, 23,900원)를 내려 같은 과일·채소 카테고리의 새 특가로 대체 등록' % (
        CHECKED, img['w'], img['h']),
    CHECKED,
    'https://store.ohou.se/goods/%s' % GID,
    '',
    '식식한상 제주직송 조생 노지감귤 9kg. 89% 할인 8,900원, 무료배송, 리뷰 43(4.6).',
    ['family', 'kids'],
    '과일·채소',
    '🍊',
    img['url'],
    STAMP,
]))

rep_idx = [i for i, x in enumerate(d['deals']) if x['id'] == 'new-20261223-c3']
assert len(rep_idx) == 1
d['deals'][rep_idx[0]] = new_row
print('  replaced new-20261223-c3 ->', NEW_ID, new_row['name'], new_row['price'], new_row['was'], new_row['disc'])


# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert past == [], [l['id'] for l in past]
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
for k in ['note', 'weekend', 'weekendNote', 'weekendUpdatedAt', 'gonggu', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
# untouched deals identical
for old in backup['deals']:
    if old['id'] in tset:
        continue
    if old['id'] == 'new-20261223-c3':
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
# targets: only sourceNote/checked changed
for old in backup['deals']:
    if old['id'] in tset and old['id'] != REPLACE_ID:
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# replaced row is at the same position
assert d['deals'][rep_idx[0]]['id'] == NEW_ID
assert 'new-20261223-c3' not in {x['id'] for x in deals}
# lives
assert d['lives'] == backup['lives']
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
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in sorted(d['lives'], key=lambda x: (x['date'], x['time']))[:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'leaves': [], 'added_lives': [], 'replaced': {'new-20261223-c3': NEW_ID}},
          open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False)
