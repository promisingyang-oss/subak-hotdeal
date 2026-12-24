# -*- coding: utf-8 -*-
import json, datetime, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1300'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 13, 12, tzinfo=KST):
    sys.exit('too early (before 13:12)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1300_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 09:15 group (19) + 6 from 10:13 group (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 25, len(sel)
assert all(x['source'] == '오늘의집' for x in sel)
group0915 = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 09:15']
assert len(group0915) == 19 and set(group0915) <= tset, group0915
extra = [i for i in targets if i not in set(group0915)]
assert len(extra) == 6, extra
for i in extra:
    x = next(x for x in d['deals'] if x['id'] == i)
    assert x['checked'] == '2026-12-24 10:13', (i, x['checked'])

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert set(overdue) == {'new-20261221-7', 'new-20261221-8', 'new-20261221-9', 'new-20261221-10'}, overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 6 * 3600]
print('next due <=6h:', soon)

# ---------- 3) verify 25 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    kept.append(i)
assert len(kept) == 25
print('kept verified:', len(kept))

# update sourceNote + checked for kept targets
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = ('12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ',')))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace 4 72h-overdue items (키즈, same category, no duplicates) ----------
new8 = {
    "id": "new-20261224-8",
    "name": "클래식 스트라이프 키즈 극세사 파자마 수면 어린이 세트 잠옷 아동 홈웨어 3Color",
    "brand": "오셀픽",
    "price": 25900, "was": 48900, "disc": 47,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "48,900 → 25,900원(47%) · 배송비 3,000원(50,000원 이상 무료배송)·제주/도서 3,000원 · 110~140(4~9세 권장)·번 레드/옥스포드 그린/찰스 브라운 3컬러 · 폴리에스터 100% · 12/28(월) 이내 도착 예정 · 리뷰 없음",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 48,900원 → 25,900원(47%%) · 오셀픽 클래식 스트라이프 키즈 극세사 파자마 수면 어린이 세트 잠옷 아동 홈웨어 3Color(사이즈 110~140·사용연령 4세 이상~9세 이하 권장·번 레드/옥스포드 그린/찰스 브라운 3컬러·폴리에스터 100%%·KC 인증 CB017R1351-6001·2026.09 출시) · 배송비 3,000원(50,000원 이상 구매 시 무료배송·제주도/도서산간 3,000원) · 12/28(월) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 0 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 13:12)한 엘라운지 주니어 체크 극세사 파자마 수면 잠옷 세트(new-20261221-7)를 내려 같은 키즈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/4358390",
    "refUrl": "",
    "note": "오셀픽 클래식 스트라이프 키즈 극세사 파자마(110~140, 4~9세 권장, 3컬러). 47% 할인 25,900원, 배송비 3,000원(5만원 이상 무료배송).",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🌙",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571437293039744.jpg?w=1200",
    "addedAt": STAMP,
}
new9 = {
    "id": "new-20261224-9",
    "name": "키즈 유아 방수 패딩 방한부츠 겨울신발 눈썰매 부츠",
    "brand": "루나스토리",
    "price": 39900, "was": 60000, "disc": 33,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["무료배송"],
    "condition": "60,000 → 39,900원(33%) · 무료배송(제주/도서 3,500원 추가) · 145/155/165 사이즈 · 2025.10 출시 · 평일 14:00까지 결제 시 오늘 출발 · 12/28(월) 이내 도착 예정 · 리뷰 없음",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 60,000원 → 39,900원(33%%) · 루나스토리 키즈 유아 방수 패딩 방한부츠 겨울신발 눈썰매 부츠(사이즈 145/155/165·2025.10 출시·KC 공급자적합성확인·제조 에이치엔씨엔) · 무료배송(제주/도서지역 추가 3,500원) · 평일 14:00까지 결제 시 오늘 출발·12/28(월) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 0 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 13:12)한 베베누보 방수 패딩부츠 유아 방한 아기신발(new-20261221-8)을 내려 같은 키즈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3801541",
    "refUrl": "",
    "note": "루나스토리 키즈 유아 방수 패딩 방한부츠(145/155/165). 33% 할인 39,900원, 무료배송.",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🥾",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/11017181/1761800174801.jpg?w=1200",
    "addedAt": STAMP,
}
new10 = {
    "id": "new-20261224-10",
    "name": "유아 겨울 풋워머 아기 양말 극세사 방한 4color",
    "brand": "올포홈",
    "price": 14900, "was": 19900, "disc": 25,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "19,900 → 14,900원(25%) · 배송비 3,000원(140,000원 이상 무료배송)·제주/도서 2,500원 · ~7세 · 화이트/베이지/브라운/블랙 4컬러 · 지금 주문 시 12/28(월) 출발(오늘출발) · 12/29(화) 이내 도착 예정 · 평점 5.0 · 리뷰 12",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 19,900원 → 14,900원(25%%) · 올포홈 유아 겨울 풋워머 아기 양말 극세사 방한 4color(사용연령 ~7세·화이트/베이지/브라운/블랙 4컬러·KC 인증 CB015C0065-3001·제조 (주)올포홈리빙) · 배송비 3,000원(140,000원 이상 구매 시 무료배송·제주/도서지역 2,500원 추가) · 지금 주문 시 12/28(월) 출발(오늘출발)·12/29(화) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 5.0·리뷰 12·스크랩 177 · 이미지 og:image HTTP 200·1200×1200(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 13:12)한 헬로미니미 패딩 아기 풋워머 겨울 방한양말 실내발토시(new-20261221-9)를 내려 같은 키즈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/3111384",
    "refUrl": "",
    "note": "올포홈 유아 겨울 풋워머 아기 양말(극세사 방한, ~7세, 4컬러). 25% 할인 14,900원, 평점 5.0·리뷰 12.",
    "ages": ["infant", "toddler", "kids"],
    "cat": "키즈",
    "emoji": "🧦",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-571424574169152.jpg?w=1200",
    "addedAt": STAMP,
}
new11 = {
    "id": "new-20261224-11",
    "name": "뽀글베어 아동 벙어리 털 장갑 205053",
    "brand": "엠케이베이비",
    "price": 9800, "was": 19600, "disc": 50,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "19,600 → 9,800원(50%) · 배송비 3,000원(50,000원 이상 무료배송)·제주 3,000원/도서 5,000원 · 3세 이상 · 아이보리/베이지/브라운 3컬러 · 6×15cm·60g 이내 · 12/29(화) 이내 도착 예정 · 평점 5.0 · 리뷰 1",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 19,600원 → 9,800원(50%%) · 엠케이베이비 뽀글베어 아동 벙어리 털 장갑 205053(사용연령 3세 이상·면/폴리에스터·6×15cm/60g 이내·아이보리/베이지/브라운 3컬러·KC 인증 Y SAOB22-00002883K·2022년 12월 출시) · 배송비 3,000원(50,000원 이상 구매 시 무료배송·제주지역 3,000원/도서지역 5,000원 추가) · 12/29(화) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 5.0·리뷰 1 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 13:12)한 아가드 아기 방한 장갑 유아 겨울 스키 장갑(new-20261221-10)을 내려 같은 키즈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/2434251",
    "refUrl": "",
    "note": "엠케이베이비 뽀글베어 아동 벙어리 털 장갑(3세 이상, 3컬러). 50% 할인 9,800원, 평점 5.0·리뷰 1.",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🧤",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/169959110910289951.jpg?w=1200",
    "addedAt": STAMP,
}
pairs = [('new-20261221-7', new8), ('new-20261221-8', new9), ('new-20261221-9', new10), ('new-20261221-10', new11)]
for oldid, new in pairs:
    old = next(x for x in d['deals'] if x['id'] == oldid)
    assert old['cat'] == new['cat'] == '키즈' and old['source'] == '오늘의집', oldid
    assert abs(round((1 - new['price'] / new['was']) * 100) - new['disc']) <= 1, new['id']
    assert new['id'] not in {x['id'] for x in d['deals']}
    assert new['url'] not in {x['url'] for x in d['deals']}
    assert new['name'] not in {x['name'] for x in d['deals']}
    idx = next(i for i, x in enumerate(d['deals']) if x['id'] == oldid)
    d['deals'][idx] = new
    print('replaced', oldid, '->', new['id'])

