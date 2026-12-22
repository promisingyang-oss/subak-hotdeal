# -*- coding: utf-8 -*-
import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-1100'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
SHORT = NOW.strftime('%m/%d %H:%M')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1100_1222.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
print('CHECKED', CHECKED, 'STAMP', STAMP)

by_id = {x['id']: x for x in d['deals']}

# ---------- 1) verify assertions: 22건 전부 오늘의집, 가격·정가·재고 일치 ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 22, len(sel)
assert Counter(x['source'] for x in sel) == {'오늘의집': 22}, Counter(x['source'] for x in sel)
for x in sel:
    i = x['id']; v = ver.get(i)
    assert v and v['status'] == 200, (i, v)
    assert str(v['price']) == str(x['price']), (i, v['price'], x['price'])
    assert str(v['reg']) == str(x['was']), (i, v['reg'], x['was'])
    assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (i, v)
    calc = (x['was'] - x['price']) / x['was'] * 100
    assert abs(calc - x['disc']) < 1.0, (i, x['disc'], round(calc, 2))

# ---------- 2) apply checked + sourceNote (유지 22) ----------
for x in d['deals']:
    i = x['id']
    if i not in tset:
        continue
    v = ver[i]
    txt = '12/22 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·리뷰 %s) → 유지' % (
        CHECKED[11:], format(x['price'], ','), format(x['was'], ','), x['disc'], v['rev'])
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
d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]
assert len(past) == 21, len(past)
assert sum(1 for p in past if p['time'] == '10:30') == 1 and sum(1 for p in past if p['time'] == '11:00') == 20

# ---------- 5) lives: 신규 3건 보충 ----------
new_lives = [
    {
        "id": "lv-20261223-2087312",
        "date": "2026-12-23",
        "time": "10:30",
        "platform": "네이버 쇼핑라이브",
        "title": "[크리스마스 D-2] 긴급 앵콜🚨인기 아띠 ~50% 타임딜+5% 적립",
        "tag": "인기 아띠만을 모아 소개해요",
        "note": "코코지하우스 · [라이브 전용] 코코지 하우스와 퍼펙트 패키지 344,100원 → 262,500원(23%%) · 코코지 · 상품 2종 (12/22 %s 네이버 캘린더 dc:6 키즈 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2087312",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMThfMTYg/MDAxNzk3NTc1Njg5Mjk0.foG1tHtBJoIThta21QJDPJX_cKJGyK_aQCj0J_GTyYYg.o-lvbo3_pJ2q8LC5w4QMdWpWWwN5t4yq8VmFVX69jIwg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261229-2094023",
        "date": "2026-12-29",
        "time": "09:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]12월 농협안심한우 라이브",
        "tag": "농협안심한우 LIVE 특가!",
        "note": "농협안심한우 · 농협안심한우 1등급 한우 등심 골라 담기 소고기 선물세트 40,800원 → 23,800원(41%%) · 무료배송 · 안심한우축산 · 상품 5종 (12/22 %s 네이버 캘린더 dc:2 푸드 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2094023",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjFfMTM2/MDAxNzk3ODI2NjMzMDEw.QYvhuuoHvcqE7wyTZBSBTEb7xK1ThRvjQfMk4t_566sg.v5uVAFzxmV2Vq1bVUkMte6ReqBE4fk_sJpQ44vOfv0Qg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261229-2098921",
        "date": "2026-12-29",
        "time": "19:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍] 우리가족 무항생제 한우사골진국으로 건강하게 !",
        "tag": "라이브 방송 중 안내❤️",
        "note": "함흥평양냉면&한우설렁탕 · 무항생제한우 사골곰탕 설렁탕 사골 진국 떡국 육수 아이곰탕 500g 6팩 39,900원 → 28,400원(28%%) · 무료배송 · 아리향에프엔비 · 상품 3종 (12/22 %s 네이버 캘린더 dc:2 푸드 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2098921",
        "image": "https://g-selected.pstatic.net/MjAyNjExMDNfMjMy/MDAxNzkzNjc2MTEzOTUz.BsW9skvbpYnuyMZBZIx1QXY1zF6YMKlLE7TC_MOceE4g.BBfLHVA1lDk0wiq-yuP8eI744JHbVlbckdk6qqeaPU4g.PNG/image.png?type=w600_q90",
    },
]
for nl in new_lives:
    assert not any(l['id'] == nl['id'] or l['url'] == nl['url'] for l in d['lives']), nl['id']
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = STAMP

# ---------- 6) 보존·최종 검증 ----------
assert d['weekend'] == backup['weekend']
assert d['gonggu'] == backup['gonggu']
for k in ['note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d.get(k) == backup.get(k), k
assert len(d['deals']) == 100
assert [x['id'] for x in d['deals']] == [x['id'] for x in backup['deals']]
assert all(x['checked'] <= CHECKED for x in d['deals'])
for a, b in zip(d['deals'], backup['deals']):
    if a['id'] not in tset:
        assert a == b, a['id']
    else:
        assert a['price'] == b['price'] and a['was'] == b['was'] and a['disc'] == b['disc'], a['id']
        assert a['checked'] == CHECKED and a['sourceNote'].startswith(b['sourceNote'] + ' · '), a['id']
assert len({x['id'] for x in d['deals']}) == 100
assert len({x['url'] for x in d['deals']}) == 100
assert len({x['name'] for x in d['deals']}) == 100
assert all(x['image'] for x in d['deals'])
assert not [x for x in d['deals'] if x['was'] and x['price'] >= x['was']]

assert len(d['lives']) == len(backup['lives']) - len(past) + len(new_lives) == 98, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l['image'] for l in d['lives'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])
assert all(l['id'] not in {b['id'] for b in backup['lives']} or l in backup['lives'] for l in d['lives'])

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
