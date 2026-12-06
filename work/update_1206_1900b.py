# -*- coding: utf-8 -*-
"""2026-12-06 19시 회차 2차: 남은 쿠팡 5건 확인 반영"""
import json, datetime, collections

PATH = 'deals.json'
d = json.load(open(PATH, encoding='utf-8'))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
stamp = now.strftime('%Y-%m-%d %H:%M')
iso = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

ver = {
 'new-20261203-02': '9,900원·66%(29,900원) 유지 · 100g당 330원 · 상품평 314 · "단 5개 남음" 재고 임박 표기 · 12/10(목) 도착 예정',
 'new-20261203-06': '15,710원·5%(16,540원) 유지 · 1매당 8원 · 상품평 23,465 · 내일(월) 12/7 도착',
 'coupang-new-02': '23,600원·53%(50,700원) 유지 · 10g당 656원 · 상품평 6,763 · 내일(월) 12/7 도착',
 'new-20261129-13': '8,790원·26%(12,000원) 유지 · 100g당 977원 · 상품평 9,333 · 12/10(목) 도착 예정',
 'coupang-new-01': '71,600원·26%(97,800원) 유지 · 2개 묶음 쿠폰할인 · 100g당 4,475원 · 상품평 3,715 · 내일(월) 12/7 도착',
}
n = 0
for x in d['deals']:
    if x['id'] in ver:
        x['sourceNote'] = x['sourceNote'] + ' · ' + stamp + ' 재확인(' + ver[x['id']] + ')'
        x['checked'] = stamp
        n += 1
print('updated', n)
print(collections.Counter(x['checked'] for x in d['deals']))
d['updatedAt'] = iso
print('now', stamp)
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
