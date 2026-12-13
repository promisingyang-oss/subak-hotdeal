import json, shutil

SRC = 'deals.json'
shutil.copy('work/deals.before.1214_0800.json', SRC)
d = json.load(open(SRC, encoding='utf-8'))
OLD = '2026-12-14 00:07'

TS_OHOU = '2026-12-14 08:04'
TS_MUS = '2026-12-14 08:05'
TS_GM = '2026-12-14 08:06'
TS_29 = '2026-12-14 08:06'

ohou = json.load(open('work/20261214-0800/ohou.json'))
free = {'new-20261129-06': '배송비 3,000원(3만원↑ 무료)', 'ohou-new-12': '배송 3,500원 선결제'}

plan = {}
for iid, v in ohou.items():
    s = int(v['selling']); r = int(v['regular']); rv = int(v['review'])
    deliv = free.get(iid, '무료배송')
    note = f"{s:,}원(정가 {r:,}원) · {deliv} · 리뷰 {rv:,} · {TS_OHOU} 오늘의집 상품 페이지 확인(판매중·품절 아님)"
    plan[iid] = (note, TS_OHOU, {}, None)

plan['new-20261210-1'] = (f'최종 28,320원(정가 59,000원) · 재고 있음(InStock) · {TS_MUS} 무신사 상품 페이지 확인', TS_MUS, {}, None)
plan['new-20261207-03'] = (f'최종 8,420원(정가 29,900원) · 재고 있음(InStock) · {TS_MUS} 무신사 상품 페이지 확인', TS_MUS, {}, None)
plan['new-20261203-05'] = (f'최종 35,700원(정가 79,000원) · 재고 있음(InStock) · {TS_MUS} 무신사 상품 페이지 확인', TS_MUS, {}, None)

plan['new-20261201-20'] = (
    f'14,080원(정가 17,600원·20%) · 배송비 3,000원(3만원↑ 무료)·제주 3,000원/도서산간 5,000원 · CJ택배 내일 12/15(화) 출발 예정 · 상품평 0 · {TS_GM} G마켓 상품 페이지 확인',
    TS_GM, {}, '배송비 3,000원(30,000원↑ 무료) · 세라믹 이유식 가위 · 내일 12/15(화) 출발 예정')
plan['new-20261201-19'] = (
    f'24,510원 쿠폰가(정가 25,800원·5%) · 무료배송(CJ택배) · 상품평 2(4.0) · {TS_GM} G마켓 상품 페이지 확인',
    TS_GM, {}, None)
plan['new-20261201-01'] = (
    f'17,900원 쿠폰가(정가 20,900원·14%) · 1매당 13원 · 무료배송(롯데택배) · 상품평 43,403(4.7) · 오늘출발(12시 전)·12/15(화) 90% · {TS_GM} G마켓 상품 페이지 확인',
    TS_GM, {}, '쿠폰가 · 무료배송(롯데택배) · 70매 20팩(1,400매) · 오늘출발 · 12/15(화)까지 90%')
plan['gmarket-new-01'] = (
    f'16,630원(정가 28,180원·40%) · 배송비 3,000원(10만원↑ 무료)·제주 3,000원/도서산간 5,000원 · 오늘출발(12시 전)·12/15(화) 85% · 상품평 0 · {TS_GM} G마켓 상품 페이지 확인',
    TS_GM, {}, '16,630원 · 배송비 3,000원(100,000원 이상 무료) · 오늘출발 · 12/15(화) 85%')

plan['cm29-10'] = (
    f'23,800원 → 19,660원(17% 할인) · 리뷰 119 · 조건부 무료배송(배송비 2,500원, 3만원↑ 무료)·제주/도서산간 추가 없음 · 3일 이내 배송 시작 · {TS_29} 29CM 상품 페이지 확인',
    TS_29,
    {'price': 19660, 'was': 23800, 'disc': 17},
    '17% 할인(23,800→19,660원) · 배송비 2,500원(3만원 이상 무료) · 3일 이내 배송 시작 · 리뷰 119')

hit = 0
got = set()
for x in d['deals']:
    if x['checked'] == OLD:
        got.add(x['id'])
        note, ts, ov, cond = plan[x['id']]
        x['sourceNote'] = note
        x['checked'] = ts
        x.update(ov)
        if cond:
            x['condition'] = cond
        hit += 1

print('block ids:', len(got), 'updated:', hit)
print('block ids without plan:', sorted(got - set(plan)))
print('plan ids not in block:', sorted(set(plan) - got))

for x in d['deals']:
    if x['id'] == 'cm29-10':
        x['note'] = ('밍크 니트 아기 바라클라바. 23,800원 → 19,660원(17% 할인, 2026-12-14 08:06 확인), '
                     '리뷰 119개. 배송비 2,500원(30,000원 이상 무료, 제주/도서산간 추가 없음).')

d['updatedAt'] = '2026-12-14T08:09:00+09:00'

json.dump(d, open(SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

d2 = json.load(open(SRC, encoding='utf-8'))
import collections
print('counts:', len(d2['deals']), len(d2['lives']), len(d2['weekend']), len(d2['gonggu']))
print('checked dist:', sorted(collections.Counter(x['checked'] for x in d2['deals']).items()))
L = [len(x['sourceNote']) for x in d2['deals']]
print('sourceNote total/max:', sum(L), max(L))
print('ids unique:', len({x['id'] for x in d2['deals']}))
print('future checked:', [x['id'] for x in d2['deals'] if x['checked'] > '2026-12-14 08:09'])
