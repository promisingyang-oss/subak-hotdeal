import json
P='deals.json'
D=json.load(open(P,encoding='utf-8'))
TS='2026-12-15 09:15'
n=0
for x in D['deals']:
    if x['source']=='쿠팡': continue
    if not x['checked'].startswith('2026-12-15 07:0'): continue
    was=x['was']; disc=x['disc']
    price=x['price']
    pw=f"{was:,}" if was else "정가 미상"
    dsc=f"{disc}%" if disc is not None else "-"
    x['sourceNote']=x['sourceNote']+f" · 12/15 09:15 재확인({x['source']} {price:,}원·정가 {pw}원({dsc}) 유지·품절 아님)"
    x['checked']=TS
    n+=1
print('deals updated',n)
# G마켓 배송 문구 갱신
for x in D['deals']:
    if x['id']=='new-20261214-6':
        x['condition']="74% 할인 · 무료배송(한진) · 잠옷/실내복 모음 · 오늘출발(오후 2시 전) · 내일 12/16(수) 도착 89%"
        print('cond ->',x['condition'])
# 라이브: 이미 시작한 방송 제거
drop={'lv-20261215-119','lv-20261215-9','lv-20261215-120'}
before=len(D['lives'])
D['lives']=[l for l in D['lives'] if l['id'] not in drop]
print('lives',before,'->',len(D['lives']))
D['updatedAt']='2026-12-15T09:15:00+09:00'
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('deals',len(D['deals']),'lives',len(D['lives']),'weekend',len(D['weekend']),'gonggu',len(D['gonggu']))
ids=[x['id'] for x in D['deals']]
print('dup', len(ids)-len(set(ids)))
from collections import Counter
print(sorted(Counter(x['sourceNote'].count('재확인') for x in D['deals']).items())[:3])
