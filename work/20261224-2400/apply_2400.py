# -*- coding: utf-8 -*-
import json, datetime, sys, collections

KST = datetime.timezone(datetime.timedelta(hours=9))
ROOT = '/workspace/subak-hotdeal'
W = ROOT + '/work/20261224-2400'

NOW = datetime.datetime.now(KST).replace(second=0, microsecond=0)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('NOW', NOW.isoformat(), 'CHECKED', CHECKED, 'STAMP', STAMP)
if NOW < datetime.datetime(2026, 12, 25, 0, 5, tzinfo=KST):
    sys.exit('too early (before 00:05)')

d = json.load(open(ROOT + '/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.2400_1224.json', encoding='utf-8'))
targets = json.load(open(W + '/targets.json'))
tset = set(targets)
oh = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))

def comma(n):
    return format(int(n), ',')

# ---------- 1) targets: checked 2026-12-24 20:11 group, 27 items (all 오늘의집) ----------
sel = [x for x in d['deals'] if x['id'] in tset]
assert len(sel) == len(targets) == 27, len(sel)
assert all(x['checked'] == '2026-12-24 20:11' for x in sel)
group = [x['id'] for x in d['deals'] if x['checked'] == '2026-12-24 20:11']
assert len(group) == 27 and set(group) == tset, group
src_cnt = collections.Counter(x['source'] for x in sel)
print('sources of targets:', dict(src_cnt))
assert dict(src_cnt) == {'오늘의집': 27}, src_cnt

