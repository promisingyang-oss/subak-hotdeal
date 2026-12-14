import json, shutil
from collections import Counter

SRC='deals.json'
shutil.copy(SRC,'work/deals.before.1214_0906.json')
d=json.load(open(SRC,encoding='utf-8'))
TS='2026-12-14 09:06'
OLD='2026-12-14 07:10'

notes={
 'new-20261214-1':'무신사 최종 29,910원(정가 60,000원·50%) 유지·재고 있음',
 'new-20261209-2':'오늘의집 20,160원(25,000원) 유지·판매중',
 'new-20261208-6':'오늘의집 18,500원(25,900원) 유지·판매중·12/16(수) 90%',
 'new-20261208-5':'오늘의집 25,900원(45,900원) 유지·판매중·12/16(수) 94%',
 'new-20261208-4':'무신사 최종 21,330원(정가 40,000원·47%) 유지·재고 있음',
 'new-20261208-1':'오늘의집 59,800원(82,000원) 유지·판매중·12/16(수) 93%',
 'new-20261207-1':'오늘의집 53,900원(69,000원) 유지·판매중·12/16(수) 91%',
 'new-20261206-01':'오늘의집 12,300원(49,900원) 유지·판매중·12/17(목) 82%',
 'new-20261205-04':'G마켓 20,720원 쿠폰가(74%, 79,900원) 유지·무료배송·12/16(수) 93%',
 'new-20261204-01':'오늘의집 67,500원(89,700원) 유지·판매중·12/16(수) 90%',
 'new-20261203-07':'무신사 최종 63,000원(정가 115,000원·45%) 유지·재고 있음',
 'new-20261203-01':'오늘의집 13,500원(29,900원) 유지·판매중·12/16(수) 93%',
 'new-20261201-14':'G마켓 21,200원 쿠폰가(20%, 26,500원) 유지·무료배송·12/17(목) 96%',
 'new-20261201-07':'무신사 최종 12,900원(정가 21,000원·39%) 유지·재고 있음',
 'new-20261201-08':'무신사 최종 12,900원(정가 21,000원·39%) 유지·재고 있음',
 'new-20261130-11':'오늘의집 28,900원(42,900원) 유지·판매중',
 'new-20261129-37':'카카오톡딜 28,500원~(13%, 33,000원) 유지·무료배송',
 'new-20261129-32':'G마켓 12,760원 쿠폰가(12%, 14,500원) 유지·오늘출발',
 'new-20261129-30':'오늘의집 43,500원(68,000원) 유지·판매중·12/16(수) 95%',
 'new-20261129-29':'오늘의집 11,900원(19,900원) 유지·판매중·12/16(수) 84%',
 'new-20261129-25':'무신사 최종 120,340원(정가 239,000원·50%) 유지·재고 있음',
 'new-20261129-19':'오늘의집 24,900원(49,000원) 유지·판매중·12/16(수) 95%',
 'new-20261129-18':'오늘의집 82,000원(109,000원) 유지·판매중·12/16(수) 93%',
 'new-20261129-12':'G마켓 12,920원 할인가(15%, 15,200원) 유지·12/17(목) 출발',
 'ohou-new-10':'오늘의집 13,230원(23,900원) 유지·판매중·12/16(수) 93%',
 'ohou-new-09':'오늘의집 17,000원(28,000원) 유지·판매중·12/16(수) 88%',
 'ohou-new-06':'오늘의집 11,800원(12,800원) 유지·판매중·12/17(목) 99%',
 'cm29-07':'29CM 42,900원(16%, 50,900원) 유지·구매 가능',
 'cm29-06':'29CM 19,800원(17%, 23,900원) 유지·구매 가능',
 'cm29-02':'29CM 26,900원(18%, 32,900원) 유지·구매 가능',
 'meokkaebi-06':'오늘의집 17,900원(22,200원) 유지·판매중',
 'meokkaebi-05':'오늘의집 19,900원(43,800원) 유지·판매중·12/17(목) 99%',
 'meokkaebi-03':'오늘의집 17,900원(25,700원) 유지·판매중',
}
hit=0; miss=set()
for x in d['deals']:
    if x['checked']==OLD:
        if x['id'] in notes:
            x['sourceNote']=x['sourceNote']+' · 12/14 09:06 재확인('+notes.pop(x['id'])+' → 유지)'
            x['checked']=TS; hit+=1
        else:
            miss.add(x['id'])
print('checked updated:',hit,'notes left:',len(notes),'missing ids:',miss)

# 라이브: 이미 시작한 08:30 방송 제거
before=len(d['lives'])
d['lives']=[l for l in d['lives'] if l['id']!='lv-20261214-083']
print('lives removed:',before-len(d['lives']))

new_lives=[{
 "id":"lv-20261214-1900","date":"2026-12-14","time":"19:00","platform":"카카오 쇼핑라이브",
 "title":"[~64%+증정] 비피젠 100% 비피더스유산균","tag":"1만원 이벤트 + 14% 추가할인",
 "note":"비피젠 · 퓨어 비피더스 프리미엄 30캡슐(키즈 프리바이오틱스 등) 모음전 · 혜택가 공개 예정 (12/14 09:06 캘린더 확인)",
 "url":"https://shoppinglive.kakao.com/live/62473",
 "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261127I00553_485c6eee36d340488e2e870b88b7007d.png?type=thumb&opt=R1080x1080"}]
new_lives[0]['image']="https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261127100553_485c6eee36d340488e2e870b88b7007d.png?type=thumb&opt=R1080x1080"
have={l['id'] for l in d['lives']}
key={(l['date'],l['time'],l['title']) for l in d['lives']}
added=0
for nl in new_lives:
    if nl['id'] in have or (nl['date'],nl['time'],nl['title']) in key: print('skip dup',nl['id']); continue
    d['lives'].append(nl); added+=1
d['lives'].sort(key=lambda l:(l['date'],l['time'],l['platform']))
print('lives added:',added,'total',len(d['lives']))

d['updatedAt']='2026-12-14T09:06:00+09:00'
json.dump(d,open(SRC,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('deals',len(d['deals']),'lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
print(Counter(x.get('checked') for x in d['deals']))
print(Counter(x['date'] for x in d['lives']))
