import json, datetime, sys
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
before=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_2200.json',encoding='utf-8'))
T=('2026-12-14 20:06','2026-12-14 20:07','2026-12-14 20:08')
ts=[x for x in D['deals'] if x['source']!='쿠팡' and x['checked'] in T]
assert len(ts)==29, len(ts)
stamp={'오늘의집':'2026-12-14 22:05','G마켓':'2026-12-14 22:09','무신사':'2026-12-14 22:10'}
cnt={}
for x in ts:
    x['checked']=stamp[x['source']]
    cnt[x['source']]=cnt.get(x['source'],0)+1
    x['sourceNote']=x['sourceNote']+f" · 12/14 {x['checked'][11:]} 재확인({x['source']} 가격 유지·재고 있음 → 유지)"
print('stamped',cnt)
# 무신사 베어파우 가격 인하(추가 1,380원 즉시할인)
d2={x['id']:x for x in D['deals']}
x=d2['new-20261203-05']
assert x['source']=='무신사' and x['price']==35700
x['price']=34320; x['disc']=57
x['condition']='무료배송 · 히커리(K2733002SD-K) · 후기 5(5.0) · 12/17(목) 도착 예정 99%'
x['sourceNote']=x['sourceNote']+f" · 12/14 22:10 재확인(무신사 최종 34,320원·정가 79,000원·57%·추가 1,380원 즉시할인 적용·최저가 표기·재고 있음 → **35,700원에서 34,320원으로 인하(-1,380원)**, 도착 12/16→12/17)"
# 도착일 표기 갱신 (G마켓 오늘출발 → 내일출발은 기존 조건과 동일, 무신사 도착일 위에서 반영)
D['updatedAt']='2026-12-14T22:11:00+09:00'
for k in ['weekend','gonggu','weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt']:
    assert D[k]==before[k], k
assert len(D['deals'])==100 and len(D['weekend'])==35 and len(D['gonggu'])==50
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok deals',len(D['deals']),'lives',len(D['lives']))
