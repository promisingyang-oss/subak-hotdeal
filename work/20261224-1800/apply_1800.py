# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-1800'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 24, 18, 10, tzinfo=KST):
    sys.exit('too early (before 18:10)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.1800_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
v29 = json.load(open(W + '/verify_29.json', encoding='utf-8'))


def comma(n):
    return format(int(n), ',')


# ---------- 1) targets: checked 2026-12-24 14:12 group, 22 items (17 오늘의집 + 5 29CM) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 22, len(sel)
assert all(x['checked'] == '2026-12-24 14:12' for x in sel)
assert all(x['source'] in ('오늘의집', '29CM') for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 14:12']
assert len(group) == 22 and set(group) == tset, group
assert sum(1 for x in sel if x['source'] == '29CM') == 5
assert sum(1 for x in sel if x['source'] == '오늘의집') == 17

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == ['new-20261221-11'], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 3 * 3600]
print('next due <=3h:', soon)

# ---------- 3) verify 22 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    if x['source'] == '오늘의집':
        v = oh[i]
        assert v['status'] == 200, (i, v.get('status'))
        assert int(v['price']) == x['price'], (i, v['price'], x['price'])
        assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
        assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
        assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
        assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
        kept.append(i)
    elif x['source'] == '29CM':
        pid = x['url'].split('/products/')[1]
        v = v29[pid]
        assert v['status'] == 200, (i, v.get('status'))
        assert v['avail'] == 'InStock' and v['soldOutOpt'] == 0 and not v['soldword'], (i, v.get('avail'), v.get('soldOutOpt'), v.get('soldword'))
        assert v['totalDiscountedItemPrice'] == x['price'] and v['consumerPrice'] == x['was'] and v['totalDiscountedRate'] == x['disc'], \
            (i, v['totalDiscountedItemPrice'], x['price'], v['consumerPrice'], x['was'], v['totalDiscountedRate'], x['disc'])
        kept.append(i)
    else:
        raise AssertionError((i, x['source']))

assert len(kept) == 22
print('kept verified:', len(kept))

# update sourceNote + checked for all 22 kept targets
for x in d['deals']:
    i = x['id']
    if i not in set(kept):
        continue
    if x['source'] == '오늘의집':
        v = oh[i]
        txt = ('12/24 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(int(v['rev']), ',')))
    else:
        pid = x['url'].split('/products/')[1]
        v = v29[pid]
        if v.get('reviews') is not None:
            rev = '리뷰 %s(%s)' % (v['reviews'], v.get('rating'))
        else:
            rev = '리뷰 없음'
        txt = '12/24 %s 재확인(29CM %s원·정가 %s원(%s%%) 유지·재고 있음(InStock·판매중)·품절 옵션 0·%s) → 유지' % (
            CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], rev)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED

# ---------- 4) replace 1 72h-overdue item (키즈, same category, no duplicates) ----------
new12 = {
    "id": "new-20261224-12",
    "name": "아기공룡 아동 슬리퍼 2size",
    "brand": "벨라이프",
    "price": 10300, "was": 22000, "disc": 53,
    "unitLabel": "", "unitValue": None, "unitBase": None, "unitWord": "",
    "badges": ["조건부 무료배송"],
    "condition": "22,000 → 10,300원(53%) · 배송비 3,000원(50,000원 이상 무료배송)·제주/도서산간 5,000원 · 150/190mm 2사이즈 · 국내생산 · 12/29(화) 이내 도착 예정 · 리뷰 33",
    "source": "오늘의집",
    "sourceNote": "2026-12-24 %s 오늘의집 상품 페이지 확인 · 정가 22,000원 → 10,300원(53%%) · 벨라이프 아기공룡 아동 슬리퍼 2size(옵션 150mm/190mm 2사이즈·제조 주식회사 휴디자인·국내생산) · 배송비 3,000원(50,000원 이상 무료배송·제주/도서산간 5,000원) · 12/29(화) 이내 도착 예정 · 재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true) · 리뷰 33·스크랩 85 · 이미지 og:image HTTP 200·1200×1200(640px 이상) · 교체 사유: addedAt 72시간 경과(2026-12-21 18:04)한 코코베어 뽀글이 유아 귀달이 캡모자 205046(new-20261221-11)을 내려 같은 키즈 카테고리 새 특가로 대체 등록" % CHECKED[11:],
    "checked": CHECKED,
    "url": "https://store.ohou.se/goods/1924777",
    "refUrl": "",
    "note": "벨라이프 아기공룡 아동 슬리퍼(150/190mm 2사이즈, 국내생산). 53% 할인 10,300원, 리뷰 33.",
    "ages": ["toddler", "kids"],
    "cat": "키즈",
    "emoji": "🩴",
    "image": "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/168057535970560826.jpg?w=1200",
    "addedAt": STAMP,
}
oldid = 'new-20261221-11'
old = next(x for x in d['deals'] if x['id'] == oldid)
assert old['cat'] == new12['cat'] == '키즈' and old['source'] == new12['source'] == '오늘의집', oldid
assert abs(round((1 - new12['price'] / new12['was']) * 100) - new12['disc']) <= 1, new12['id']
assert new12['id'] not in {x['id'] for x in d['deals']}
assert new12['url'] not in {x['url'] for x in d['deals']}
assert new12['name'] not in {x['name'] for x in d['deals']}
idx = next(i for i, x in enumerate(d['deals']) if x['id'] == oldid)
d['deals'][idx] = new12
print('replaced', oldid, '->', new12['id'])

# ---------- 5) lives: remove started broadcasts (<= NOW), add 1 new Kakao food live ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert [l['id'] for l in past] == ['lv-20261224-2128758'], [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

new_lv = {
    "id": "lv-20261230-63388",
    "date": "2026-12-30",
    "time": "17:00",
    "platform": "카카오 쇼핑라이브",
    "title": "입술 이자카야 명란구이 3분완성!간편하게 데워드세요",
    "tag": "주문인증 라이브 단독 이벤트",
    "note": "입술 LIPSUL · 입술 이자카야 명란구이 140g + 청양마요소스 30g(버터구이 명란젓 선동) 11,900원 · 배송비 3,000원 (12/24 %s 카카오 캘린더 12/30 식품 탭 신규 확인)" % CHECKED[11:],
    "url": "https://shoppinglive.kakao.com/live/63388",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261224172803_44980c18325a4182aeaf7db763b20f95.png?type=thumb&opt=R1080x1080",
}
assert new_lv['id'] not in {l['id'] for l in d['lives']}
assert new_lv['url'] not in {l['url'] for l in d['lives']}
assert new_lv['image']
ins = 0
for i, l in enumerate(d['lives']):
    if (l['date'], l['time']) <= (new_lv['date'], new_lv['time']):
        ins = i + 1
d['lives'].insert(ins, new_lv)
print('inserted', new_lv['id'], 'at', ins)

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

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

for oldx in backup['deals']:
    oid = oldx['id']
    if oid == oldid:
        cur = next(x for x in deals if x['id'] == new12['id'])
        assert cur == new12
    elif oid in tset:
        cur = next(x for x in deals if x['id'] == oid)
        a = dict(oldx); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, oid
        assert cur['checked'] == CHECKED, oid
        assert cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), oid
        assert cur['sourceNote'].count(' · ') == oldx['sourceNote'].count(' · ') + 1, oid
    else:
        cur = next(x for x in deals if x['id'] == oid)
        assert cur == oldx, oid

old_lives = [l for l in backup['lives'] if l['id'] != 'lv-20261224-2128758']
assert [l['id'] for l in d['lives'] if l['id'] != new_lv['id']] == [l['id'] for l in old_lives]
assert len(d['lives']) == 60, len(d['lives'])
assert len({l['id'] for l in d['lives']}) == 60
assert len({l['url'] for l in d['lives']}) == 60
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])

c = collections.Counter(x['checked'] for x in deals)
print('checked dist:', dict(sorted(c.items())))
print('sources:', dict(collections.Counter(x['source'] for x in deals)))
print('cats:', dict(collections.Counter(x['cat'] for x in deals)))
ld = collections.Counter(l['date'] for l in d['lives'])
print('live dates:', dict(sorted(ld.items())))
print('live platforms:', dict(collections.Counter(l['platform'] for l in d['lives'])))

json.dump(d, open(ROOT + '/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({
    'checked': CHECKED, 'stamp': STAMP, 'kept': kept,
    'replaced': {oldid: new12['id']},
    'removed_lives': [l['id'] for l in past], 'added_lives': [new_lv['id']],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
