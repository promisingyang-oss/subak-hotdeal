# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1800'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1800_1222.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 23, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 14, '29CM': 8, 'G마켓': 1}, Counter(x['source'] for x in sel)
for x in sel:
    i = x['id']
    calc = (x['was'] - x['price']) / x['was'] * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], round(calc, 2))
    if x['source'] == '오늘의집':
        v = oh.get(i)
        assert v and v['status'] == 200, (i, v)
        assert str(v['price']) == str(x['price']), (i, v['price'], x['price'])
        assert str(v['reg']) == str(x['was']), (i, v['reg'], x['was'])
        assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    elif x['source'] == '29CM':
        v = v29.get(i)
        assert v and v.get('imp') and v.get('len', 0) > 20000, (i, v)
        assert v['strike'] and v['strike'][0] == format(x['was'], ',') + '원', (i, v['strike'], x['was'])
        if i == 'new-20261220-a5':
            assert v['price_raw'] == format(x['price'], ',') + '원', (i, v['price_raw'], x['price'])
            assert v['soldout'] is True and v['soldout_opt'] == 2 and v['onstock'] == 13, (i, v)
            assert '일부 사이즈(190) 일시품절' in x['condition']
        elif i == 'new-20261220-a6':
            assert x['price'] == 21680 and x['disc'] == 46 and x['was'] == 39800, (i, x['price'])
            assert v['price_raw'] == '20,030원', (i, v['price_raw'])
            assert round((39800 - 20030) / 39800 * 100) == 50
            assert v['soldout_opt'] == 0 and v['onstock'] > 0 and v['soldout'] is False, (i, v)
        else:
            assert v['price_raw'] == format(x['price'], ',') + '원', (i, v['price_raw'], x['price'])
            assert v['soldout_opt'] == 0 and v['onstock'] > 0, (i, v)
    else:  # G마켓 — web_fetch 확인 결과
        assert i == 'new-20261221-2'
        assert x['price'] == 9290 and x['was'] == 39600 and x['disc'] == 76

# ---------- 2) apply checked + sourceNote (유지 22 · 인하 1) ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    elif x['source'] == '29CM':
        if i == 'new-20261220-a5':
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·190 사이즈 1개 옵션만 일시품절(SOLD_OUT), 200~240 5개 사이즈 판매중(ON_STOCK)·상품 판매중) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
        elif i == 'new-20261220-a6':
            # 가격 인하: 21,680원(46%) → 20,030원(50%)
            x['price'] = 20030
            x['disc'] = 50
            x['condition'] = '클리어런스 · 39,800 → 20,030원(50%) · 배송비 3,000원(6만원 이상 무료배송) · 제주/도서 5,000원 추가 · 리뷰 3(4.5) · 사이즈 70~85'
            x['note'] = '엠엠즈 Daymood 데이무드 슬릭핏 키즈 주니어 오픈 잠옷. 50% 클리어런스.'
            txt = '12/22 %s 재확인(29CM 화면 표시가 21,680원 → 20,030원(46%%→50%%)으로 인하·정가 39,800원·옵션 ON_STOCK·품절 표기 없음) → 인하 반영해 유지' % CHECKED[11:]
            print('PRICE DOWN', i, 21680, '->', 20030)
        else:
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 ON_STOCK·품절 표기 없음) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
    else:
        txt = '12/22 %s 재확인(G마켓 상품 페이지 web_fetch: 9,290원 쿠폰가·기존가 39,600원(76%%) 유지·토토헤로스·무료배송 한진택배·12/23(수) 출발 예정·12/24(목)까지 도착 확률 88%%·제주도 3,000원/도서산간 5,000원·품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) 72시간 규칙 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
oldest = sorted(d['deals'], key=lambda x: x['addedAt'])[:3]
for o in oldest:
    print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---------- 4) lives: 지난 방송 제거 (<= NOW) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
for l in sorted(past, key=lambda x: (x['date'], x['time'], x['id'])):
    print('  remove', l['id'], l['date'], l['time'], l['platform'], l['title'][:50])
past_ids = {p['id'] for p in past}
assert len(past) == 1, len(past)
assert past_ids == {'lv-20261222-2090214'}, past_ids
assert all(p['time'] == '18:00' for p in past)
d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]

# ---------- 5) lives: 신규 0건 (18시 캘린더 재수집 · 육아·키즈·식료품 신규 없음) ----------
new_lives = []
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 6) 보존·최종 검증 ----------
for k in ['weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
assert len(d['deals']) == 100
assert [x['id'] for x in d['deals']] == [x['id'] for x in backup['deals']]
assert all(x['checked'] <= CHECKED for x in d['deals'])
for a, b in zip(d['deals'], backup['deals']):
    if a['id'] not in tset:
        assert a == b, a['id']
    elif a['id'] == 'new-20261220-a6':
        assert a['price'] == 20030 and a['disc'] == 50 and a['was'] == b['was']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
    else:
        assert a['price'] == b['price'] and a['was'] == b['was'] and a['disc'] == b['disc'], a['id']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'])

exp_lives = [l for l in backup['lives'] if l['id'] != 'lv-20261222-2090214']
assert d['lives'] == exp_lives
assert len(d['lives']) == 87, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 87 and len({l['url'] for l in d['lives']}) == 87
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['source'] for x in d['deals']))
print(Counter(x['cat'] for x in d['deals']))
print('lives by date:', sorted(Counter(l['date'] for l in d['lives']).items()))
print('lives by platform:', Counter(l['platform'] for l in d['lives']))
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('next live:', earliest['date'], earliest['time'], earliest['platform'], earliest['title'])

# ---------- 7) build & EMBEDDED check ----------
r = subprocess.run([sys.executable, 'build.py'], cwd='/workspace/subak-hotdeal', capture_output=True, text=True)
print('build rc', r.returncode, r.stdout.strip()[-300:], r.stderr.strip()[-300:])
html = open('/workspace/subak-hotdeal/index.html', encoding='utf-8').read()
m = re.search(r'const EMBEDDED\s*=\s*(\{.*?\});\s*\n', html, re.S)
if not m:
    m = re.search(r'EMBEDDED\s*=\s*(\{.*\})', html)
assert m, 'EMBEDDED not found'
emb = json.loads(m.group(1))
assert emb == d, 'EMBEDDED mismatch'
print('EMBEDDED matches deals.json:', len(emb['deals']), len(emb['lives']), len(emb['weekend']), len(emb['gonggu']), emb['updatedAt'])
