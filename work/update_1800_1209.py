import json, shutil

P = 'deals.json'
shutil.copy(P, 'work/deals.backup.1800_1209.json')
d = json.load(open(P, encoding='utf-8'))

NOW = '2026-12-09'

# id: (hh:mm, short note, condition override or None, field patch, text replacements)
updates = {
 # 15:10 구간 (가장 오래된 비쿠팡)
 'new-20261129-25': ('18:04', '무신사: 239,000원·49% → 121,470원·최저가 도전 → 유지', None, {}, []),
 'new-20261204-01': ('18:04', '오늘의집: 89,700원·24% → 67,500원·무료배송·12/11(금) 90% → 유지', None, {}, []),
 'new-20261208-1': ('18:04', '오늘의집: 82,000원·27% → 59,800원·리뷰 440·무료배송·12/11(금) 93% → 유지', None, {}, []),
 'new-20261209-2': ('18:05', '오늘의집: 25,000원·19% → 20,160원·무료배송·12/11(금) 이내 → 유지', None, {}, []),
 'ohou-new-09': ('18:05', '오늘의집: 28,000원·39% → 17,000원·배송 3,000원(7만↑ 무료)·12/11(금) 88% → 유지', None, {}, []),
 'ohou-new-10': ('18:05', '오늘의집: 23,900원·44% → 13,230원·리뷰 587·무료배송·12/11(금) 93% → 유지', None, {}, []),
 'ohou-new-12': ('18:05', '오늘의집: 16,500원·27% → 11,900원·배송 3,500원 선결제·12/11(금) 99% → 유지', None, {}, []),
 'ohou-new-13': ('18:05', '오늘의집: 16,200원·19% → 13,000원·무료배송·리뷰 16·12/15(화) 92% → 유지', None, {}, []),
 # 16:04~16:06 구간
 'new-20261203-05': ('18:06', '무신사: 79,000원·55% → 35,700원·후기 4(5.0) → 유지', None, {}, []),
 'new-20261208-4': ('18:06', '무신사: 40,000원·47% → 21,330원·후기 67(4.9)·오늘 22시까지 결제 시 내일(목) 도착보장 → 유지', None, {}, []),
 'ohou-new-04': ('18:06', '오늘의집: 77,960원·52% → 36,700원·리뷰 20,189(20,184→+5)·무료배송·12/11(금) 92% → 가격 유지', None, {}, []),
 'ohou-new-05': ('18:07', '오늘의집: 98,000원·35% → 63,000원·리뷰 1,694·무료배송·12/11(금) 94% → 유지', None, {}, []),
 'meokkaebi-06': ('18:07', '오늘의집: 22,200원·19% → 17,900원·무료배송·12/11(금) 이내 → 유지', None, {}, []),
 'meokkaebi-03': ('18:07', '오늘의집: 25,700원·30% → 17,900원·무료배송·12/11(금) 이내 → 유지', None, {}, []),
 'meokkaebi-05': ('18:07', '오늘의집: 43,800원·54% → 19,900원·무료배송·12/14(월) 99% → 유지', None, {}, []),
 'cm29-02': ('18:08', '29CM: 32,900원·18% → 26,900원·리뷰 13·배송 3,000원(7만↑ 무료) → 유지', None, {}, []),
 'cm29-06': ('18:08', '29CM: 23,900원·17% → 19,800원·리뷰 210(209→+1)·배송 3,000원(7만↑ 무료) → 가격 유지', None, {}, []),
 'cm29-07': ('18:08', '29CM: 50,900원·16% → 42,900원·신상품·배송 3,000원(7만↑ 무료) → 유지', None, {}, []),
 # 16:07~16:09 구간
 'ohou-new-01': ('18:08', '오늘의집: 174,000원·29% → 123,440원·무료배송·12/11(금) 87% → 유지', None, {}, []),
 'meokkaebi-01': ('18:09', '오늘의집: 41,160원·37% → 25,900원·리뷰 153·무료배송·12/11(금) 94% → 유지', None, {}, []),
 'new-20261205-01': ('18:09', '오늘의집: 28,800원·69% → 8,900원·리뷰 11,964·무료배송·12/11(금) 90% → 유지', None, {}, []),
 'new-20261205-03': ('18:09', '오늘의집: 29,900원·62% → 11,200원·리뷰 5,514·무료배송·12/11(금) 96% → 유지', None, {}, []),
 'new-20261208-6': ('18:09', '오늘의집: 25,900원·42% → 14,900원·무료배송·12/11(금) 90% → 유지', None, {}, []),
 'gmarket-new-01': ('18:10', 'G마켓: 28,180원·40% → 16,630원·배송 3,000원(10만↑ 무료)·CJ택배·12/11(금) 80%·12/12(토) 90%(직전 12/11 74%·12/12 85%) → 가격 유지, 도착 확률만 상승',
                    '16,630원 · 배송비 3,000원(100,000원 이상 무료) · 12/11(금) 80% · 12/12(토) 90%', {}, []),
 'cm29-10': ('18:10', '29CM: 23,800원(할인 표기 없음)·리뷰 109·배송 2,500원(3만↑ 무료) → 유지', None, {}, []),
 # 보충 확인 3건
 'ohou-new-02': ('18:10', '오늘의집: 34,000원·42% → 19,500원·리뷰 56·배송 2,500원(2만↑ 무료)·12/14(월) 99% → 유지', None, {}, []),
 'ohou-new-03': ('18:11', '오늘의집: 37,800원·34% → 24,900원·무료배송·12/11(금) 80% → 유지', None, {}, []),
 'meokkaebi-02': ('18:11', '오늘의집: 27,900원·30% → 19,390원·리뷰 321·무료배송·12/14(월) 92% → 유지', None, {}, []),
}

