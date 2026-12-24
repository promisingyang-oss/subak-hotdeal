# -*- coding: utf-8 -*-
import json, datetime, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1000'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 10, 13, tzinfo=KST):
    sys.exit('too early: 72h items reach due at 10:13')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1000_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = {r['id']: r for r in json.load(open(W + '/verify29.json', encoding='utf-8'))}


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 07:17 group, first 25 of 51 (5 29CM + 20 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['checked'] == '2026-12-24 07:17' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 07:17']
assert len(group) == 51 and group[:25] == targets, group[:25]

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261221-2', 'new-20261221-3', 'new-20261221-4'], overdue

# ---------- 2) verify the 25 kept targets ----------
kept = []
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        v = oh[i]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
        assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
        assert int(v['price']) == x['price'], (i, v['price'], x['price'])
        assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    else:
        assert x['source'] == '29CM', (i, x['source'])
        r = v29[i]
        assert r.get('imp') and r.get('price_raw'), (i, r)
        assert int(r['price_raw'].replace(',', '').replace('원', '')) == x['price'], (i, r['price_raw'], x['price'])
        assert r['strike'] and int(r['strike'][0].replace(',', '').replace('원', '')) == x['was'], (i, r['strike'], x['was'])
        assert r.get('soldout') is False, (i, r.get('soldout'))
    kept.append(i)

assert len(kept) == 25
print('kept verified:', len(kept))

# ---------- 3) update sourceNote + checked for kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = '12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ','))
    else:
        r = v29[i]
        txt = '12/24 %s 재확인(29CM 화면 표시가 %s원·정가 %s원(%s%%) 유지·품절 표기 없음) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'])
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace 3 overdue items ----------
def build_deal(new_id, name, brand, price, was, disc, badges, condition, sourceNote, url, note, ages, cat, emoji, image):
    return {
        "id": new_id, "name": name, "brand": brand, "price": price, "was": was, "disc": disc,
        "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
        "badges": badges, "condition": condition, "source": "오늘의집", "sourceNote": sourceNote,
        "checked": CHECKED, "url": url, "refUrl": "", "note": note, "ages": ages,
        "cat": cat, "emoji": emoji, "image": image, "addedAt": STAMP,
    }

REPL = {}

# 4-1) new-20261221-2 (G마켓 키즈) -> new-20261224-2 (티세르 테디베어 피치기모 아동 상하의 세트)
old = next(x for x in d['deals'] if x['id'] == 'new-20261221-2')
assert old['cat'] == '키즈' and old['source'] == 'G마켓'
new2 = build_deal(
    'new-20261224-2', '테지움 테디베어 딸기숲 피치기모 아동 상하의 세트', '티세르',
    29900, 62500, 52, ['조건부 무료배송'],
    '62,500 → 29,900원(52%) · 배송비 3,000원(70,000원 이상 무료배송) · 제주/도서 6,000원 추가 · 15:00까지 결제 시 오늘 출발 · 12/29(화) 이내 도착 예정 99% · 폴리에스터 95%/폴리우레탄 5% · 리뷰 2',
    '2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 62,500원 → 29,900원(52%%) · 티세르 테지움 테디베어 딸기숲 피치기모 아동 상하의 세트(폴리에스터 95%%/폴리우레탄 5%%·제조연월 25.10) · 배송비 3,000원(70,000원 이상 무료배송·제주도/도서산간 6,000원) · 15:00까지 결제 시 오늘 출발·12/29(화) 이내 도착 예정 99%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 2 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 10:13)한 G마켓 (10%%+8%%) 토토헤로스 SALE 크리스마스전에준비하는특별쇼핑/기모맨투맨/경량점퍼/상하복/보아점 겨울혜택가(new-20261221-2)를 내려 같은 키즈 카테고리 새 특가로 대체 등록' % CHECKED[11:],
    'https://store.ohou.se/goods/4005484',
    '티세르 테지움 테디베어 딸기숲 피치기모 아동 상하의 세트. 52% 할인 29,900원, 리뷰 2.',
    ['toddler', 'kids'], '키즈', '🧸',
    'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-482184457535616.jpg?w=1200',
)
REPL['new-20261221-2'] = new2

