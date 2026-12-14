import json
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
before=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_2000.json',encoding='utf-8'))
T=('2026-12-14 18:04','2026-12-14 18:05','2026-12-14 18:06')
ts=[x for x in D['deals'] if x['checked'] in T]
assert len(ts)==29, len(ts)
stamp={'오늘의집':'2026-12-14 20:06','G마켓':'2026-12-14 20:07','무신사':'2026-12-14 20:08'}
for x in ts:
    x['checked']=stamp[x['source']]
    assert x['price']>0
# lives: remove 20:00 몰텍스 (started)
removed=[x for x in D['lives'] if x['id']=='lv-20261214-7']
assert len(removed)==1
D['lives']=[x for x in D['lives'] if x['id']!='lv-20261214-7']
D['updatedAt']='2026-12-14T20:10:00+09:00'
# preserve checks
for k in ['weekend','gonggu','weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt']:
    assert D[k]==before[k], k
assert len(D['deals'])==100 and len(D['weekend'])==35 and len(D['gonggu'])==50
print('deals',len(D['deals']),'lives',len(D['lives']),'removed',removed[0]['title'])
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('written')
