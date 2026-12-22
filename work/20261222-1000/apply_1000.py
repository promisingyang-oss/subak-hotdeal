import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1000'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
SHORT = NOW.strftime('%m/%d %H:%M')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1222.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
ver29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

by_id = {x['id']: x for x in d['deals']}

# ---------- verify assertions ----------
ohou_ids = [x['id'] for x in d['deals'] if x['id'] in tset and x['source'] == '오늘의집']
for i in ohou_ids:
    x = by_id[i]; v = ver.get(i)
    assert v and v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']), (i, v['price'], x['price'])
    assert str(v['reg']) == str(x['was']), (i, v['reg'], x['was'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)

v29 = {r['id']: r for r in ver29}
cm_ids = [x['id'] for x in d['deals'] if x['id'] in tset and x['source'] == '29CM']
for i in cm_ids:
    x = by_id[i]; r = v29.get(i)
    assert r and r.get('imp'), (i, r)
    assert r['price_raw'].replace(',', '').replace('원', '') == str(x['price']), (i, r['price_raw'], x['price'])
    assert any(s.replace(',', '').replace('원', '') == str(x['was']) for s in r['strike']), (i, r['strike'], x['was'])
    assert r['soldout_opt'] == 0 or i == 'new-20261220-a5', (i, r)

gm_ids = [x['id'] for x in d['deals'] if x['id'] in tset and x['source'] == 'G마켓']
assert gm_ids == ['new-20261221-2'], gm_ids
assert len(ohou_ids) + len(cm_ids) + len(gm_ids) == len(targets) == 23

# ---------- apply checked + sourceNote ----------
for x in d['deals']:
    i = x['id']
    if i not in tset: continue
    if x['source'] == '오늘의집':
        v = ver[i]
        txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    elif x['source'] == '29CM':
        r = v29[i]
        if i == 'new-20261220-a5':
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·190 사이즈 1개 옵션만 일시품절(SOLD_OUT), 200~240 5개 사이즈 판매중(ON_STOCK)·상품 판매중) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
        else:
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 ON_STOCK·품절 표기 없음) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
            if i == 'new-20261220-a7':
                assert '일부 사이즈 품절' in x['condition']
                x['condition'] = x['condition'].replace(' · 일부 사이즈 품절', '')
                txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·100~140 전 사이즈 ON_STOCK·품절 표기 없음 → 유지, condition의 일부 사이즈 품절 문구 삭제)' % (
                    CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
    elif x['source'] == 'G마켓':
        txt = '12/22 %s 재확인(G마켓 상품 페이지 web_fetch: 9,290원 쿠폰가·기존가 39,600원(76%%) 유지·토토헤로스·무료배송 한진택배·12/23(수) 출발 예정·12/24(목)까지 도착 확률 88%%·제주도 3,000원/도서산간 5,000원·품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

d['updatedAt'] = STAMP

# ---------- lives: remove started ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past), [(l['id'], l['date'], l['time'], l['platform'], l['title'][:40]) for l in past])
past_ids = {p['id'] for p in past}
if past:
    d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]

# ---------- preservation checks ----------
assert d['weekend'] == backup['weekend']
assert d['gonggu'] == backup['gonggu']
for k in ['note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d.get(k) == backup.get(k), k
assert len(d['deals']) == 100
assert len(d['lives']) == len(backup['lives']) - len(past)
assert [x['id'] for x in d['deals']] == [x['id'] for x in backup['deals']]
assert all(x['checked'] <= CHECKED for x in d['deals'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
# only targets' checked changed
for a, b in zip(d['deals'], backup['deals']):
    if a['id'] not in tset:
        assert a == b, a['id']

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'lives', len(d['lives']), 'past removed', len(past))
print(Counter(x['checked'] for x in d['deals']))

# ---------- build and verify EMBEDDED ----------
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
