import json, io

p='deals.json'
d=json.load(open(p, encoding='utf-8'))

STAMP_A='2026-12-08 16:09'   # 13:07 회차 25건 (16:05~16:09 확인)
STAMP_B='2026-12-08 16:11'   # 14:04~14:08 오늘의집 22건 (16:09~16:11 확인)

batch_a = """new-20261206-01 new-20261205-04 new-20261208-3 new-20261202-03 new-20261207-1
new-20261130-12 new-20261129-30 new-20261129-28 new-20261201-10 new-20261129-20
new-20261129-19 new-20261129-12 new-20261203-02 new-20261129-08 new-20261129-06
new-20261129-05 new-20261129-02 coupang-new-02 cm29-10 cm29-07 cm29-06 cm29-02
ggomayongpum-02 new-20261202-07 ggomaggokka-01""".split()

batch_b = """new-20261203-01 new-20261130-11 new-20261204-02 new-20261129-29 new-20261129-18
ohou-new-13 ohou-new-12 ohou-new-10 ohou-new-09 ohou-new-07 ohou-new-06 ohou-new-05
ohou-new-04 ohou-new-02 ohou-new-01 meokkaebi-06 meokkaebi-05 meokkaebi-03
meokkaebi-01 new-20261205-01 new-20261205-03 new-20261208-5""".split()

ids={x['id'] for x in d['deals']}
missing=[i for i in batch_a+batch_b if i not in ids]
assert not missing, missing

deals=[]
replaced=None
for x in d['deals']:
    if x['id']=='new-20261129-28':
        replaced=x
        continue
    if x['id'] in batch_a:
        x['checked']=STAMP_A
    elif x['id'] in batch_b:
        x['checked']=STAMP_B
    deals.append(x)

assert replaced is not None
new_item={
 "id":"new-20261208-6",
 "name":"일화 천연사이다 제로 1.5L X 12pet",
 "brand":"일화",
 "price":14900,
 "was":25900,
 "disc":42,
 "unitLabel":"100ml당",
 "unitValue":83,
 "unitBase":18000,
 "unitWord":"ml",
 "badges":["무료배송"],
 "condition":"무료배송 · 1.5L 12펫 · 12/10(목) 이내 도착 90%",
 "source":"오늘의집",
 "sourceNote":"42% 할인 14,900원(정가 25,900원)·특가·무료배송 · 리뷰 3(5.0) · 12/10(목) 이내 도착 90% · 2026-12-08 16:11 확인",
 "checked":STAMP_B,
 "url":"https://store.ohou.se/goods/3035712",
 "refUrl":"",
 "note":"1.5L 12펫 14,900원(100ml당 83원). 제로 칼로리 탄산, 온가족 대용량. 종전 나랑드사이다 345ml 24캔(12,900원)이 16,900원(15%)으로 올라 교체.",
 "ages":["family","kids"],
 "cat":"음료·유제품",
 "emoji":"🥤",
 "image":"https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-563543799296064.png?w=1200",
 "addedAt":"2026-12-08T16:11:00+09:00"
}
# insert at the front (목록은 addedAt 최신순 정렬)
deals.insert(0, new_item)

d['deals']=deals
d['updatedAt']='2026-12-08T16:12:00+09:00'

ids=[x['id'] for x in deals]
assert len(ids)==len(set(ids)), 'dup ids'
assert len(deals)>=100, len(deals)
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals', len(deals), 'updatedAt', d['updatedAt'])
print('replaced:', replaced['id'], replaced['name'], replaced['price'], '->', new_item['price'])
