# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-2100'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
NOWISO = STAMP

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2100_1222.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 27, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 27}, Counter(x['source'] for x in sel)
kept, repl = [], []
for x in sel:
    i = x['id']
    v = oh.get(i)
    assert v and v['status'] == 200, (i, v)
    if (str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was'])
            and abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0
            and v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word']):
        kept.append(i)
    else:
        repl.append(i)
print('kept', len(kept), 'repl', len(repl), repl)
assert len(kept) == 25, len(kept)
assert set(repl) == {'new-20261220-b25', 'new-20261220-b27'}, repl
# confirm price increases
assert str(oh['new-20261220-b25']['price']) == '15900' and str(oh['new-20261220-b25']['reg']) == '29900', oh['new-20261220-b25']
assert str(oh['new-20261220-b27']['price']) == '11900' and str(oh['new-20261220-b27']['reg']) == '20900', oh['new-20261220-b27']

# ---------- 2) apply checked + sourceNote for 25 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) replace b25 (가격 인상) -> new-20261222-4 (사과), b27 (가격 인상) -> new-20261222-5 (샐러드) ----------
c = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
a = c['3084211']; s = c['3368377']
assert a['status'] == 200 and a['name'] == '[산지직송] 시나노골드 햇 사과 5kg 실중량 외 사이즈 / 중량 선택가능', a
assert a['brand'] == '산해직송' and a['price'] == 8900 and a['was'] == 30000 and a['disc'] == 70, a
assert a['isSoldOut'] is False and a['isBuyable'] is True and a['soldout_word'] is False, a
assert a['img_status'] == 200 and a['img_size'] == [1000, 1000], a
assert s['status'] == 200 and s['name'] == '[농협선별] 유러피안 샐러드 1kg 4종 대용량 야채믹스 / 채소믹스 / 프릴아이스', s
assert s['brand'] == '농협' and s['price'] == 8900 and s['was'] == 19900 and s['disc'] == 55, s
assert s['isSoldOut'] is False and s['isBuyable'] is True and s['soldout_word'] is False, s
assert s['img_status'] == 200 and s['img_size'] == [1000, 1000], s

new_apple = {
    "id": "new-20261222-4",
    "name": "산해직송 [산지직송] 시나노골드 햇 사과 5kg 실중량 외 사이즈 / 중량 선택가능",
    "brand": "산해직송",
    "price": 8900,
    "was": 30000,
    "disc": 70,
    "unitLabel": "",
    "unitValue": None,
    "unitBase": None,
    "unitWord": "",
    "badges": ["무료배송"],
    "condition": "30,000 → 8,900원(70%) · 무료배송(제주/도서 5,000원) · 2~10kg·과 크기별 16개 옵션(최저가 옵션 기준) · 12/24(목) 이내 도착 86% · 리뷰 278(4.5) · 상품 쿠폰 890원",
    "source": "오늘의집",
    "sourceNote": ("2026-12-22 %s 오늘의집 상품 페이지 확인 · 정가 30,000원 → 8,900원(70%%) · 산해직송 [산지직송] 시나노골드 햇 사과 5kg 실중량 외 사이즈/중량 선택가능"
                   "(국내산·2kg/3kg/5kg/10kg·과 크기별 16개 옵션·최저가 옵션 기준) · 무료배송(제주도/도서산간 5,000원)"
                   " · 12/24(목) 이내 도착 86%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.5·리뷰 278·스타일링샷 178"
                   " · 상품 쿠폰 890원 · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: 가격 인상(11,490원 61%% → 15,900원 47%%)된 늘신선 프리미엄 토망고 500g×4팩(2kg, 청포도/망고향)(new-20261220-b25)을 내려 같은 과일·채소 카테고리의 새 특가로 대체 등록") % CHECKED,
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3084211",
    "refUrl": "",
    "note": "산해직송 산지직송 시나노골드 햇 사과(2~10kg·과 크기 선택). 70% 할인 8,900원, 무료배송, 리뷰 278(4.5).",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🍎",
    "image": a['og_image'],
    "addedAt": NOWISO,
}
new_salad = {
    "id": "new-20261222-5",
    "name": "농협 [농협선별] 유러피안 샐러드 1kg 4종 대용량 야채믹스 / 채소믹스 / 프릴아이스",
    "brand": "농협",
    "price": 8900,
    "was": 19900,
    "disc": 55,
    "unitLabel": "100g당",
    "unitValue": 890,
    "unitBase": 1000,
    "unitWord": "g",
    "badges": ["무료배송"],
    "condition": "19,900 → 8,900원(55%) · 무료배송(제주 3,000원·도서산간 5,000원) · 1kg(로메인·카이피라·프릴아이스·버터헤드 4종) · 100g당 890원 · 평일 12:00까지 결제 시 오늘 출발 · 12/24(목) 이내 도착 83% · 리뷰 760(4.8) · 상품 쿠폰 890원",
    "source": "오늘의집",
    "sourceNote": ("2026-12-22 %s 오늘의집 상품 페이지 확인 · 정가 19,900원 → 8,900원(55%%) · 농협 [농협선별] 유러피안 샐러드 1kg 4종 대용량 야채믹스/채소믹스/프릴아이스"
                   "(국내산 전북특별자치도·로메인/카이피라/프릴아이스/버터헤드·냉장보관·1kg·100g당 890원) · 무료배송(제주 3,000원·도서산간 5,000원)"
                   " · 평일 12:00까지 결제 시 오늘 출발·12/24(목) 이내 도착 83%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.8·리뷰 760·스타일링샷 575"
                   " · 상품 쿠폰 890원 · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: 가격 인상(8,300원 60%% → 11,900원 43%%)된 늘신선 [부여] 무농약 GAP 유러피안 샐러드 채소 1kg(new-20261220-b27)을 내려 같은 과일·채소 카테고리의 새 특가로 대체 등록") % CHECKED,
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3368377",
    "refUrl": "",
    "note": "농협선별 유러피안 샐러드 1kg 4종(로메인·카이피라·프릴아이스·버터헤드). 55% 할인 8,900원, 100g당 890원, 무료배송, 리뷰 760(4.8).",
    "ages": ["family", "kids"],
    "cat": "과일·채소",
    "emoji": "🥬",
    "image": s['og_image'],
    "addedAt": NOWISO,
}
idx1 = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261220-b25')
idx2 = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261220-b27')
assert d['deals'][idx1]['cat'] == '과일·채소' and d['deals'][idx2]['cat'] == '과일·채소'
d['deals'][idx1] = new_apple
d['deals'][idx2] = new_salad
print('replaced b25 -> new-20261222-4 at', idx1, '/ b27 -> new-20261222-5 at', idx2)

# ---------- 4) 72시간 규칙 ----------
expired = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('expired >=72h:', expired)
assert expired == [], expired
oldest = sorted(d['deals'], key=lambda x: x['addedAt'])[:3]
for o in oldest:
    print('  oldest', o['id'], o['addedAt'], round((NOW - datetime.datetime.fromisoformat(o['addedAt'])).total_seconds() / 3600, 2), 'h')

# ---------- 5) lives: 지난 방송 제거 (<= NOW) ----------
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', len(past))
for l in sorted(past, key=lambda x: (x['date'], x['time'], x['id'])):
    print('  remove', l['id'], l['date'], l['time'], l['platform'], l['title'][:50])
past_ids = {p['id'] for p in past}
assert len(past) == 3, len(past)
assert past_ids == {'lv-20261222-2103300', 'lv-20261222-2132424', 'lv-20261222-2132744'}, past_ids
assert all(p['date'] == '2026-12-22' and p['time'] == '20:30' for p in past)
d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]

# ---------- 6) lives: 신규 0건 (21시 캘린더 재수집 — 신규 후보 중 육아·키즈·식료품 0) ----------
d['lives'].sort(key=lambda l: (l['date'], l['time']))
d['updatedAt'] = STAMP

# ---------- 7) 보존·최종 검증 ----------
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
new_ids = {new_apple['id'], new_salad['id']}
repl_ids = {'new-20261220-b25', 'new-20261220-b27'}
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
exp_lives = [l for l in backup['lives'] if l['id'] not in past_ids]
exp_lives.sort(key=lambda l: (l['date'], l['time']))
assert d['lives'] == exp_lives
assert len(d['lives']) == 80, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 80 and len({l['url'] for l in d['lives']}) == 80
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

# ---------- 8) build & EMBEDDED check ----------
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
