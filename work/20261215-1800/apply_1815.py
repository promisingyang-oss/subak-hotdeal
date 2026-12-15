import json, copy
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
T='2026-12-15 16:08'
STAMP='2026-12-15 18:15'
targets=[x for x in D['deals'] if x['checked']==T]
assert len(targets)==34, len(targets)

note_by_src={
 '오늘의집':'오늘의집 판매가 {p:,}원(정가 {w:,}원·{d}%) 유지·품절 아님·판매중',
 '무신사':'무신사 {p:,}원(정가 {w:,}원) 유지·주문가능',
 'G마켓':'G마켓 쿠폰가 {p:,}원(기존가 {w:,}원·{d}%) 유지·판매중',
}
extra={
 'new-20261201-14':'·오늘출발 마감(내일 출발)',
 'new-20261129-12':'·12/18(금) 출발 예정',
 'new-20261214-5':'·12/17(목) 출발 예정',
 'new-20261201-20':'·내일(12/16) 출발 예정',
 'new-20261215-1':'·최종 19,470원 유지',
}
replaced=[]
kept=[]
for x in targets:
    if x['id']=='ohou-new-05':
        replaced.append(x)
        continue
    p,w,d=x['price'],x['was'] or 0,x['disc']
    s=note_by_src[x['source']].format(p=p,w=w,d=d)+extra.get(x['id'],'')
    x['sourceNote']=x['sourceNote']+f" · 12/15 18:15 재확인({s})"
    x['checked']=STAMP
    kept.append(x['id'])

# condition fix for today-departure closure
for x in D['deals']:
    if x['id']=='new-20261201-14':
        x['condition']=x['condition'].replace('오늘출발(15시 전)','오늘출발 마감(내일 출발)')

# replace ohou-new-05 (킨도 오슬림 63,000 → 64,600)
idx=[i for i,x in enumerate(D['deals']) if x['id']=='ohou-new-05'][0]
old=D['deals'][idx]
new={
 "id":"new-20261215-2",
 "name":"팸퍼스 2025 베이비드라이 팬티형 기저귀 5단계 36매 X 4팩",
 "brand":"팸퍼스",
 "price":60500,
 "was":83900,
 "disc":27,
 "unitLabel":"1매당",
 "unitValue":420,
 "unitBase":144,
 "unitWord":"매",
 "badges":["무료배송"],
 "condition":"27% 할인 · 무료배송 · 5단계 36매×4팩(144매) · 내일(12/16) 도착보장 · 상품평 615",
 "source":"G마켓",
 "sourceNote":"60,500원(기존가 83,900원·27%·G마켓 추가할인 23,400원) · 무료배송(피앤지 스타배송) · 오늘 밤 12시 전 주문 시 내일(12/16) 도착보장 · 상품평 615·구매 2만+ · 2026-12-15 18:15 G마켓 상품 페이지 확인(판매중·품절 아님)",
 "checked":STAMP,
 "url":"https://item.gmarket.co.kr/Item?goodscode=4160859157",
 "refUrl":"",
 "note":"교체사유: 오늘의집 킨도 오슬림 베베가드 팬츠 4~7단계 1BOX(3팩)가 63,000원 → 64,600원(정가 98,000원, 1,600원 인상)으로 올라 같은 기저귀 카테고리의 G마켓 팸퍼스 특가로 교체.",
 "ages":["infant","toddler"],
 "cat":"기저귀·물티슈",
 "emoji":"🍼",
 "image":"https://gdimg.gmarket.co.kr/4160859157/still/600",
 "addedAt":"2026-12-15T18:15:00+09:00",
}
D['deals'][idx]=new

# lives: add 키클래오 (12/21 10:30) если not present
have={l['id'] for l in D['lives']}
lv={
 "id":"lv-20261221-10","date":"2026-12-21","time":"10:30","platform":"네이버 쇼핑라이브",
 "title":"[산타가 준비한 성장 선물] 키클래오 & 뇌보 크리스마스 특집","tag":"💌라이브 특가+10% 할인 쿠폰",
 "note":"키클래오 HT042 프라임(액상형) 키성장 종합 솔루션 28개입 250,000원 → 208,900원(16%) · 무료배송",
 "url":"https://shoppinglive.naver.com/livebridge/2125634",
 "image":"https://g-selected.pstatic.net/MjAyNjEyMDlfMTcw/MDAxNzk2Nzg0MDIxNjE5.FXWRxHcRUG64AQDYPfS-EU9BjVHahYyw9rU-nDssuykg.tDT7kWXu_wKgWe11isIHljP7TC6bef8du_UuBw4jgtgg.JPEG/image.jpg?type=w600_q90"
}
added_lives=[]
if lv['id'] not in have:
    D['lives'].append(lv); added_lives.append(lv['id'])
D['lives'].sort(key=lambda y:(y['date'],y['time']))

D['updatedAt']='2026-12-15T18:15:00+09:00'
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('kept',len(kept),'replaced',[(r['id'],r['price']) for r in replaced])
print('lives added',added_lives,'total',len(D['lives']),'deals',len(D['deals']))
