import json, shutil, copy, re

TS = '2026-12-13 13:10'
ISO = '2026-12-13T13:10:00+09:00'
d = json.load(open('deals.json', encoding='utf-8'))
shutil.copy('deals.json', 'work/20261213-1310/deals.before.1213_1310.json')
parsed = {x['id']: x for x in json.load(open('work/20261213-1310/prices.json'))}
before = copy.deepcopy(d)

extra = {
    'new-20261205-04': '쿠폰가 20,720원(기존 79,900원)·12/15(화) 출발 예정·12/16(수)까지 93%·무료배송(한진)',
    'new-20261201-19': '쿠폰가 24,510원(기존 25,800원)·무료배송(CJ)·출발 예정일 미표기',
    'new-20261201-01': "17,900원(14%·기존 20,900원)·오늘출발·내일 12/14(월) 출발 예정·12/15(화)까지 90%·무료배송(롯데)",
}

def arr_of(i):
    s = open(f'work/20261213-1310/pages/{i}.html', encoding='utf-8').read()
    m = re.search(r'>([0-9]{1,2}/[0-9]{1,2}\([월화수목금토일]\))\s*</span>\s*이내 도착 예정', s)
    p = re.search(r'이내 도착 예정[^%]{0,220}?(\d+)%', s)
    return (m.group(1) if m else ''), (p.group(1) if p else '')

n = 0
for x in d['deals']:
    if x['checked'] != '2026-12-13 11:10':
        continue
    r = parsed[x['id']]
    src = x['source']
    if src == '오늘의집':
        a, pct = arr_of(x['id'])
        det = f"{x['price']:,}원·{x['disc']}%·{a} 이내 도착 예정" + (f" {pct}%" if pct else '') + "·재고 있음"
    elif src == '무신사':
        det = f"finalPrice {x['price']:,}원·{x['disc']}%(정가 {x['was']:,}원)·재고 있음"
    else:
        det = extra.get(x['id'], f"{x['price']:,}원")
    x['sourceNote'] = x['sourceNote'] + f" · {TS} 재확인(가격 유지: {det})"
    x['checked'] = TS
    n += 1

# lives: nothing started before 13:10 (min 14:30) -> unchanged
removed = [lv for lv in d['lives'] if lv['date'] == '2026-12-13' and lv['time'] <= '13:10']
d['updatedAt'] = ISO

json.dump(d, open('deals.json', 'w'), ensure_ascii=False, indent=1)

print('updated', n)
print('removed lives', [(r['time'], r['platform'], r['title'][:30]) for r in removed])
print('lives', len(before['lives']), '->', len(d['lives']))
print('deals', len(d['deals']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('updatedAt', d['updatedAt'])
print('weekendUpdatedAt', d['weekendUpdatedAt'], 'gongguUpdatedAt', d['gongguUpdatedAt'])
