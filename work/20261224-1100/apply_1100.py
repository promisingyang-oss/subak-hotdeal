# -*- coding: utf-8 -*-
import json, datetime, collections, sys

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1100'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 11, 0, tzinfo=KST):
    sys.exit('too early')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1100_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 07:17 group, remaining 26 (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 26, len(sel)
assert all(x['checked'] == '2026-12-24 07:17' for x in sel)
assert all(x['source'] == '오늘의집' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 07:17']
assert len(group) == 26 and group == targets, group

overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue

# ---------- 2) verify the 26 targets: 25 kept, new-20261223-b6 STOPPED -> replace ----------
STOPPED_ID = 'new-20261223-b6'
kept = []
for x in sel:
    i = x['id']
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    if i == STOPPED_ID:
        assert v['status2'] == 'STOPPED' and v['selling'] == 'false', (v.get('status2'), v.get('selling'))
        continue
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    kept.append(i)

assert len(kept) == 25
print('kept verified:', len(kept), 'stopped:', STOPPED_ID)

# ---------- 3) update sourceNote + checked for kept targets ----------
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    v = oh[i]
    txt = '12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ','))
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace stopped item (new-20261223-b6 · 간식) -> new-20261224-5 ----------
old = next(x for x in d['deals'] if x['id'] == STOPPED_ID)
assert old['cat'] == '간식' and old['source'] == '오늘의집'
new5 = {
    "id": "new-20261224-5",
    "name": "상하치즈 유기농 어린이고칼슘치즈(37개월 이후) 60매",
    "brand": "매일유업",
    "price": 25900, "was": 41160, "disc": 37,
    "unitLabel": "1매당", "unitValue": 432, "unitBase": 60, "unitWord": "매",
    "badges": ["무료배송"],
    "condition": "41,160 → 25,900원(37%) · 무료배송(제주/도서산간 5,000원) · 60매(37개월 이후) · 1매당 432원 · 12:00까지 결제 시 오늘 출발 · 12/29(화) 이내 도착 96% · 평점 5.0 · 리뷰 480",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 41,160원 → 25,900원(37%%) · 상하치즈 유기농 어린이고칼슘치즈(37개월 이후) 60매(옵션: 어린이고칼슘치즈60매) · 무료배송(제주도/도서산간 5,000원) · 12:00까지 결제 시 오늘 출발·12/29(화) 이내 도착 예정 96%% · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 평점 5.0·리뷰 480·스타일링샷 197 · 이미지 og:image HTTP 200·1000×1000(640px 이상) · 교체 사유: 매일유업 상하치즈 유기농 어린이치즈(25개월~36개월) 60매(new-20261223-b6)가 12/24 11시 점검에서 판매중지(goodsStatus STOPPED·isSelling false)로 확인되어 같은 간식 카테고리의 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/2476684",
    "refUrl": "",
    "note": "매일유업 상하치즈 유기농 어린이고칼슘치즈(37개월 이후) 60매. 37% 할인 25,900원, 1매당 432원, 무료배송, 평점 5.0·리뷰 480.",
    "ages": ["toddler", "kids"],
    "cat": "간식",
    "emoji": "🧀",
    "image": "https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-491710046027840.jpg?w=1200",
    "addedAt": STAMP,
}
assert abs(round((1 - new5['price'] / new5['was']) * 100) - new5['disc']) <= 1
assert round(new5['price'] / new5['unitBase']) == new5['unitValue']
assert new5['id'] not in {x['id'] for x in d['deals']}
assert new5['url'] not in {x['url'] for x in d['deals']}
assert new5['name'] not in {x['name'] for x in d['deals']}
idx = next(i for i, x in enumerate(d['deals']) if x['id'] == STOPPED_ID)
d['deals'][idx] = new5
print('replaced', STOPPED_ID, '->', new5['id'])

# ---------- 5) lives ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 9 and {l['id'] for l in past} == {
    'lv-20261224-1100-1', 'lv-20261224-2089409', 'lv-20261224-2090571', 'lv-20261224-2095884',
    'lv-20261224-2127378', 'lv-20261224-63026', 'lv-20261224-2116843', 'lv-20261224-2121699',
    'lv-20261224-2094047'}, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

# 5-1) Kakao 63215 rescheduled 12/28 17:15 -> 12/29 17:15 (calendar recheck)
old63215 = next(l for l in d['lives'] if l['id'] == 'lv-20261228-63215')
assert old63215['url'] == 'https://shoppinglive.kakao.com/live/63215' and old63215['date'] == '2026-12-28' and old63215['time'] == '17:15'
updated63215 = dict(old63215)
updated63215['id'] = 'lv-20261229-63215'
updated63215['date'] = '2026-12-29'
updated63215['time'] = '17:15'
updated63215['note'] = '신선하랑 · 자연방사 난각번호 1번 무항생제 유정란 20구 에어캡 안전포장 20,000원 → 10,400원(48%%) · 무료배송 · 식품 (12/21 15:03 카카오 캘린더 12/28 식품 탭 신규 확인 · 12/24 %s 카카오 캘린더 재확인: 12/29 17:15로 일정 변경·할인가 10,400원(48%%) 확인)' % CHECKED[11:]
d['lives'] = [updated63215 if l['id'] == 'lv-20261228-63215' else l for l in d['lives']]
print('updated live lv-20261228-63215 -> lv-20261229-63215 (12/29 17:15)')

# 5-2) new Naver lives (dc:6 키즈)
new_lives = [
    {
        "id": "lv-20261229-2140306",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "[블루밍] 모모래빗 26년 마지막 LIVE🐰12/29 11시",
        "tag": "위클스토어 쿠폰 1,000~5,000원 · 구매인증 메가커피 3,000원 추첨",
        "note": "모모래빗 · 낮밤 NO셈 컴포트4팩+드라이4팩 118,000원 → 라이브 실결제가 67,900원(최대 체감가 64,005원) · 올데이 씬 밴드/팬티 기저귀 8팩 136,000원 → 라이브 실결제가 83,900원(최대 체감가 79,205원) · 기저귀 5종 특가 · 위클스토어 알림받기 쿠폰(3만/5만/10만원 이상 1,000/2,000/5,000원, 12/29 사용) · 방송 중 낮밤 NO셈(4+4)·올데이 씬 8팩 구매 시 N포인트 2,000P (12/24 %s 네이버 캘린더 12/29 키즈 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2140306",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfOTgg/MDAxNzk4MDc2Mjc2MTM2.1JTJ36Qtg1h6jbITmfxsTq3akoT8cpfdHGMO3EMrzmAg.hiV596ri417DEdabdmvFOnDlRhxYa2eSraSCXORRsn4g.JPEG/image.jpg?type=w600_q90",
    },
    {
        "id": "lv-20261229-2142061",
        "date": "2026-12-29",
        "time": "11:00",
        "platform": "네이버 쇼핑라이브",
        "title": "마이쿠커 두유·이유식제조기 🔥12월 마지막 특가🔥",
        "tag": "정상가 199,000 → 할인가 149,000원 · 네이버페이 5,000P · 선착순 신세계상품권",
        "note": "MYA 마이아 · 마이쿠커 크림/딥그린/핑크/딥그레이(분리형·건강두유·이유식·건강죽·티메이커) 199,000원 → 149,000원(네이버페이 5,000P 포함 최대혜택가 144,000원) · 선착순 20명 신세계상품권 1만원권 · 구매인증 시 이유식 레시피북+전용 세척솔 · 기대평 5명 룬드런던 후르츠팟 (12/24 %s 네이버 캘린더 12/29 키즈 신규 확인)" % CHECKED[11:],
        "url": "https://shoppinglive.naver.com/livebridge/2142061",
        "image": "https://g-selected.pstatic.net/MjAyNjEyMjRfMjE3/MDAxNzk4MDcxMzM2Njgy.ZzBMJND6j6ULZNiFtHQf3n_xJMT_fnRB-13DVySTGJYg.1Qp3iwRyAop6vk9i6LHTOXh1FbPeD0L4T-qn-6J8IgQg.JPEG/image.jpg?type=w600_q90",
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
changed_ids = set(kept) | {STOPPED_ID}
for oldx in backup['deals']:
    if oldx['id'] in changed_ids:
        continue
    cur = next(x for x in deals if x['id'] == oldx['id'])
    assert cur == oldx, oldx['id']
assert {x['id'] for x in deals} == ({x['id'] for x in backup['deals']} - {STOPPED_ID}) | {'new-20261224-5'}
for oldx in backup['deals']:
    if oldx['id'] in set(kept):
        cur = next(x for x in deals if x['id'] == oldx['id'])
        assert cur['checked'] == CHECKED and cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('유지'), oldx['id']
        for k in oldx:
            if k not in ('sourceNote', 'checked'):
                assert cur[k] == oldx[k], (oldx['id'], k)
assert old['cat'] == new5['cat']

# lives
old_lives = {l['id']: l for l in backup['lives']}
cur_lives = {l['id']: l for l in d['lives']}
removed_live_ids = {l['id'] for l in past} | {'lv-20261228-63215'}
added_live_ids = {nl['id'] for nl in new_lives} | {'lv-20261229-63215'}
assert set(cur_lives) == (set(old_lives) - removed_live_ids) | added_live_ids, (set(old_lives) - set(cur_lives), set(cur_lives) - set(old_lives))
for lid, l in old_lives.items():
    if lid not in cur_lives or lid == 'lv-20261228-63215':
        continue
    assert cur_lives[lid] == l, lid
for nl in new_lives:
    assert cur_lives[nl['id']] == nl
assert cur_lives['lv-20261229-63215'] == updated63215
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
print('live platforms:', collections.Counter(x['platform'] for x in d['lives']))
print('lives by date:', dict(sorted(collections.Counter(l['date'] for l in d['lives']).items())))
print('next live:', [(l['date'], l['time'], l['platform'], l['title'][:30]) for l in d['lives'][:3]])
json.dump({'checked': CHECKED, 'stamp': STAMP, 'kept': kept, 'stopped': STOPPED_ID, 'replaced': {STOPPED_ID: 'new-20261224-5'},
           'removed_lives': [l['id'] for l in past], 'updated_lives': {'lv-20261228-63215': 'lv-20261229-63215'},
           'added_lives': [nl['id'] for nl in new_lives]},
          open(W + '/apply_meta.json', 'w'), ensure_ascii=False, indent=1)
