import json, shutil, copy

TS = '2026-12-13 14:10'
ISO = '2026-12-13T14:10:00+09:00'
d = json.load(open('deals.json', encoding='utf-8'))
shutil.copy('deals.json', 'work/20261213-1410/deals.before.1213_1410.json')
parsed = {x['id']: x for x in json.load(open('work/20261213-1410/parsed.json'))}
before = copy.deepcopy(d)
byid = {x['id']: x for x in d['deals']}

gmarket = {
    'new-20261129-32': '12,760원(12%, 기존 14,500원)·무료배송(CJ)·오늘출발(주말로 12/14(월) 출발 예정)·12/15(화)까지 96%',
    'new-20261129-12': '12,920원(15%, 기존 15,200원)·무료배송(CJ)·12/17(목) 출발 예정·12/19(토)까지 97%·가격인하 420원',
    'new-20261201-20': '14,080원(20%, 기존 17,600원)·배송비 3,000원(30,000원↑ 무료)·12/15(화) 출발 예정',
    'new-20261201-14': '21,200원 쿠폰가(20%, 기존 26,500원)·무료배송(한진)·오늘출발(주말로 12/14(월) 출발 예정)·12/15(화)까지 99%',
    'gmarket-new-01': '16,630원(40%, 기존 28,180원)·배송비 3,000원(100,000원↑ 무료)·오늘출발(주말로 12/14(월) 출발 예정)·12/15(화)까지 99%',
    'new-20261205-04': '20,720원 쿠폰가(74%, 기존 79,900원)·무료배송(한진)·12/15(화) 출발 예정·12/16(수)까지 93%',
    'new-20261201-19': '24,510원 쿠폰가(5%, 기존 25,800원)·무료배송(CJ)·출발 예정일 미표기',
    'new-20261201-01': '17,900원(14%, 기존 20,900원)·무료배송(롯데)·오늘출발(주말로 12/14(월) 출발 예정)·12/15(화)까지 90%',
}

ohou_extra = {
    'new-20261209-2': '12/15(화) 이내 도착',
    'meokkaebi-06': '12/15(화) 이내 도착',
    'meokkaebi-03': '12/15(화) 이내 도착',
}
cm29_rev = {'new-20261202-08': '1', 'cm29-10': '117', 'cm29-07': '13', 'cm29-06': '218', 'cm29-02': '17'}

n = 0
for x in d['deals']:
    if x['source'] == '쿠팡':
        continue
    is_target = (x['checked'] == '2026-12-13 12:12') or (x['source'] == 'G마켓' and x['checked'] == '2026-12-13 13:10')
    if not is_target:
        continue
    i = x['id']
    src = x['source']
    if src == 'G마켓':
        det = gmarket[i]
    elif src == '오늘의집':
        r = parsed[i]
        arr = r.get('arr') or ohou_extra[i]
        det = f"{x['price']:,}원·{x['disc']}%·{arr}·재고 있음"
    elif src == '무신사':
        r = parsed[i]
        det = f"finalPrice {x['price']:,}원·{x['disc']}%(정가 {x['was']:,}원)·{r['arr']} 도착 예정·재고 있음"
    elif src == '29CM':
        det = f"{x['price']:,}원·재고 있음·리뷰 {cm29_rev[i]}"
    elif src == '카카오톡딜':
        det = f"{x['price']:,}원·리뷰 28"
    else:
        det = f"{x['price']:,}원"
    x['sourceNote'] = x['sourceNote'].rstrip() + f" · {TS} 재확인(가격 유지: {det})"
    x['checked'] = TS
    n += 1

# lives: nothing started before 14:10 today (earliest today 14:30) -> unchanged
removed = [lv for lv in d['lives'] if (lv['date'], lv['time']) <= ('2026-12-13', '14:10')]
d['updatedAt'] = ISO

json.dump(d, open('deals.json', 'w'), ensure_ascii=False, indent=1)

print('updated', n)
print('would-remove lives', [(r['date'], r['time'], r['title'][:25]) for r in removed])
print('deals', len(before['deals']), '->', len(d['deals']))
print('lives', len(before['lives']), '->', len(d['lives']))
print('weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
print('updatedAt', d['updatedAt'])
print('weekendUpdatedAt', d['weekendUpdatedAt'], 'gongguUpdatedAt', d['gongguUpdatedAt'], 'gongguLinkCheckedAt', d['gongguLinkCheckedAt'])
