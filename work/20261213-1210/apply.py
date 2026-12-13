import json, shutil, copy

TS = '2026-12-13 12:12'
ISO = '2026-12-13T12:12:00+09:00'
d = json.load(open('deals.json', encoding='utf-8'))
shutil.copy('deals.json', 'work/20261213-1210/deals.before.1213_1210.json')
parsed = {x['id']: x for x in json.load(open('work/20261213-1210/parsed.json'))}
before = copy.deepcopy(d)

extra = {
    'new-20261203-07': '무신사 상품 페이지 도착 예정 12/16(수)',
    'new-20261208-4': '도착보장 12/14(월)·후기 67(4.9)',
    'new-20261129-25': '세일가 142,900원·쿠폰가 121,470원·추가 1,130원 적용',
}

n = 0
for x in d['deals']:
    if x['checked'] != '2026-12-13 10:13':
        continue
    r = parsed[x['id']]
    src = x['source']
    if src == '오늘의집':
        det = f"{x['price']:,}원·{x['disc']}%·{r.get('arr') or (r.get('dep') + ' 출발') or '배송표기 확인'}·재고 있음"
    elif src == '무신사':
        det = extra.get(x['id'], f"finalPrice {x['price']:,}원·{x['disc']}%(정가 {x['was']:,}원)")
    elif src == '29CM':
        det = f"{x['price']:,}원·58%·재고 있음" if x['id'] == 'new-20261202-08' else f"{x['price']:,}원·재고 있음"
    elif src == 'G마켓':
        det = extra.get(x['id'], f"할인가 {x['price']:,}원(정가 {x['was']:,}원)")
    elif src == '카카오톡딜':
        det = f"{x['price']:,}원·무료배송·리뷰 28"
    else:
        det = f"{x['price']:,}원"
    x['sourceNote'] = x['sourceNote'] + f" · {TS} 재확인(가격 유지: {det})"
    x['checked'] = TS
    n += 1

# condition fix: 무신사 오실롯 - page states 12/16(수) 도착 예정
for x in d['deals']:
    if x['id'] == 'new-20261203-07':
        x['condition'] = x['condition'].replace('12/14(월) 발송 예정', '12/16(수) 도착 예정')

# lives: remove started (before 12:12 on 2026-12-13)
removed = []
keep = []
for lv in d['lives']:
    if lv['date'] == '2026-12-13' and lv['time'] <= '12:10':
        removed.append(lv)
    else:
        keep.append(lv)
d['lives'] = keep
d['updatedAt'] = ISO

json.dump(d, open('deals.json', 'w'), ensure_ascii=False, indent=1)

print('updated', n)
print('removed lives', [(r['time'], r['platform'], r['title'][:30], r['id']) for r in removed])
print('lives', len(before['lives']), '->', len(d['lives']))
print('deals', len(d['deals']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('updatedAt', d['updatedAt'])
