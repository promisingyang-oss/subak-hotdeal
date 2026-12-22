# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-2200'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
NOWISO = STAMP

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2200_1222.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify29.json', encoding='utf-8'))
gm = json.load(open(W + '/verify_gm_web_fetch.json', encoding='utf-8'))
cands = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions: 23건 (18:06 구간) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 23, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 14, '29CM': 8, 'G마켓': 1}, Counter(x['source'] for x in sel)

kept = []
# 오늘의집 14
oh_ids = [x['id'] for x in sel if x['source'] == '오늘의집']
assert len(oh_ids) == 14
for x in sel:
    if x['source'] != '오늘의집':
        continue
    i = x['id']; v = oh[i]
    assert v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v, x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    kept.append(i)

# 29CM 8
v29map = {r['id']: r for r in v29}
sc_ids = [x['id'] for x in sel if x['source'] == '29CM']
assert len(sc_ids) == 8
for x in sel:
    if x['source'] != '29CM':
        continue
    i = x['id']; r = v29map[i]
    assert r.get('imp') == 'chrome110' and r.get('price_raw'), (i, r)
    assert r['price_raw'].replace(',', '').replace('원', '').strip() == str(x['price']), (i, r['price_raw'], x['price'])
    assert r['strike'] and r['strike'][0].replace(',', '').replace('원', '').strip() == str(x['was']), (i, r['strike'], x['was'])
    if i == 'new-20261220-a5':
        assert r['soldout'] is True and r['onstock'] > 0, r
        # parse options: 190 SOLD_OUT, 200~240 ON_STOCK
        h = open(W + '/pages/scm_%s.html' % i, encoding='utf-8').read().replace('\\"', '"').replace('\\\\', '\\')
        opts = {}
        for m in re.finditer(r'"optionId":(\d+),"optionStatusTypeName":"([A-Z_]+)","optionStatusTypeDescription":"([^"]+)","isSoldOut":(true|false),"isVisible":true,"optionName":"([^"]+)"', h):
            opts[m.group(5)] = m.group(2)
        assert opts == {'[사이즈]190': 'SOLD_OUT', '[사이즈]200': 'ON_STOCK', '[사이즈]210': 'ON_STOCK', '[사이즈]220': 'ON_STOCK', '[사이즈]230': 'ON_STOCK', '[사이즈]240': 'ON_STOCK'}, opts
    else:
        assert r['soldout'] is False and r['onstock'] > 0, (i, r)
    kept.append(i)

# G마켓 1
assert gm['id'] == 'new-20261221-2' and gm['price'] == 9290 and gm['was'] == 39600 and gm['disc'] == 76 and gm['soldout_word'] is False, gm
gmx = next(x for x in sel if x['id'] == 'new-20261221-2')
assert gmx['price'] == gm['price'] and gmx['was'] == gm['was'] and gmx['disc'] == gm['disc']
kept.append('new-20261221-2')
assert len(kept) == 23 and set(kept) == tset

# ---------- 2) apply checked + sourceNote for 23 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
            CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    elif x['source'] == '29CM':
        r = v29map[i]
        if i == 'new-20261220-a5':
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·190 사이즈 1개 옵션만 일시품절(SOLD_OUT), 200~240 5개 사이즈 판매중(ON_STOCK)·상품 판매중) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
        else:
            txt = '12/22 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·옵션 ON_STOCK·품절 표기 없음) → 유지' % (
                CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'])
    else:  # G마켓
        txt = '12/22 %s 재확인(G마켓 상품 페이지 web_fetch: 9,290원 쿠폰가·기존가 39,600원(76%%) 유지·토토헤로스·무료배송 한진택배·12/23(수) 출발 예정·12/24(목)까지 도착 확률 88%%·제주도 3,000원/도서산간 5,000원·품절 표기 없음) → 유지' % CHECKED[11:]
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) 72시간 규칙: 19-3 / 19-4 교체 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == ['new-20261219-3', 'new-20261219-4'], expired
for o in sorted(d['deals'], key=lambda x: x['addedAt'])[:4]:
    print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 3), 'h')

