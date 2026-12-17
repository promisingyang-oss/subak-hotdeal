import json, datetime
KST=datetime.timezone(datetime.timedelta(hours=9))
NOW=datetime.datetime.now(KST)
STAMP=NOW.strftime('%Y-%m-%d %H:%M')
ISO=NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
P='/workspace/subak-hotdeal/deals.json'
d=json.load(open(P,encoding='utf-8'))

COND={
 'new-20261217-a19':'25,700 → 6,720원(쿠폰가·73%) · 무료배송(한진) · 오늘출발(14시 전) · 12/19(토) 도착 90% · 상품평 2,702 · 구매 6만+',
 'new-20261217-a21':'13,000 → 9,900원(23%) · 1+1 행사(1개 사면 1개 더) · 배송비 2,700원 · 12/21(월) 출발 예정',
 'new-20261217-a23':'56,900 → 40,500원(쿠폰가·28%) · 배송비 3,000원(롯데택배) · 12/26(토) 도착 99%',
 'new-20261217-a29':'46,200 → 27,300원(40%) · 배송비 3,500원(3만원 이상 무료) · 12/22(화) 이내 도착 99% · 이유식보관용기 순위 12위 · 리뷰 5',
 'new-20261217-a30':'24,000 → 12,800원(46%) · 배송비 3,000원(5만원 이상 무료) · 12:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 83% · 젖병세척용품 17위 · 리뷰 22',
 'new-20261217-a31':'35,000 → 14,900원(57%) · 무료배송(제주/도서 3,000원) · 15:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착',
 'new-20261217-a32':'16,000 → 11,000원(31%) · 무료배송 · 15:00까지 결제 시 오늘 출발 · 12/22(화) 이내 도착 99% · 저장팩·수유패드 순위 1위',
 'new-20261217-a33':'25,800 → 15,450원(40%) · 무료배송 · 12:00까지 결제 시 오늘 출발 · 12/22(화) 이내 도착 81% · 이유식조리기 2위 · 리뷰 184',
 'new-20261217-a34':'15,000 → 9,900원(34%) · 배송비 3,000원(1만원 이상 무료) · 14:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 · 리뷰 8',
 'new-20261217-a35':'50,470 → 38,900원(쿠폰가·22%) · 무료배송(CJ) · 12/21(월) 출발 예정 · 12/22(화) 도착 96% · 유한킴벌리 직영',
 'new-20261217-a38':'14,900 → 10,900원(26%) · 무료배송(제주/도서 8,000원) · 12/21(월) 이내 도착 · 리뷰 2',
 'new-20261217-a39':'47,900 → 42,000원(12%) · 무료배송 · 20:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 85% · 물티슈 순위 6위 · 리뷰 15,996',
 'new-20261217-a40':'76,000 → 43,900원(42%) · 무료배송(제주/도서 3,000원) · 12:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착',
 'new-20261217-a42':'49,900 → 37,900원(24%) · 무료배송(제주/도서 5,000원) · 12/21(월) 이내 도착',
 'new-20261217-a43':'44,900 → 36,900원(17%) · 무료배송(제주/도서 5,000원) · 12/21(월) 이내 도착',
 'new-20261216-1':'56% 할인 · 무료배송 · 100매 10팩(1,000매) · 1매당 12원 · 리뷰 24,156(4.8) · 12:00까지 결제 시 오늘 출발 · 12/22(화) 이내 90%',
 'new-20261215-2':'55% 할인 · 무료배송 · 30매×6팩(180매) · 12:00까지 결제 시 오늘 출발 · 12/21(월) 이내 도착 · 리뷰 49(4.9)',
 'new-20261217-a44':'41,000 → 34,850원(쿠폰가·15%) · 무료배송(CJ) · 오늘출발(12시 전) · 12/19(토) 도착 96%',
 'new-20261217-a45':'15,900 → 10,630원(쿠폰가·33%) · 무료배송(한진) · 오늘출발(12시 전) · 12/19(토) 도착 87% · 제주/도서 3,000원',
}
OHOU_NOTE='{stamp} 재확인(오늘의집 {price:,}원·정가 {was:,}원({disc}%) 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)) → 유지'
GM_NOTE='{stamp} 재확인(G마켓 기존가 {was:,}원·할인률 {disc}%·쿠폰가 {price:,}원 유지) → 유지'

targets=[x for x in d['deals'] if x.get('checked')=='2026-12-17 23:11']
assert len(targets)==25, len(targets)
kept=0; replaced=None
for x in targets:
    if x['id']=='new-20261217-a20':
        replaced={'id':x['id'],'name':x['name'],'price':x['price'],'was':x.get('was')}
        d['deals'].remove(x); continue
    if x['id'] in COND: x['condition']=COND[x['id']]
    if x['source']=='오늘의집':
        add=OHOU_NOTE.format(stamp=STAMP, price=x['price'], was=x.get('was') or 0, disc=x.get('disc') or 0)
    else:
        add=GM_NOTE.format(stamp=STAMP, price=x['price'], was=x.get('was') or 0, disc=x.get('disc') or 0)
    x['sourceNote']=(x.get('sourceNote','')+' · '+add).strip(' ·')
    x['checked']=STAMP
    kept+=1

new={
 "id":"new-20261218-1",
 "name":"아동 거실 슬리퍼 어린이 층간소음 실내화 키즈 초등 학생 거실화 유아 여아 남아 유치원",
 "brand":"THE살림앤코",
 "price":17900,
 "was":26900,
 "disc":33,
 "unitLabel":"",
 "unitValue":None,
 "unitBase":None,
 "unitWord":"",
 "badges":["무료배송"],
 "condition":"26,900 → 17,900원(33%) · 무료배송 · 16:30까지 결제 시 오늘 출발 · 12/22(화) 이내 도착 94% · 리뷰 32(4.8)",
 "source":"오늘의집",
 "sourceNote":f"{STAMP} 오늘의집 상품 페이지 확인 · 정가 26,900원 → 17,900원(33%) · 무료배송 · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 평점 4.8·리뷰 32 · 사용연령 36개월 이상 · 교체 사유: 같은 키즈 카테고리의 폴햄키즈 핫스킨 발열내의 세트(new-20261217-a20)가 G마켓 SOLD OUT으로 내려 대체 등록",
 "checked":STAMP,
 "url":"https://store.ohou.se/goods/4108341",
 "refUrl":"",
 "note":"층간소음 줄이는 아동 실내화(36개월 이상). 평점 4.8·리뷰 32, 무료배송.",
 "ages":["toddler","kids"],
 "cat":"키즈",
 "emoji":"🥿",
 "image":"https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/openapi/20657910/1780986783684.jpg?w=1200",
 "addedAt":ISO,
}
d['deals'].insert(0,new)
d['deals'].sort(key=lambda x: x['addedAt'], reverse=True)
d['updatedAt']=ISO
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('kept',kept,'replaced',replaced,'total',len(d['deals']),'updatedAt',d['updatedAt'])