# 4-2) new-20261221-3 (오늘의집 키즈) -> new-20261224-3 (오셀픽 버밍엄 타탄 체크 피치기모 어린이 잠옷)
old = next(x for x in d['deals'] if x['id'] == 'new-20261221-3')
assert old['cat'] == '키즈' and old['source'] == '오늘의집'
new3 = build_deal(
    'new-20261224-3', '버밍엄 타탄 체크 피치기모 파자마 어린이 수면 잠옷 세트 3Color', '오셀픽',
    25900, 48900, 47, ['조건부 무료배송'],
    '48,900 → 25,900원(47%) · 배송비 3,000원(50,000원 이상 무료배송) · 제주/도서 3,000원 추가 · 15:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 · 사이즈 90~150 · 그린/블루/레드 3color · 리뷰 없음',
    '2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 48,900원 → 25,900원(47%%) · 오셀픽 버밍엄 타탄 체크 피치기모 파자마 어린이 수면 잠옷 세트 3Color(사이즈 90~150·그린/블루/레드·폴리에스터 94%%/스판덱스 6%%·제조연월 2026.09) · 배송비 3,000원(50,000원 이상 무료배송·제주도/도서산간 3,000원) · 15:00까지 결제 시 오늘 출발·12/28(월) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 0 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 10:13)한 아동 주니어 수면 잠옷 파자마 극세사 잠옷 실내복(new-20261221-3)을 내려 같은 키즈 카테고리 새 특가로 대체 등록' % CHECKED[11:],
    'https://store.ohou.se/goods/4358544',
    '오셀픽 버밍엄 타탄 체크 피치기모 파자마 어린이 수면 잠옷 세트(90~150, 3컬러). 47% 할인 25,900원.',
    ['kids'], '키즈', '🌙',
    'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571449166745664.jpg?w=1200',
)
REPL['new-20261221-3'] = new3

# 4-3) new-20261221-4 (오늘의집 유아용품) -> new-20261224-4 (예꼬맘 샤워 목욕 핸들)
old = next(x for x in d['deals'] if x['id'] == 'new-20261221-4')
assert old['cat'] == '유아용품' and old['source'] == '오늘의집'
new4 = build_deal(
    'new-20261224-4', '샤워 목욕 핸들 목욕도우미 베이직오리 택일', '예꼬맘',
    15000, 60000, 75, ['무료배송'],
    '60,000 → 15,000원(75%) · 무료배송(제주/도서산간 5,000원) · 평일 14:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 · 36개월 미만 · KC 인증 · 목욕용품 순위 1 · 리뷰 1',
    '2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 60,000원 → 15,000원(75%%) · 예꼬맘 샤워핸들 BP250902(펼쳤을 때 35×38×12cm·1,412g·ABS/PP/TPE/스테인리스·36개월 미만·KC 인증) · 무료배송(제주도/도서산간 5,000원) · 평일 14:00까지 결제 시 오늘 출발·12/28(월) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 목욕용품 순위 1·리뷰 1 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 10:13)한 신생아 백색소음기 수면 꿀잠 수유등 아기용품 출산선물 화이트노이즈(new-20261221-4)를 내려 같은 유아용품 카테고리 새 특가로 대체 등록' % CHECKED[11:],
    'https://store.ohou.se/goods/4333427',
    '예꼬맘 샤워 목욕 핸들 목욕도우미(36개월 미만). 75% 할인 15,000원 무료배송.',
    ['infant', 'toddler'], '유아용품', '🛁',
    'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-542400634192000.jpg?w=1200',
)
REPL['new-20261221-4'] = new4

for newd in REPL.values():
    assert abs(round((1 - newd['price'] / newd['was']) * 100) - newd['disc']) <= 1, newd['id']
    assert newd['id'] not in {x['id'] for x in d['deals']}
    assert newd['url'] not in {x['url'] for x in d['deals']}
    assert newd['name'] not in {x['name'] for x in d['deals']}
for k, v in REPL.items():
    idx = next(i for i, x in enumerate(d['deals']) if x['id'] == k)
    d['deals'][idx] = v
    print('replaced', k, '->', v['id'])

