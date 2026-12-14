import json, re
P='deals.json'
D=json.load(open(P,encoding='utf-8'))
CHK='2026-12-15 08:07'
TS='12/15 08:07'
by={x['id']:x for x in D['deals']}

targets=[x for x in D['deals'] if x['source']!='쿠팡' and x['checked'].startswith('2026-12-15 00:0')]
gm_extra=['new-20261205-04','new-20261201-14','new-20261129-32','new-20261129-12','new-20261214-5']
gm_notes={
 'new-20261205-04':'G마켓 20,720원(기존가 79,900원·74%) 유지·무료배송(한진)·내일 12/16 출발 예정·품절 아님',
 'new-20261201-14':'G마켓 21,200원 쿠폰가(기존가 26,500원·20%) 유지·무료배송(한진)·오늘출발(오후 3시 전)·12/16(수) 80%',
 'new-20261129-32':'G마켓 12,760원 쿠폰가(기존가 14,500원·12%) 유지·무료배송(CJ)·오늘출발(오전 11시 전)',
 'new-20261129-12':'G마켓 11,990원 할인가(기존가 14,100원·14%) 유지·무료배송(CJ)·12/18(금) 출발 예정',
 'new-20261214-5':'G마켓 10,950원 쿠폰가(기존가 11,900원·7%) 유지·무료배송(CJ)·12/17(목) 출발 예정',
 'new-20261201-20':'G마켓 14,080원(기존가 17,600원·20%) 유지·배송비 3,000원(3만원↑ 무료)·내일 12/16 출발 예정',
 'new-20261201-19':'G마켓 24,510원 쿠폰가(기존가 25,800원·5%) 유지·무료배송(CJ)',
 'new-20261201-01':'G마켓 17,820원 쿠폰가(기존가 20,900원·14%) 유지·무료배송(롯데)·오늘출발(오후 12시 전)·12/16(수) 90%',
 'gmarket-new-01':'G마켓 16,630원(기존가 28,180원·40%) 유지·배송비 3,000원(10만원↑ 무료)·오늘출발(오후 12시 전)·12/16(수) 90%',
}
cond_upd={
 'new-20261205-04':'쿠폰가 · 무료배송(한진) · 내일(12/16) 출발 예정 · 12/17(목)까지 93%',
 'new-20261201-20':'배송비 3,000원(30,000원↑ 무료) · 세라믹 이유식 가위 · 내일(12/16) 출발 예정',
 'new-20261201-14':'쿠폰가 · 무료배송(한진) · 오늘출발(15시 전) · 12/16(수)까지 80%',
 'new-20261129-12':'11,990원 · 무료배송(CJ) · 5kg · 12/18(금) 출발 예정 · 12/21(월)까지 97% · 제주/도서 99,000원',
 'new-20261214-5':'쿠폰가 7% 할인 · 무료배송(CJ택배) · 2kg · 12/17(목) 출발 예정 · 12/18(금)까지 87%',
 'new-20261129-32':'쿠폰가 · 무료배송(CJ) · 1.4kg × 2봉 · 오늘출발(11시 전) · 12/16(수)까지 96%',
 'gmarket-new-01':'16,630원 · 배송비 3,000원(100,000원 이상 무료) · 오늘출발(12시 전) · 12/16(수)까지 90%',
}
n=0
done=set()
for x in targets:
    if x['source']=='G마켓':
        note=gm_notes[x['id']]
    elif x['source']=='무신사':
        note=f"무신사 최종 {x['price']:,}원(정가 {x['was']:,}원) 유지·재고 있음 → 유지"
    else:
        note=f"오늘의집 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중(InStock) → 유지"
    if x['id'] in cond_upd: x['condition']=cond_upd[x['id']]
    x['sourceNote']=x['sourceNote']+f" · {TS} 재확인({note})"
    x['checked']=CHK; n+=1; done.add(x['id'])

for i in gm_extra:
    x=by[i]
    if i in done: continue
    if i in cond_upd: x['condition']=cond_upd[i]
    x['sourceNote']=x['sourceNote']+f" · {TS} 재확인({gm_notes[i]} → 유지)"
    x['checked']=CHK; n+=1; done.add(i)

D['updatedAt']='2026-12-15T08:07:00+09:00'
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('updated',n)
import collections
print(collections.Counter(x['checked'][:16] for x in D['deals']))
print('deals',len(D['deals']),'lives',len(D['lives']),'weekend',len(D['weekend']),'gonggu',len(D['gonggu']))
