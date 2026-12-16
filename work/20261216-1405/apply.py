#!/usr/bin/env python3
"""2026-12-16 14:10 순환 갱신 — deals.json 적용 스크립트.
- 비쿠팡 12:04 구간 34건 checked 갱신 + 조건 표기 정정(도착일 등) + 가격 인하 1건(new-20261207-03 8,420→8,030)
- 라이브: 시작(14:00) 방송 제거 + 캘린더 누락 육아·식품 예정 방송 보충
"""
import json, re, urllib.parse, datetime, shutil

ROOT = '/workspace/subak-hotdeal'
KST = datetime.timezone(datetime.timedelta(hours=9))
now = datetime.datetime.now(KST)
TS = now.strftime('%Y-%m-%d %H:%M')
TS_ISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
HHMM = now.strftime('%H:%M')
shutil.copy(f'{ROOT}/deals.json', f'{ROOT}/work/deals.before.1405.json')

D = json.load(open(f'{ROOT}/deals.json', encoding='utf-8'))

# ---------- 1) deals: 12:04 구간 34건 ----------
UPD = {
 'new-20261210-1': ('무신사 28,320원(정가 59,000원·52%) 유지·결산 빅세일·후기 4.3(4)·판매중 → 유지', None),
 'new-20261207-03': ('무신사 8,030원(정가 29,900원·73%)·후기 5(5.0)·판매중 → 8,420원에서 390원 인하(72%→73%)', None),
 'new-20261215-1': ('무신사 19,470원(정가 99,900원·81%) 유지·후기 5(9)·판매중 → 유지', None),
 'new-20261205-01': ('오늘의집 8,900원(정가 28,800원·69%) 유지·무료배송·12/18(금) 90% → 유지', [('12/17(목) 이내 90%', '12/18(금) 이내 90%')]),
 'new-20261214-2': ('오늘의집 14,500원(정가 41,000원·64%) 유지·배송비 3,000원(3만원↑ 무료)·12/18(금) 97% → 유지', [('12/17(목) 이내 97%', '12/18(금) 이내 97%')]),
 'new-20261205-03': ('오늘의집 11,490원(정가 29,900원·61%) 유지·무료배송·12/18(금) 96% → 유지', [('12/17(목) 이내 96%', '12/18(금) 이내 96%')]),
 'new-20261204-02': ('오늘의집 10,900원(정가 15,000원·27%) 유지·무료배송·12/18(금) → 유지', [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261203-05': ('무신사 34,320원(정가 79,000원·57%) 유지·후기 6(5.0)·판매중 → 유지', None),
 'new-20261201-20': ('G마켓 12,320원 할인가(기존가 17,600원·30%) 유지·내일 12/17(목) 출발 예정·판매중 → 유지', None),
 'new-20261201-19': ('G마켓 24,510원 쿠폰가(기존가 25,800원·5%) 유지·무료배송(CJ) → 유지', None),
 'new-20261201-14': ('G마켓 19,350원 쿠폰가(기존가 26,500원·26%) 유지·오늘출발(오후 3시 전)·12/19(토)까지 90% → 유지', [('오늘출발 마감(내일 출발) · 12/17(목)까지 80%', '오늘출발(오후 3시 전) · 12/19(토)까지 90%')]),
 'new-20261201-10': ('오늘의집 23,900원(정가 45,000원·46%) 유지·판매중·12/18(금) → 유지', [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261201-09': ('오늘의집 16,490원(정가 32,900원·49%) 유지·판매중·12/18(금) → 유지', [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261130-12': ('오늘의집 47,900원(정가 76,000원·36%) 유지·무료배송·12/18(금) → 유지', [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261129-32': ('G마켓 11,610원 쿠폰가(기존가 14,500원·19%) 유지·무료배송(CJ)·12/18(금)까지 97% → 유지', [('12/17(목)까지 96%', '12/18(금)까지 97%')]),
 'new-20261129-20': ('오늘의집 21,900원(정가 27,900원·21%) 유지·12/18(금) 84% → 유지', [('12/17(목) 이내 도착 88%', '12/18(금) 이내 도착 84%')]),
 'new-20261129-12': ('G마켓 11,290원 쿠폰가(기존가 14,100원·19%) 유지·12/18(금) 출발·12/21(월) 97% → 유지', None),
 'new-20261129-06': ('오늘의집 5,200원(정가 6,500원·20%) 유지·12/18(금) 99% → 유지', [('12/17(목) 이내 도착 99%', '12/18(금) 이내 도착 99%')]),
 'new-20261129-05': ('오늘의집 108,900원(정가 125,000원·13%) 유지·무료배송·12/18(금) → 유지', [('12/17(목) 이내 도착', '12/18(금) 이내 도착')]),
 'new-20261129-02': ('오늘의집 41,800원(정가 79,800원·47%) 유지·12/18(금) 87% → 유지', [('12/17(목) 이내 86%', '12/18(금) 이내 87%')]),
 'ohou-new-13': ('오늘의집 13,000원(정가 16,200원·19%) 유지·12/22(화) 92% → 유지', [('12/21(월) 이내 도착 92%', '12/22(화) 이내 도착 92%')]),
 'ohou-new-12': ('오늘의집 11,900원(정가 16,500원·27%) 유지·12/18(금) 99% → 유지', [('12/17(목) 이내 도착 99%', '12/18(금) 이내 도착 99%')]),
 'ohou-new-07': ('오늘의집 33,900원(정가 79,200원·57%) 유지·12/18(금) 94% → 유지', [('12/17(목) 이내 도착 94%', '12/18(금) 이내 도착 94%')]),
 'ohou-new-04': ('오늘의집 36,700원(정가 77,960원·52%) 유지·리뷰 20,354·12/18(금) 92% → 유지', [('리뷰 20,332 · 12/17(목) 이내 92%', '리뷰 20,354 · 12/18(금) 이내 92%')]),
 'ohou-new-03': ('오늘의집 24,900원(정가 37,800원·34%) 유지·12/18(금) 80% → 유지', [('12/17(목) 이내 80%', '12/18(금) 이내 80%')]),
 'new-20261214-3': ('오늘의집 14,900원(정가 25,800원·42%) 유지·12/18(금) 99% → 유지', [('12/17(목) 이내 도착 99%', '12/18(금) 이내 도착 99%')]),
 'ohou-new-01': ('오늘의집 123,440원(정가 174,000원·29%) 유지·12/18(금) 87% → 유지', [('12/17(목) 이내 87%', '12/18(금) 이내 87%')]),
 'gmarket-new-01': ('G마켓 16,630원(기존가 28,180원·40%) 유지·배송비 3,000원(10만원↑ 무료)·오늘출발 마감(내일 출발) → 유지', None),
 'new-20261214-4': ('오늘의집 26,900원(정가 33,900원·20%) 유지·12/18(금) 99% → 유지', [('12/17(목) 이내 도착 99%', '12/18(금) 이내 도착 99%')]),
 'meokkaebi-02': ('오늘의집 19,390원(정가 27,900원·30%) 유지·12/21(월) 91% → 유지', [('12/18(금) 이내 91%', '12/21(월) 이내 91%')]),
 'meokkaebi-01': ('오늘의집 25,900원(정가 41,160원·37%) 유지·12/18(금) 94% → 유지', [('12/17(목) 이내 94%', '12/18(금) 이내 94%')]),
 'new-20261214-5': ('G마켓 9,890원 쿠폰가(기존가 11,900원·16%) 유지·12/21(월) 출발 예정·12/22(화)까지 87% → 유지', [('12/17(목) 출발 예정', '12/21(월) 출발 예정 · 12/22(화)까지 87%')]),
 'new-20261216-1': ('오늘의집 12,360원(정가 28,720원·56%) 유지·무료배송·12/18(금) 90% → 유지', [('12시 전 결제 시 오늘출발', '지금 주문 시 내일 출발 · 12/18(금) 이내 90%')]),
 'new-20261216-2': ('오늘의집 34,900원(정가 50,900원·31%) 유지·무료배송·12/18(금) → 유지', None),
}

hit = 0
for x in D['deals']:
    if x['id'] in UPD and x['checked'] == '2026-12-16 12:04':
        txt, reps = UPD[x['id']]
        x['sourceNote'] = x['sourceNote'] + f' · 12/16 {HHMM} 재확인({txt})'
        x['checked'] = TS
        if reps:
            for a, b in reps:
                if a in x['condition']:
                    x['condition'] = x['condition'].replace(a, b)
                else:
                    print('COND MISS', x['id'], a)
        hit += 1
print('deals checked updated:', hit, '/', len(UPD))
assert hit == len(UPD)

# 가격 인하 1건: new-20261207-03 8,420 → 8,030
p = next(x for x in D['deals'] if x['id'] == 'new-20261207-03')
assert p['price'] == 8420, p['price']
p['price'] = 8030
p['disc'] = 73
p['condition'] = p['condition'].replace('쿠폰적용가 8,420원(72%)', '쿠폰적용가 8,030원(73%)')
p['note'] = p['note'].replace('29,900원 → 8,420원(72%)', '29,900원 → 8,030원(73%)')
print('new-20261207-03 →', p['price'], p['disc'], '|', p['condition'])

# ---------- 2) lives ----------
NV = json.load(open(f'{ROOT}/work/20261216-1405/nv_timeline_full.json', encoding='utf-8'))
OG = json.load(open(f'{ROOT}/work/20261216-1405/og_naver_new.json', encoding='utf-8'))
KK = json.load(open(f'{ROOT}/work/20261216-1405/kk_CATEGORY-2_20261216.json', encoding='utf-8'))

NV_ADD = [2124773,2125652,2132058,2089678,2105367,2124686,2124888,2132061,2121376,2124662,
          2084215,2116712,2107175,2131127,2090360,2102151,2106557,2123833,2130903,2128004,
          2101896,2123799,2123549,2094464,2089466,2090200,2097370,2113948,2088622,2107687,
          2103300,2119037,2132744]
KK_ADD = [62993,63049,62973]

# locate broadcasts
nv_index = {}
for key, lst in NV.items():
    for it in lst:
        b = it['broadcast']
        nv_index[b['id']] = it

def clean(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()

def mk_nv(i):
    it = nv_index[i]
    b = it['broadcast']; owner = (it.get('owner') or {}).get('name') or ''
    prods = it.get('shoppingProducts') or []
    prod = next((p for p in prods if p.get('represent')), prods[0] if prods else None)
    title = clean(b['title'])
    benefits = [clean(x.get('message')) for x in (it.get('benefits') or []) if x.get('message')]
    tag = benefits[0] if benefits else (clean(b.get('description')) or owner)
    note_parts = []
    if prod:
        pname = clean(prod.get('name', ''))
        price = prod.get('price'); sale = prod.get('salePrice'); dr = prod.get('discountRate') or 0
        brand = clean(prod.get('brandName') or owner)
        note_parts.append(brand if brand else owner)
        if dr and sale and sale > price:
            note_parts.append(f'{pname} {sale:,}원 → {price:,}원({dr}%)')
        else:
            note_parts.append(f'{pname} {price:,}원')
        if prod.get('freeDelivery'):
            note_parts.append('무료배송')
        elif prod.get('deliveryFee'):
            note_parts.append(f"배송비 {prod['deliveryFee']:,}원")
        if owner and owner != brand:
            note_parts.append(owner)
    else:
        note_parts = [owner] if owner else []
    note = ' · '.join([p for p in note_parts if p])
    dt = b['expectedStartDate'][:10]; tm = b['expectedStartDate'][11:16]
    og = (OG.get(str(i)) or {}).get('img') or b.get('standByImage')
    return {'id': f'lv-{dt.replace("-","")}-{i}', 'date': dt, 'time': tm,
            'platform': '네이버 쇼핑라이브', 'title': title, 'tag': tag, 'note': note,
            'url': f'https://shoppinglive.naver.com/livebridge/{i}', 'image': og}

def mk_kk(c):
    title = clean(c['displayTitle'])
    tag = clean(c.get('mainBenefit')) or '알림받기'
    ch = (c.get('liveDisplaySaleChannel') or {}).get('name') or ''
    prods = c.get('mainProducts') or []
    p = prods[0] if prods else None
    parts = []
    if ch: parts.append(ch)
    if p:
        pname = clean(p.get('name', ''))
        orig = p.get('originalPrice'); disc = p.get('discountedPrice') or orig
        if orig and disc and disc < orig:
            rate = round((1 - disc / orig) * 100)
            parts.append(f'{pname} {orig:,}원 → {disc:,}원({rate}%)')
        else:
            parts.append(f'{pname} {disc:,}원' if disc else pname)
        if any(t.get('type') == 'FREE_DELIVERY' for t in (p.get('tags') or [])):
            parts.append('무료배송')
        store = clean(p.get('storeName') or '')
        if store and store != ch:
            parts.append(store)
    note = ' · '.join(parts)
    t = c['liveStartAt']
    dt = f'{t[:4]}-{t[4:6]}-{t[6:8]}'; tm = f'{t[8:10]}:{t[10:12]}'
    img = 'https://img1.kakaocdn.net/thumb/R360x0.fwebp.q82/?fname=' + urllib.parse.quote(c['coverImageUrl'], safe='')
    return {'id': f'lv-{t[:8]}-{c["liveContentId"]}', 'date': dt, 'time': tm,
            'platform': '카카오 쇼핑라이브', 'title': title, 'tag': tag, 'note': note,
            'url': f'https://shoppinglive.kakao.com/live/{c["liveContentId"]}', 'image': img}

new_nv = [mk_nv(i) for i in NV_ADD]
kk_by_id = {c['liveContentId']: c for c in KK['contents']}
new_kk = [mk_kk(kk_by_id[i]) for i in KK_ADD]

# remove lives already started (date 2026-12-16, time <= now HH:MM)
def started(x):
    return x['date'] == '2026-12-16' and x['time'] <= HHMM

before = len(D['lives'])
removed = [x['id'] for x in D['lives'] if started(x)]
lives = [x for x in D['lives'] if not started(x)]
print('removed started:', removed)

# group by date contiguous and insert per platform sorted by time
seen_dates = []
for x in lives:
    if not seen_dates or seen_dates[-1] != x['date']:
        seen_dates.append(x['date'])
groups = {dt: [] for dt in seen_dates}
for x in lives:
    groups[x['date']].append(x)

newlives = []
for dt in seen_dates:
    g = groups[dt]
    nv = [x for x in g if '네이버' in x['platform']] + [x for x in new_nv if x['date'] == dt]
    kk = [x for x in g if '카카오' in x['platform']] + [x for x in new_kk if x['date'] == dt]
    nv.sort(key=lambda x: x['time']); kk.sort(key=lambda x: x['time'])
    newlives += nv + kk

# sanity: all added dates exist in seen_dates
all_add_dates = {x['date'] for x in new_nv + new_kk}
assert all_add_dates <= set(seen_dates), all_add_dates - set(seen_dates)

ids = [x['id'] for x in newlives]
assert len(ids) == len(set(ids)), 'dup ids'
D['lives'] = newlives
D['updatedAt'] = TS_ISO

json.dump(D, open(f'{ROOT}/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('TS', TS, 'lives', before, '->', len(newlives), '(+%d nv, +%d kk, -%d)' % (len(new_nv), len(new_kk), len(removed)))
from collections import Counter
print(Counter(x['date'] for x in newlives))