b = cands['923518']; t = cands['4278428']
assert b['status'] == 200 and b['name'] == '밤보그린 기저귀 2단계 밴드형 30매x6팩 1박스' and b['brand'] == 'bambo', b
assert b['price'] == 52900 and b['was'] == 120000 and b['disc'] == 55, b
assert b['isSoldOut'] is False and b['isBuyable'] is True and b['soldout_word'] is False, b
assert b['img_status'] == 200 and b['img_size'] == [1000, 1000], b
assert t['status'] == 200 and t['name'] == '트루맘 비오타민 플러스 90g 3캔' and t['brand'] == '일동후디스', t
assert t['price'] == 35700 and t['was'] == 68400 and t['disc'] == 47, t
assert t['isSoldOut'] is False and t['isBuyable'] is True and t['soldout_word'] is False, t
assert t['img_status'] == 200 and t['img_size'] == [1000, 1000], t

new_diaper = {
    "id": "new-20261222-6",
    "name": "밤보그린 기저귀 2단계 밴드형 30매x6팩 1박스",
    "brand": "bambo",
    "price": 52900,
    "was": 120000,
    "disc": 55,
    "unitLabel": "1팩당",
    "unitValue": 8817,
    "unitBase": 6,
    "unitWord": "팩",
    "badges": ["무료배송"],
    "condition": "120,000 → 52,900원(55%) · 무료배송 · 2단계 밴드형 30매×6팩 1박스(1팩당 8,817원) · 지금 주문 시 내일 출발 · 12/24(목) 이내 도착 예정 · 리뷰 49(4.9) · 6개월 무이자할부",
    "source": "오늘의집",
    "sourceNote": ("2026-12-22 %s 오늘의집 상품 페이지 확인 · 정가 120,000원 → 52,900원(55%%) · bambo 밤보그린 기저귀 2단계 밴드형 30매×6팩 1박스"
                   "(180매·1팩당 8,817원·목재펄프·흰색) · 무료배송 · 지금 주문 시 내일 출발·12/24(목) 이내 도착 예정"
                   " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 49·스타일링샷 24 · 6개월 무이자할부"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: addedAt 72시간 경과(2026-12-19 22:06)한 꿈토리 뉴 넉넉한 점프 엠보싱 캡형 55gsm 100매 10팩(new-20261219-3, 8,900원·1매당 9원)을 내려 같은 기저귀·물티슈 카테고리의 새 특가로 대체 등록") % CHECKED,
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/923518",
    "refUrl": "",
    "note": "bambo 밤보그린 기저귀 2단계 밴드형 30매×6팩 1박스(180매). 55% 할인 52,900원, 1팩당 8,817원, 무료배송, 리뷰 49(4.9).",
    "ages": ["infant"],
    "cat": "기저귀·물티슈",
    "emoji": "🧷",
    "image": b['og_image'],
    "addedAt": NOWISO,
}
new_formula = {
    "id": "new-20261222-7",
    "name": "일동후디스 트루맘 비오타민 플러스 90g 3캔",
    "brand": "일동후디스",
    "price": 35700,
    "was": 68400,
    "disc": 47,
    "unitLabel": "1캔당",
    "unitValue": 11900,
    "unitBase": 3,
    "unitWord": "캔",
    "badges": ["무료배송"],
    "condition": "68,400 → 35,700원(47%) · 무료배송(도서산간 3,000원·제주 배송 불가) · 90g×3캔 · 1캔당 11,900원 · 12/28(월) 이내 도착 예정 · 리뷰 100(4.9) · 구매 TOP 50 분유",
    "source": "오늘의집",
    "sourceNote": ("2026-12-22 %s 오늘의집 상품 페이지 확인 · 정가 68,400원 → 35,700원(47%%) · 일동후디스 트루맘 비오타민 플러스 90g×3캔"
                   "(1캔당 11,900원·옵션: 트루맘 비오타민 플러스 3캔) · 무료배송(도서산간 3,000원·제주도 배송 불가) · 12/28(월) 이내 도착 예정"
                   " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.9·리뷰 100·스타일링샷 67 · 구매 TOP 50(분유 순위)"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: addedAt 72시간 경과(2026-12-19 22:06)한 남양유업 임페리얼XO 골드 800g 1단계 2단계 3단계 6개입(new-20261219-4, 123,440원·1캔당 20,573원)을 내려 같은 분유·이유식 카테고리의 새 특가로 대체 등록") % CHECKED,
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4278428",
    "refUrl": "",
    "note": "일동후디스 트루맘 비오타민 플러스 90g 3캔. 47% 할인 35,700원, 1캔당 11,900원, 무료배송, 구매 TOP 50, 리뷰 100(4.9).",
    "ages": ["infant", "toddler"],
    "cat": "분유·이유식",
    "emoji": "🍼",
    "image": t['og_image'],
    "addedAt": NOWISO,
}
idx1 = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261219-3')
idx2 = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261219-4')
assert d['deals'][idx1]['cat'] == '기저귀·물티슈' and d['deals'][idx2]['cat'] == '분유·이유식'
d['deals'][idx1] = new_diaper
d['deals'][idx2] = new_formula
print('replaced 19-3 -> new-20261222-6 at', idx1, '/ 19-4 -> new-20261222-7 at', idx2)

# ---------- 4) lives: 지난 방송 제거 (<= CHECKED) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
for l in sorted(past, key=lambda x: (x['date'], x['time'], x['id'])):
    print('  remove', l['id'], l['date'], l['time'], l['platform'], l['title'][:50])
assert past == [], past
# 라이브 신규 0건(22시 캘린더 재수집: 육아·키즈·식료품 신규 후보 0) — lives 그대로
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 5) 보존·최종 검증 ----------
for k in ['weekend', 'gonggu', 'note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d[k] == backup[k], k
assert len(d['deals']) == 100
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]
for x in d['deals']:
    if x.get('was'):
        assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'])
assert all(x['checked'] <= CHECKED for x in d['deals'])
new_ids = {new_diaper['id'], new_formula['id']}
repl_ids = {'new-20261219-3', 'new-20261219-4'}
seen_new = 0
for k in range(len(backup['deals'])):
    a0, b0 = d['deals'][k], backup['deals'][k]
    if a0['id'] in new_ids:
        assert b0['id'] in repl_ids, b0['id']
        seen_new += 1
    elif a0['id'] in repl_ids:
        raise AssertionError('replaced id remains ' + a0['id'])
    elif a0['id'] not in tset:
        assert a0 == b0, a0['id']
    else:
        assert a0['price'] == b0['price'] and a0['was'] == b0['was'] and a0['disc'] == b0['disc'], a0['id']
        assert a0['checked'] == CHECKED and a0['sourceNote'].startswith(b0['sourceNote'] + ' · '), a0['id']
assert seen_new == 2
assert d['lives'] == backup['lives']
assert len(d['lives']) == 80, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 80 and len({l['url'] for l in d['lives']}) == 80
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
assert not [x for x in d['deals'] if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
print(Counter(x['source'] for x in d['deals']))
print(Counter(x['cat'] for x in d['deals']))
print('lives by date:', sorted(Counter(l['date'] for l in d['lives']).items()))
print('lives by platform:', Counter(l['platform'] for l in d['lives']))
earliest = min(d['lives'], key=lambda l: (l['date'], l['time']))
print('next live:', earliest['date'], earliest['time'], earliest['platform'], earliest['title'])

# ---------- 6) build & EMBEDDED check ----------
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