# ---------- 5) lives ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
print('earliest live:', min(d['lives'], key=live_dt)['id'], min(live_dt(l) for l in d['lives']))
new_lives = []  # 13시 회차: 신규 육아·키즈·식료품 방송 없음 (12시 회차와 같은 기준)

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
old_ids = {'new-20261221-7', 'new-20261221-8', 'new-20261221-9', 'new-20261221-10'}
new_ids = {'new-20261224-8', 'new-20261224-9', 'new-20261224-10', 'new-20261224-11'}
kept_final = [i for i in kept if i not in old_ids]
assert len(kept_final) == 21, len(kept_final)
assert old_ids <= set(kept)
changed_ids = set(kept) | old_ids
for oldx in backup['deals']:
    if oldx['id'] in changed_ids:
        continue
    cur = next(x for x in deals if x['id'] == oldx['id'])
    assert cur == oldx, oldx['id']
assert {x['id'] for x in deals} == ({x['id'] for x in backup['deals']} - old_ids) | new_ids
for oldx in backup['deals']:
    if oldx['id'] in set(kept_final):
        cur = next(x for x in deals if x['id'] == oldx['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), oldx['id']
        for k in oldx:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == oldx[k], (oldx['id'], k)

old_lives = {l['id']: l for l in backup['lives']}
cur_lives = {l['id']: l for l in d['lives']}
assert cur_lives == old_lives
assert len({x['id'] for x in d['lives']}) == len(d['lives'])
assert len({x['url'] for x in d['lives']}) == len(d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys)
assert all(l.get('image') for l in d['lives'])

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied deals', len(deals), 'lives', len(d['lives']), 'updatedAt', d['updatedAt'], 'checked', CHECKED)
print('checked dist:', collections.Counter(x['checked'] for x in deals))
print('cats:', collections.Counter(x['cat'] for x in deals))
print('sources:', collections.Counter(x['source'] for x in deals))
print('lives by date:', dict(sorted(collections.Counter(l['date'] for l in d['lives']).items())))
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept_final, 'verified_total': len(kept),
           'replaced': {'new-20261221-7': 'new-20261224-8', 'new-20261221-8': 'new-20261224-9', 'new-20261221-9': 'new-20261224-10', 'new-20261221-10': 'new-20261224-11'},
           'removed_lives': [], 'added_lives': []},
          open(W + '/apply_meta.json', 'w'), ensure_ascii=False, indent=1)
