import json
p = 'deals.json'
d = json.load(open(p))
ids = {x['id']: x for x in d['deals']}

# 실제 상품 페이지를 열어 가격을 확인한 25건 (2026-12-08 21:03~21:10 확인)
checked = {
    # 쿠팡
    "new-20261203-08": "21:03",
    "new-20261202-04": "21:04",
    "new-20261130-14": "21:06",
    "new-20261207-02": "21:06",
    "new-20261129-27": "21:06",
    "new-20261203-06": "21:06",
    "coupang-new-05": "21:06",
    "new-20261203-02": "21:07",
    "ggomaggokka-05": "21:08",
    "ggomaggokka-02": "21:08",
    "new-20261129-10": "21:08",
    "new-20261129-26": "21:08",
    "ggomaggokka-01": "21:09",
    "new-20261129-08": "21:09",
    "new-20261129-16": "21:09",
    # 오늘의집 / 29CM / G마켓
    "cm29-02": "21:04",
    "cm29-06": "21:04",
    "cm29-07": "21:04",
    "meokkaebi-01": "21:04",
    "meokkaebi-03": "21:05",
    "meokkaebi-05": "21:05",
    "meokkaebi-06": "21:05",
    "new-20261205-01": "21:05",
    "new-20261205-03": "21:05",
    "new-20261129-12": "21:05",
}
for i, t in checked.items():
    ids[i]['checked'] = "2026-12-08 " + t

# 구성이 바뀐 상품: 퍼기 티딩러스크 (고구마 120g×3개, 22,860원 → 현재 고구마 120g×2개 구성만 판매)
x = ids['coupang-new-02']
x['name'] = "퍼기 티딩러스크 치발과자 (고구마 120g×2개)"
x['price'] = 16150
x['was'] = 33800
x['disc'] = 52
x['unitValue'] = 673
x['unitBase'] = 240
x['condition'] = "무료배송 · 고구마 120g×2개(240g) · 내일(수) 12/9 도착"
x['sourceNote'] = ("52% 할인(정가 33,800원·와우할인가 16,150원, 일반 17,950원·46%) · 10g당 673원 · "
                   "무료배송 · 상품평 6,780 · 소비기한 2027-01-14 이후 · 내일(수) 12/9 도착 · "
                   "2026-12-08 21:09 재확인: 페이지에서 120g×3개 구성이 사라지고 120g×2개 단일 구성만 판매"
                   "(정가 33,800원), 단가 635→673원/10g(와우)로 상승")
x['note'] = ("고구마 120g×2개(240g) 기준 와우 16,150원(10g당 673원), 일반 17,950원(10g당 748원). "
             "종전 120g×3개(22,860원·635원/10g) 구성은 판매 종료. 단가가 올라 다음 회차 교체 후보.")
x['checked'] = "2026-12-08 21:09"

# 라이브: 이미 시작한 20:30 방송 2건 제거 (21:0x 기준)
before = len(d['lives'])
drop = {"lv-20261208-44", "lv-20261208-118"}
d['lives'] = [l for l in d['lives'] if l['id'] not in drop]

d['updatedAt'] = "2026-12-08T21:10:00+09:00"

json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)

from collections import Counter
print('checked updated:', len(checked) + 1)
print('deals', len(d['deals']), 'lives', before, '->', len(d['lives']))
print('ids unique', len({x['id'] for x in d['deals']}) == len(d['deals']))
print('updatedAt', d['updatedAt'])
print(sorted(Counter(x['checked'] for x in d['deals']).items())[:5])
print('images empty:', sum(1 for x in d['deals'] if not x.get('image')))
print('today lives:', [(l['id'], l['time'], l['title'][:20]) for l in d['lives'] if l['date'] == '2026-12-08'])
