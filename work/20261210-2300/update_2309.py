import json, datetime

P = 'deals.json'
d = json.load(open(P, encoding='utf-8'))

upd = {
 'new-20261130-15': ('23:08', '쿠팡: 15,150원·41%(26,000원)·10g당 631원·일반 15,890원(38%)·상품평 1,996·내일(금) 12/11 도착 → 유지'),
 'new-20261129-13': ('23:08', '쿠팡: 8,790원·26%(12,000원)·100g당 977원·상품평 9,399·화요일 12/15 도착 → 유지'),
 'gomaggokka-02':   ('23:09', '쿠팡: 36,900원·71%(129,000원)·상품평 34·무료배송·내일(금) 12/11 도착 → 유지'),
 'gomaggokka-05':   ('23:09', '쿠팡: 30,880원·61%(79,880원)·10,000원 쿠폰 시 40,880원·상품평 31·무료배송·내일(금) 12/11 도착 → 유지'),
}

hit = 0
for x in d['deals']:
    if x['id'] in upd:
        t, txt = upd[x['id']]
        stamp = '2026-12-10 ' + t
        x['checked'] = stamp
        x['sourceNote'] = x['sourceNote'].rstrip() + ' · ' + stamp + ' 재확인(' + txt + ')'
        hit += 1

now = datetime.datetime.now()
d['updatedAt'] = now.strftime('%Y-%m-%dT%H:%M:00+09:00')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updated', hit, 'updatedAt', d['updatedAt'])