n = 0
seen = set()
for x in d['deals']:
    if x['id'] in updates:
        t, note, cond, patch, reps = updates[x['id']]
        x['checked'] = '%s %s' % (NOW, t)
        x['sourceNote'] = x.get('sourceNote', '').rstrip() + ' · %s %s 재확인(%s)' % (NOW, t, note)
        if cond:
            x['condition'] = cond
        x.update(patch)
        for a, b in reps:
            x['condition'] = x['condition'].replace(a, b)
        n += 1
        seen.add(x['id'])
print('deals updated:', n, 'missing:', set(updates) - seen)

# ---- lives: 이미 시작한 방송 제거 (18:11 기준) ----
before = len(d['lives'])
removed = []
keep = []
for l in d['lives']:
    started = (l['date'] < '2026-12-09') or (l['date'] == '2026-12-09' and l['time'] < '18:11')
    if started:
        removed.append((l['date'], l['time'], l['platform'], l['title']))
    else:
        keep.append(l)
d['lives'] = keep
print('lives before', before, 'removed', removed, 'after', len(d['lives']))

new_lives = [
 {
  'id': 'lv-20261215-117',
  'date': '2026-12-15',
  'time': '20:30',
  'platform': '네이버 쇼핑라이브',
  'title': '비비고 문질러도 안심되는 유아 아기 매트 리포소',
  'tag': '라이브 전용 추가할인 쿠폰 · 무료배송',
  'note': '리포소홈 층간소음 안심 폴더매트 빅매트 200x240 387,000→209,000원(45%)·무료배송 · 범퍼침대 253,000→198,000원(21%) · 12월 15일 오후 8시 30분 라이브 시작(방송 페이지)',
  'url': 'https://shoppinglive.naver.com/livebridge/2103299',
  'image': 'https://g-selected.pstatic.net/MjAyNjExMTdfMjEg/MDAxNzk0ODg3OTgyNzI2.jW18oB5PkWFAW2C8cPJLm7j8rsNJR-eodSeXi1WG9mMg.Vm7rXvy6nwAJV3h-b2b9WuDpPWcZceolrnzTZQX5k_og.PNG/image.png?type=w600_q90',
 },
]

def key(l):
    return (l['date'], l['time'])

for nl in new_lives:
    idx = len(d['lives'])
    for i, l in enumerate(d['lives']):
        if key(l) > key(nl):
            idx = i
            break
    d['lives'].insert(idx, nl)

print('lives after add', len(d['lives']))
ids = [l['id'] for l in d['lives']]
print('live dup ids:', len(ids) - len(set(ids)))
deals_ids = [x['id'] for x in d['deals']]
print('deal dup ids:', len(deals_ids) - len(set(deals_ids)), 'deals', len(deals_ids))
import collections
print('by date', collections.Counter(l['date'] for l in d['lives']))

d['updatedAt'] = '2026-12-09T18:11:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved')
