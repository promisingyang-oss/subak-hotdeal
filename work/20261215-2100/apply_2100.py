import json, datetime
P='/workspace/subak-hotdeal/deals.json'
B='/workspace/subak-hotdeal/work/20261215-2100/deals.before.json'
D=json.load(open(P,encoding='utf-8'))
BEFORE=json.load(open(B,encoding='utf-8'))
now=datetime.datetime.now()
STAMP=now.strftime('%Y-%m-%d %H:%M')
T='2026-12-15 19:06'
targets=[x for x in D['deals'] if x.get('checked')==T and x['source']!='쿠팡']
assert len(targets)==28, len(targets)

ohou_arr={
 'new-20261208-6':'12/17(목) 90%','new-20261208-5':'12/17(목) 94%','new-20261208-1':'12/17(목) 93%',
 'new-20261207-1':'12/17(목) 91%','new-20261204-01':'12/17(목) 90%','new-20261203-01':'12/17(목) 93%',
 'new-20261129-29':'12/17(목) 84%','new-20261129-19':'12/17(목) 95%','new-20261129-18':'12/17(목) 93%',
 'ohou-new-10':'12/17(목) 93%','ohou-new-09':'12/17(목) 88%','ohou-new-06':'12/18(금) 99%',
 'meokkaebi-05':'12/18(금) 99%',
}
cm_extra={'cm29-02':'·리뷰 20·예약배송 12/18 이내','cm29-06':'·리뷰 226·예약배송 12/23 이내','cm29-07':'·리뷰 15·예약배송 12/23 이내'}
kept=[]; missing=[]
for x in targets:
    p,w,d=x['price'],x['was'] or 0,x['disc']
    if x['source']=='오늘의집':
        s=f"오늘의집 판매가 {p:,}원(정가 {w:,}원·{d}%) 유지·품절 아님·판매중"
        e=f"·{ohou_arr[x['id']]} 도착 예정" if x['id'] in ohou_arr else ''
    elif x['source']=='무신사':
        s=f"무신사 {p:,}원(정가 {w:,}원·{d}%) 유지·재고 있음"
        e=''
    elif x['source']=='29CM':
        s=f"29CM {p:,}원(정가 {w:,}원·{d}%) 유지·재고 있음"
        e=cm_extra.get(x['id'],'')
    elif x['source']=='G마켓':
        s=f"G마켓 쿠폰가 {p:,}원(기존가 {w:,}원·{d}%) 유지·판매중"
        e='·무료배송(한진)·오늘출발 마감(내일 출발)·12/17(목) 89%'
    elif x['source']=='카카오톡딜':
        s=f"카카오톡딜 {p:,}원(정가 {w:,}원·{d}%) 유지·판매중·누적구매 819·리뷰 28"
        e=''
    else:
        missing.append(x['id']); continue
    x['sourceNote']=x['sourceNote']+f" · 12/15 {STAMP[11:]} 재확인({s}{e})"
    x['checked']=STAMP
    kept.append(x['id'])
assert not missing, missing

# ── lives: 21:00 기준 이미 시작한 방송 제거
REMOVE={'lv-20261215-117','lv-20261215-312','lv-20261215-310'}
removed=[]
D['lives']=[l for l in D['lives'] if not (l['id'] in REMOVE and (removed.append((l['id'],l['time'],l['title'])) or True))]
D['lives'].sort(key=lambda y:(y['date'],y['time']))

D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:%S+09:00')
for k in ('weekend','weekendNote','weekendUpdatedAt','gonggu','gongguNote','gongguUpdatedAt','gongguLinkCheckedAt'):
    assert D[k]==BEFORE[k], k
assert len(D['deals'])==100
ids=[x['id'] for x in D['deals']]; assert len(ids)==len(set(ids))
lids=[l['id'] for l in D['lives']]; assert len(lids)==len(set(lids))
tri=[(l['date'],l['time'],l['title']) for l in D['lives']]; assert len(tri)==len(set(tri))
future=[l for l in D['lives'] if (l['date'],l['time'])<('2026-12-15','21:12')]
assert not future, future
json.dump(D, open(P,'w'), ensure_ascii=False, indent=1)
print('stamp',STAMP,'kept',len(kept),'removed',removed,'lives',len(D['lives']),'updatedAt',D['updatedAt'])
