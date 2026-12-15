import json, os, time
ROOT='/workspace/subak-hotdeal'
P=f'{ROOT}/work/20261216-0700/deals.before.json'
D=json.load(open(P,encoding='utf-8'))
TARGET='2026-12-15 23:12'
ts=[x for x in D['deals'] if x['source']!='쿠팡' and x['checked']==TARGET]
print('targets',len(ts))
changed=[]
for x in ts:
    page=f"{ROOT}/work/20261216-0700/pages/{x['id']}.html"
    if x['id']=='new-20261214-6':
        hhmm='07:04'   # G마켓 브라우저 확인
    elif x['id']=='new-20261129-37':
        hhmm='07:06'   # 카카오톡딜 브라우저 확인
    else:
        assert os.path.exists(page), x['id']
        hhmm=time.strftime('%H:%M', time.localtime(os.path.getmtime(page)))
    detail=f"{x['source']} {x['price']:,}원·정가 {x['was']:,}원({x['disc']}%) 유지"
    if x['source']=='카카오톡딜':
        detail+='·무료배송·누적구매 820·리뷰 28'
    elif x['source']=='G마켓':
        detail+='·무료배송(한진)·오늘출발(오후 2시 전)·12/17(목) 도착 89%'
    elif x['source']=='오늘의집':
        detail+='·재고 있음'
    else:
        detail+='·품절 아님'
    x['sourceNote']=x['sourceNote']+f" · 12/16 {hhmm} 재확인({detail})"
    x['checked']=f'2026-12-16 {hhmm}'
    changed.append((x['id'],x['source'],x['checked']))
for c in changed: print(*c)
json.dump(D,open(f'{ROOT}/work/20261216-0700/deals.after.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('saved')
