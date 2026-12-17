import json, os
p=os.path.join(os.path.dirname(__file__),'..','..','deals.json')
d=json.load(open(p,encoding='utf-8'))
STAMP='2026-12-17 23:11'; SHORT='12/17 23:11'
ohou=json.load(open('verify_ohou.json'))
gm={
 'new-20261217-a19':'G마켓 6,720원 쿠폰가·기존가 25,700원(73%) 유지·구매가능·상품평 2,702(4.6)·무료배송 한진택배·12/19(토) 도착 90%',
 'new-20261217-a20':'G마켓 9,520원·기존가 11,900원(20%) 유지·구매가능·상품평 61(4.5)·배송 3,000원(3만원 이상 무료)·12/22(화) 출발',
 'new-20261217-a21':'G마켓 9,900원·기존가 13,000원(23%) 유지·구매가능·상품평 0·1+1 행사·배송 2,700원 롯데택배·12/18(금) 출발',
 'new-20261217-a22':'G마켓 19,410원 쿠폰가·기존가 29,850원(34%) 유지·구매가능·상품평 0·바이시유 공식 스타배송·12/21(월) 도착 99%',
 'new-20261217-a23':'G마켓 40,500원 쿠폰가·기존가 56,900원(28%) 유지·구매가능·상품평 0·배송 3,000원 롯데택배·12/24(목) 도착 99%',
 'new-20261217-a35':'G마켓 38,900원 쿠폰가·기존가 50,470원(22%) 유지·구매가능·상품평 0·무료배송 CJ택배·12/18(금) 출발',
 'new-20261217-a44':'G마켓 34,850원 쿠폰가(41,000원→10%+5% 쿠폰)·기존가 41,000원(15%) 유지·구매가능·상품평 0·무료배송 CJ택배·12/19(토) 도착 96%',
 'new-20261217-a45':'G마켓 10,630원 쿠폰가(15,900원→판매자 3,100원+10%+7% 쿠폰)·기존가 15,900원(33%) 유지·구매가능·상품평 0·무료배송 한진택배·12/19(토) 도착 87%',
}
upd=0; gm_hit=0
for x in d['deals']:
    if x.get('checked')!='2026-12-17 19:13': continue
    if x['source']=='오늘의집':
        r=ohou[x['id']]
        price=int(r['price']); reg=int(r['reg'])
        disc=round((reg-price)/reg*100) if reg and reg>price else None
        note=f"오늘의집 {price:,}원"
        if reg and reg>price: note+=f"·정가 {reg:,}원({disc}%)"
        note+=" 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)"
        if r.get('rev') not in (None,'0'): note+=f"·리뷰 {r['rev']}"
        assert price==x['price'], (x['id'], price, x['price'])
    else:
        note=gm[x['id']]; gm_hit+=1
    x['sourceNote']=x['sourceNote'].rstrip()+' · '+SHORT+' 재확인('+note+') → 유지'
    x['checked']=STAMP
    upd+=1
print('deals updated',upd,'gm',gm_hit)

new=[{"id":"lv-20261224-62951","date":"2026-12-24","time":"19:00","platform":"카카오 쇼핑라이브",
 "title":"해리포터 X 오설록 론칭 홀리데이 선물 추천 3일특가","tag":"오설록 선물 기획전 · 3일 특가",
 "note":"오설록 · [해리포터x오설록] 해피버스데이 티 세트 & 기숙사 담요/텀블러 택1 · 72,000원 · 무료배송 · 카카오 선물하기 단독",
 "url":"https://shoppinglive.kakao.com/live/62951",
 "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261214120021_53d4a38ce72a45e59bba09c648fcac8c.jpg?type=thumb&opt=R1080x1080"}]
have={l['url'] for l in d['lives']}
for n in new:
    if n['url'] in have: print('skip dup',n['id'])
    else: d['lives'].append(n); print('added',n['id'])
d['lives'].sort(key=lambda l:(l['date'],l['time']))
d['updatedAt']='2026-12-17T23:11:00+09:00'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print('deals',len(d['deals']),Counter(x['checked'] for x in d['deals']))
print('lives',len(d['lives']),Counter(l['date'] for l in d['lives']))
