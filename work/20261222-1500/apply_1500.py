# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1500'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
NOWISO = STAMP

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1500_1222.json', encoding='utf-8'))
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

# ---------- 1) verify assertions ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 22, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 22}, Counter(x['source'] for x in sel)
kept = []
repl = None
for x in sel:
    i = x['id']
    v = oh.get(i)
    assert v and v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']) and str(v['reg']) == str(x['was']), (i, v['price'], v['reg'], x['price'], x['was'])
    assert abs((x['was'] - x['price']) / x['was'] * 100 - x['disc']) < 1.0, (i, x['disc'])
    if v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word']:
        kept.append(i)
    else:
        assert i == 'new-20261220-c2', (i, v)
        assert v['sold'] == 'true' and v['sold_word'] is True, v
        repl = i
print('kept', len(kept), 'repl', repl)
assert len(kept) == 21 and repl == 'new-20261220-c2'

# confirm c2 goodsStatus OUT_OF_STOCK in saved page
h2 = open(W + '/pages/new-20261220-c2.html', encoding='utf-8').read()
assert '"goodsStatus":"OUT_OF_STOCK"' in h2 and '일시품절' in h2

# ---------- 2) apply checked + sourceNote for 21 kept ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 3) replace new-20261220-c2 (일시품절) -> new-20261222-3 ----------
c = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))['4358336']
assert c['status'] == 200 and c['name'] == '스탠다드 뉴욕 키즈 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 3Color', c
assert c['brand'] == '오셀픽' and c['price'] == 23900 and c['was'] == 48900 and c['disc'] == 51, c
assert c['isSoldOut'] is False and c['isBuyable'] is True and c['soldout_word'] is False, c
assert c['img_status'] == 200 and c['img_size'] == [1000, 1000], c
new_deal = {
    "id": "new-20261222-3",
    "name": "스탠다드 뉴욕 키즈 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 3Color",
    "brand": "오셀픽",
    "price": 23900,
    "was": 48900,
    "disc": 51,
    "unitLabel": "",
    "unitValue": None,
    "unitBase": None,
    "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "48,900 → 23,900원(51%) · 배송비 3,000원(5만원 이상 무료배송) · 제주/도서 3,000원 추가 · 12/24(목) 이내 도착 예정 · 2~12세 권장(90~150) · 3color · 리뷰 없음",
    "source": "오늘의집",
    "sourceNote": ("2026-12-22 %s 오늘의집 상품 페이지 확인 · 정가 48,900원 → 23,900원(51%%) · 스탠다드 뉴욕 키즈 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 3Color"
                   "(2세 이상~12세 이하 권장·사이즈 90~150·색상 그린/블루/핑크·폴리에스터 96%%/스판덱스 4%%·2026.09 출시)"
                   " · 배송비 3,000원(50,000원 이상 무료배송·제주도/도서산간 3,000원) · 12/24(목) 이내 도착 예정"
                   " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 리뷰 0"
                   " · 이미지 og:image HTTP 200·1000×1000(640px 이상)"
                   " · 교체 사유: 일시품절(isSoldOut true·goodsStatus OUT_OF_STOCK·상품 페이지 '일시품절' 표기)된 윈저 홀리데이 스트라이프 긴팔 잠옷 세트 어린이 파자마 아동 홈웨어 2color(new-20261220-c2)를 내려 같은 키즈 카테고리 새 특가로 대체 등록") % CHECKED,
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4358336",
    "refUrl": "",
    "note": "오셀픽 스탠다드 뉴욕 키즈 긴팔 잠옷 세트(아동 2~12세, 3color). 51% 할인 23,900원.",
    "ages": ["kids"],
    "cat": "키즈",
    "emoji": "🌙",
    "image": c['og_image'],
    "addedAt": NOWISO,
}
idx = next(k for k, z in enumerate(d['deals']) if z['id'] == 'new-20261220-c2')
assert d['deals'][idx]['cat'] == '키즈'
d['deals'][idx] = new_deal
print('replaced new-20261220-c2 -> new-20261222-3 at index', idx)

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
d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]
assert len(past) == 1, len(past)
assert past_ids == {'lv-20261222-63232'}, past_ids

# ---------- 6) lives: 신규 0건 ----------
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
for a, b in zip(d['deals'], backup['deals']):
    if a['id'] == new_deal['id']:
        assert b['id'] == 'new-20261220-c2'
    elif a['id'] == repl:
        continue
    elif a['id'] not in tset:
        assert a == b, a['id']
    else:
        assert a['price'] == b['price'] and a['was'] == b['was'] and a['disc'] == b['disc'], a['id']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
assert d['lives'] == [l for l in backup['lives'] if l['id'] != 'lv-20261222-63232']
assert len(d['lives']) == 88
assert len({l['id'] for l in d['lives']}) == 88 and len({l['url'] for l in d['lives']}) == 88
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
assert len({x['id'] for x in d['deals']}) == 100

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
