import json, datetime, shutil, os
P='/workspace/subak-hotdeal/deals.json'
B='/workspace/subak-hotdeal/work/20261215-2200/deals.before.json'
os.makedirs('/workspace/subak-hotdeal/work/20261215-2200', exist_ok=True)
if not os.path.exists(B):
    shutil.copy(P,B)
D=json.load(open(P,encoding='utf-8'))
BEFORE=json.load(open(B,encoding='utf-8'))
STAMP='2026-12-15 22:08'
T='2026-12-15 20:09'
targets=[x for x in D['deals'] if x.get('checked')==T and x['source']!='쿠팡']
assert len(targets)==34, len(targets)

ohou={
 'new-20261205-01':'·12/17(목) 90% 도착 예정',
 'new-20261214-2':'·배송비 3,000원(3만원 이상 무료)·12/17(목) 97%',
 'new-20261205-03':'·무료배송·12/17(목) 96%',
 'new-20261204-02':'·무료배송·12/17(목) 도착 예정',
 'new-20261201-10':'·무료배송·12/17(목) 도착 예정',
 'new-20261201-09':'·무료배송·12/17(목) 도착 예정',
 'new-20261130-12':'·무료배송·12/17(목) 도착 예정',
 'new-20261129-20':'·무료배송·12/17(목) 88%',
 'new-20261129-06':'·배송비 3,000원(3만원 이상 무료)·12/17(목) 99%',
 'new-20261129-05':'·무료배송·12/17(목) 도착 예정',
 'new-20261129-02':'·무료배송(주문제작)·12/17(목) 86%',
 'ohou-new-13':'·무료배송·12/21(월) 92%',
 'ohou-new-12':'·배송비 3,500원 선결제·12/17(목) 99%',
 'ohou-new-07':'·무료배송·12/17(목) 94%',
 'ohou-new-04':'·무료배송·12/17(목) 92%',
 'ohou-new-03':'·무료배송·12/17(목) 80%',
 'new-20261214-3':'·배송비 3,000원(4만원 이상 무료)·12/17(목) 99%',
 'ohou-new-01':'·무료배송·12/17(목) 87%',
 'new-20261214-4':'·무료배송·12/17(목) 99%',
 'meokkaebi-02':'·무료배송·12/18(금) 91%',
 'meokkaebi-01':'·무료배송·12/17(목) 94%',
}
gm={
 'new-20261201-20':'·배송비 3,000원(3만원 이상 무료)·내일(12/16) 출발',
 'new-20261201-19':'·무료배송(CJ택배)',
 'new-20261201-14':'·무료배송(한진택배)·오늘출발 마감(내일 출발)',
 'new-20261201-01':'·무료배송(롯데택배)·오늘출발 마감(내일 출발)·12/17(목) 90%',
 'new-20261129-32':'·무료배송(CJ택배)·오늘출발 마감(내일 출발)·12/17(목) 96%',
 'new-20261129-12':'·12/18(금) 출발 예정·12/21(월)까지 97%',
 'new-20261215-3':'·12/17(목) 도착 예정',
 'gmarket-new-01':'·배송비 3,000원(10만원 이상 무료)·12/18(금)까지 87%',
 'new-20261214-5':'·무료배송(CJ택배)·12/17(목) 출발 예정',
}
kept=[]; missing=[]
for x in targets:
    p,w,d=x['price'],x['was'] or 0,x['disc']
    if x['source']=='오늘의집':
        s=f"오늘의집 판매가 {p:,}원(정가 {w:,}원·{d}%) 유지·품절 아님·판매중"
        e=ohou.get(x['id'],'')
    elif x['source']=='무신사':
        s=f"무신사 {p:,}원(정가 {w:,}원·{d}%) 유지·재고 있음"
        e=''
    elif x['source']=='G마켓':
        s=f"G마켓 {p:,}원(기존가 {w:,}원·{d}%) 유지·판매중"
        e=gm.get(x['id'],'')
    else:
        missing.append(x['id']); continue
    x['sourceNote']=x['sourceNote']+f" · 12/15 {STAMP[11:]} 재확인({s}{e})"
    x['checked']=STAMP
    kept.append(x['id'])
assert not missing, missing
assert len(kept)==34, len(kept)

now=datetime.datetime.now()
D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:%S+09:00')
for k in ('lives','weekend','weekendNote','weekendUpdatedAt','gonggu','gongguNote','gongguUpdatedAt','gongguLinkCheckedAt'):
    assert D[k]==BEFORE[k], k
assert len(D['deals'])==100
ids=[x['id'] for x in D['deals']]; assert len(ids)==len(set(ids))
lids=[l['id'] for l in D['lives']]; assert len(lids)==len(set(lids))
json.dump(D, open(P,'w'), ensure_ascii=False, indent=1)
print('stamped', len(kept), 'updatedAt', D['updatedAt'])
print('lives', len(D['lives']), 'deals', len(D['deals']))