# ---------- 2) 72h overdue at NOW ----------
overdue = [x['id'] for x in d['deals']
           if (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds() >= 72 * 3600]
print('overdue >=72h:', overdue)
assert overdue == [], overdue
soon = [(x['id'], x['addedAt']) for x in d['deals']
        if 0 < (72 * 3600 - (NOW - datetime.datetime.fromisoformat(x['addedAt'])).total_seconds()) <= 12 * 3600]
print('next due <=12h:', soon)

# ---------- 3) verify 27 targets: all kept ----------
kept = []
for x in sel:
    i = x['id']
    assert x['source'] == '오늘의집', i
    v = oh[i]
    assert v['status'] == 200, (i, v.get('status'))
    assert int(v['price']) == x['price'], (i, v['price'], x['price'])
    assert int(v['reg']) == x['was'], (i, v['reg'], x['was'])
    assert abs(round((1 - x['price'] / x['was']) * 100) - x['disc']) <= 1, i
    assert v['status2'] == 'ON_SALE' and v['selling'] == 'true', (i, v.get('status2'), v.get('selling'))
    assert v['sold'] == 'false' and v['buy'] == 'true' and v['soldout_text'] == 0, (i, v.get('sold'), v.get('buy'), v.get('soldout_text'))
    rev = int(v['rev'])
    txt = ('12/25 %s 재확인(오늘의집 %s원·정가 %s원(%s%%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)·판매중(goodsStatus ON_SALE·isSelling true)·리뷰 %s) → 유지' % (
        CHECKED[11:], comma(x['price']), comma(x['was']), x['disc'], format(rev, ',')))
    kept.append(i)
    x['sourceNote'] = x['sourceNote'] + ' · ' + txt
    x['checked'] = CHECKED
assert len(kept) == 27
print('kept verified:', len(kept))

# ---------- 4) lives: remove started broadcasts (<= NOW) ----------
def live_dt(l):
    return datetime.datetime.strptime(l['date'] + ' ' + l['time'], '%Y-%m-%d %H:%M').replace(tzinfo=KST)

past = [l for l in d['lives'] if live_dt(l) <= NOW]
print('past lives removed:', len(past))
for l in past:
    print('  -', l['id'], l['date'], l['time'], l['platform'], l['title'][:60])
assert len(past) == 0, [l['id'] for l in past]
d['lives'] = [l for l in d['lives'] if live_dt(l) > NOW]

# ---------- 4b) add new Kakao food broadcasts found in 12/25 calendar ----------
raw = json.load(open(W + '/live/kk_added_raw.json', encoding='utf-8'))
HM = CHECKED[11:]
def mk(cid, date, time, title, tag, note):
    c = raw[cid]
    ymd = date.replace('-', '')
    assert c['liveStartAt'][:8] == ymd and c['liveStartAt'][8:10] == time[:2] and c['liveStartAt'][10:12] == time[3:]
    assert c['liveStatus'] == 'BEFORE'
    return {
        'id': 'lv-%s-%s' % (ymd, cid),
        'date': date, 'time': time, 'platform': '카카오 쇼핑라이브',
        'title': title, 'tag': tag, 'note': note,
        'url': 'https://shoppinglive.kakao.com/live/%s' % cid,
        'image': c['imageUrl'],
    }

added = [
    mk('63273', '2027-01-01', '10:00',
       '해리포터 X 오설록 새해를 여는 1일 특가',
       '구매 전원 포춘 티백 증정',
       '오설록 · 10가지맛 베스트 TEA, 오설록 프리미엄 티 컬렉션 25,600원(정가 32,000원·20% 할인) · 무료배송 (12/25 {HM} 카카오 캘린더 1/1 식품 탭 신규 확인)'.replace('{HM}', HM)),
    mk('63120', '2027-01-01', '19:00',
       '농협안심한우 신년특가 인기구이 3종세트 600g',
       '주문인증 커피 기프티콘 증정',
       '농협안심한우 · 농협안심한우 1등급 \'구이의 정석\' 세트 600g(등심300g+갈비살150g+채끝150g) 69,800원 · 무료배송 (12/25 {HM} 카카오 캘린더 1/1 식품 탭 신규 확인)'.replace('{HM}', HM)),
    mk('63311', '2027-01-01', '19:00',
       '새해엔 역시 득근파티 닭가슴살 LIVE 파티',
       '구매왕에게 닭가슴살 50팩',
       '[득근파티] 촉촉 부드러운 통살 스팀닭가슴살 18팩 6가지맛 33,900원 · 무료배송 (12/25 {HM} 카카오 캘린더 1/1 식품 탭 신규 확인)'.replace('{HM}', HM)),
    mk('63177', '2027-01-02', '10:00',
       '창억 프리미엄 선물세트 라이브 중 최대 혜택',
       '라이브한정 쿠폰 및 이벤트',
       '창억떡 · [창억] 선물 베스트 프리미엄 선물세트 1호 34,900원 · 무료배송 (12/25 {HM} 카카오 캘린더 1/2 식품 탭 신규 확인)'.replace('{HM}', HM)),
    mk('63231', '2027-01-02', '17:00',
       '조선델리 홀리데이 케이크 조선호텔의 특별한 디저트',
       '주문인증+소통왕 이벤트',
       '조선호텔델리 · [조선델리] "크리스마스의 설렘" 조선호텔 홀리데이 가든 케이크 43,000원 · 무료배송(캘린더 대표 상품은 품절 표시) (12/25 {HM} 카카오 캘린더 1/2 식품 탭 신규 확인)'.replace('{HM}', HM)),
    mk('63161', '2027-01-02', '20:30',
       '[단짠 간장닭갈비] 우리 가족 최애 밥반찬',
       '최대 할인율 33%',
       '마들푸드 춘천닭갈비 · 국내산 닭다리살로 만든 단짠 간장닭갈비 500g 1+1 24,900원(정가 27,000원·7% 할인) · 무료배송 (12/25 {HM} 카카오 캘린더 1/2 식품 탭 신규 확인)'.replace('{HM}', HM)),
]
byid = {l['id']: l for l in d['lives']}
for a in added:
    assert a['id'] not in byid, a['id']
    d['lives'].append(a)
d['lives'].sort(key=lambda l: (l['date'], l['time']))

keys = [(l['date'], l['time']) for l in d['lives']]
assert keys == sorted(keys), 'lives order broken'

d['updatedAt'] = STAMP

# ---------- 5) validations ----------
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
    cur = next(x for x in deals if x['id'] == oid)
    if oid in tset:
        a = dict(oldx); b = dict(cur)
        a.pop('checked'); a.pop('sourceNote'); b.pop('checked'); b.pop('sourceNote')
        assert a == b, oid
        assert cur['checked'] == CHECKED, oid
        assert cur['sourceNote'].startswith(oldx['sourceNote'] + ' · ') and cur['sourceNote'].endswith('→ 유지'), oid
        assert cur['sourceNote'].count(' · ') == oldx['sourceNote'].count(' · ') + 1, oid
    else:
        assert cur == oldx, oid

new_ids = {a['id'] for a in added}
assert [l['id'] for l in d['lives'] if l['id'] not in new_ids] == [l['id'] for l in backup['lives']]
assert len(d['lives']) == 57 + len(added), len(d['lives'])
assert len({l['id'] for l in d['lives']}) == len(d['lives'])
assert len({l['url'] for l in d['lives']}) == len(d['lives'])
assert all(l.get('image') for l in d['lives'])
assert all(live_dt(l) > NOW for l in d['lives'])
assert [l for l in d['lives'] if l['id'] not in new_ids] == backup['lives']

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
    'replaced': {},
    'removed_lives': [], 'added_lives': [a['id'] for a in added],
}, open(W + '/apply_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deal count:', len(d['deals']), 'live count:', len(d['lives']), 'updatedAt:', d['updatedAt'])
print('APPLIED OK')
