import json, collections
p='deals.json'
d=json.load(open(p))

checked = {
 '2026-12-08 19:05': ['new-20261202-05','new-20261202-02','new-20261208-1','new-20261204-01','new-20261201-07','new-20261129-32'],
 '2026-12-08 19:06': ['ohou-new-03','meokkaebi-02','new-20261201-09','new-20261205-02','new-20261202-08'],
 '2026-12-08 19:07': ['new-20261201-08','new-20261129-25','new-20261207-03','new-20261203-05','new-20261201-19'],
 '2026-12-08 19:08': ['new-20261201-20','new-20261201-14','gmarket-new-01','new-20261201-01','new-20261129-37'],
 '2026-12-08 19:09': ['new-20261201-03','new-20261204-03','coupang-new-03','new-20261201-05','new-20261130-18','new-20261130-15','new-20261130-16','new-20261130-04'],
}
applied=set()
for ts, ids in checked.items():
    for i in ids:
        hits=[x for x in d['deals'] if x['id']==i]
        assert len(hits)==1, (i,len(hits))
        hits[0]['checked']=ts
        applied.add(i)
print('checked updated:', len(applied))

# live entries: remove started (12/8 19:00) broadcasts
drop={'lv-20261208-122','lv-20261208-105','lv-20261208-116','lv-20261208-117'}
before=len(d['lives'])
d['lives']=[x for x in d['lives'] if x['id'] not in drop]
print('lives removed:', before-len(d['lives']))

new_live={
 "id":"lv-20261214-13","date":"2026-12-14","time":"10:00","platform":"네이버 쇼핑라이브",
 "title":"생필품 위크 OPEN! 팸퍼스X네이버 단독 최대 43% 혜택 총집합🎁",
 "tag":"네이버 단독 최대 43% 혜택",
 "note":"팸퍼스 NEW 엔젤브리즈 팬티형 기저귀 5단계 3박스 6팩(432매) 311,400원 → 256,800원(17%) · 무료배송 · 팸퍼스공식몰",
 "url":"https://shoppinglive.naver.com/livebridge/2110634",
 "image":"https://g-selected.pstatic.net/MjAyNjEyMDhfMjU2/MDAxNzk2NzA4NDI1MDA4.mkkl1hfdmLoEuojkn5er4gupFv3bZn28nRHuNVn_Ux8g.JO4N7f0Lq3efrknhQjKo2ff-047AJZQpXhLfF73uiNkg.JPEG/image.jpg?type=w600_q90"
}
assert not any(x['id']==new_live['id'] for x in d['lives'])
ls=d['lives']
idx=None
for i,x in enumerate(ls):
    if (x['date'],x['time'])>(new_live['date'],new_live['time']):
        idx=i; break
if idx is None: ls.append(new_live)
else: ls.insert(idx,new_live)
print('lives total:', len(ls))

d['updatedAt']='2026-12-08T19:12:00+09:00'
ids=[x['id'] for x in d['deals']]
print('deals', len(d['deals']), 'dup ids', [k for k,v in collections.Counter(ids).items() if v>1])
json.dump(d, open(p,'w'), ensure_ascii=False, indent=2)
