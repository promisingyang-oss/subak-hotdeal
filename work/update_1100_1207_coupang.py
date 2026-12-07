#!/usr/bin/env python3
# 쿠팡 접근이 간헐적으로 열린 구간에 추가 확인한 5건 반영
import json, subprocess

PATH = 'deals.json'
TS = subprocess.check_output(['bash', '-lc', "TZ=Asia/Seoul date '+%Y-%m-%d %H:%M'"]).decode().strip()
d = json.load(open(PATH, encoding='utf-8'))

extra = {
 'coupang-new-03': '9,900원·60% 유지(25,000원·100g당 330원·상품평 461·12/11(금) 도착 예정)',
 'coupang-new-05': '9,480원·5% 유지(9,980원·100g당 1,042원·상품평 288,803)',
 'new-20261203-08': '128,230원(6개) 유지(1개 21,770원·100g당 2,721원·상품평 69,536)',
 'new-20261203-02': '9,900원·66% 유지(29,900원·100g당 330원·상품평 319·단 5개 남음·11,000원 쿠폰 48분 남음)',
}

for x in d['deals']:
    if x['id'] in extra:
        x['sourceNote'] = x['sourceNote'].rstrip(' ·') + f" · {TS} 재확인({extra[x['id']]})"
        x['checked'] = TS
    if x['id'] == 'new-20261202-09':
        old = f"{TS} 재확인(26,800원 → **15,430원·42%**로 인상(100g당 309원), 정가 26,800원 유지, 쿠팡 접근 재개 시점 확인)"
        new = f"{TS} 재확인(표시가 26,800원 → **15,430원·42%**로 인상(100g당 309원), 정가 26,800원 유지, 페이지 별도 표기 할인가 11,370원)"
        x['sourceNote'] = x['sourceNote'].replace(old, new)
        x['condition'] = "무료배송 · 대과 5kg 1박스 · 상품평 471 · 12/10(목) 도착 예정 · 페이지 별도 할인가 11,370원 표기"
        x['note'] = "13brix 고당도 제주 감귤 대과 5kg, 표시가 15,430원(42%, 100g당 309원). 12/6 밤 확인가 13,880원(48%)보다 1,550원 올랐고, 페이지에 11,370원 별도 할인가가 표기됩니다."

json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
c = Counter(x['checked'] for x in d['deals'])
print('checked 분포:', dict(sorted(c.items())))
print('deals', len(d['deals']), 'lives', len(d['lives']))
print('new-20261202-09 note:', [x['note'] for x in d['deals'] if x['id']=='new-20261202-09'][0])