# ---------- 5) lives: remove started (<= NOW), add 3 new Naver kid lives ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 7 and {l['id'] for l in past} == {
    'lv-20261224-2092213', 'lv-20261224-2128756', 'lv-20261224-2131206',
    'lv-20261224-62585', 'lv-20261224-62713', 'lv-20261224-62786', 'lv-20261224-62860'}, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_lives = [
    {
        "id": "lv-20261227-2141426",
        "date": "2026-12-27",
        "time": "21:00",
        "platform": "네이버 쇼핑라이브",
        "title": "💜아특특! 프랭클린 아-주 알찬 혜택 라이브💜",
        "tag": "꼭 필요한 최소성분으로만🫧",
        "note": "FRANKLiiN 프랭클린 · 프랭클린 아기 세탁세제 무향 1L 신생아 고농축 중성세제 16,900원(정가 26,000원·35%%) · 무료배송 (12/24 %s 네이버 캘린더 12/27 키즈 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2141426",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjNfMjI2/MDAxNzk4MDAzMjk2Nzg3.6DpwGeUxkXo1f-qZVOBUU5ErVl-esBUFXrTrqfFkJygg.3omABTW1xV0tZVuCj_b2Gv1Y3LSyNnEWsm3DYowNTAsg.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261228-2141257",
        "date": "2026-12-28",
        "time": "10:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍]쿨&컬러 마스크 100원 딱, 1시간만🎉",
        "tag": "전제품 할인 중🎉",
        "note": "아이코코 공식몰 · 아이코코 KF94 소형마스크 어린이마스크 새부리형 레인보우컬렉션 10매 6,700원(정가 6,900원) · 전제품 할인 중 (12/24 %s 네이버 캘린더 12/28 키즈 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2141257",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjNfMjM2/MDAxNzk3OTk0MTQ2NTYz.sdHsyo-e4Z3RgI0gsqpb12K-3MdlZ6ixKXznkZINwRQg.6GtPKv1QGvgMqCd9MpL4PL0Tsuu4h4A04A5SjnzDMvYg.PNG/image.png?type=w600_q90",
    },
    {
        "id": "lv-20261228-2141025",
        "date": "2026-12-28",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "첫 놀잇감 풀세트 (오감, 두뇌, 언어발달) 핫딜+선물 핫딜전",
        "tag": "라이브단독구성 선물2종 증정",
        "note": "블루래빗 · NEW 오감발달 첫 놀잇감 전 17종 151,200원(정가 189,000원·20%%) · 무료배송 (12/24 %s 네이버 캘린더 12/28 키즈 탭 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2141025",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjNfMTM0/MDAxNzk3OTg1NTYzMzIx.NiNP70UaSzsCtsNdUDsyFph9aLdohuWxCzzDZaTaVYEg.82KARVL22VlBiJ3SQeF5_itp7hJW90SDC6Zr_TYHkzog.JPEG/image.jpg?type=w600_q90",
    },
]
for nl in new_lives:
    assert nl['id'] not in {l['id'] for l in d['lives']}
    assert nl['url'] not in {l['url'] for l in d['lives']}
    d['lives'].append(nl)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

d['updatedAt'] = STAMP

# ---------- 6) validations ----------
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
changed_ids = set(kept) | set(REPL)
for old in backup['deals']:
    if old['id'] in changed_ids:
        continue
    cur = next(x for x in deals if x['id'] == old['id'])
    assert cur == old, old['id']
assert {x['id'] for x in deals} == ({x['id'] for x in backup['deals']} - set(REPL)) | {v['id'] for v in REPL.values()}
for old in backup['deals']:
    if old['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == old['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(old['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), old['id']
        for k in old:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == old[k], (old['id'], k)
# replacement cats match removed cats
for k, v in REPL.items():
    old = next(x for x in backup['deals'] if x['id'] == k)
    assert old['cat'] == v['cat'], (k, old['cat'], v['cat'])
# lives
old_lives = {l['id']: l for l in backup['lives']}
cur_lives = {l['id']: l for l in d['lives']}
assert set(cur_lives) == (set(old_lives) - {l['id'] for l in past}) | {nl['id'] for nl in new_lives}
for lid, l in old_lives.items():
    if lid not in cur_lives:
        continue
    assert cur_lives[lid] == l, lid
for nl in new_lives:
    assert cur_lives[nl['id']] == nl
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('lives by date:', dict(sorted(collections.Counter(l['date'] for l in d['lives']).items())))
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in d['lives'][:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'removed_lives': [l['id'] for l in past],
           'added_lives': [nl['id'] for nl in new_lives], 'replaced': {k: v['id'] for k, v in REPL.items()}},
          open(W + '/apply_meta.json', 'w'), ensure_ascii=False, indent=1)
