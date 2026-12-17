import json,os
from datetime import datetime,timedelta,timezone
KST=timezone(timedelta(hours=9)); now=datetime.now(KST)
stamp=now.strftime('%Y-%m-%d %H:%M'); short=now.strftime('%m/%d %H:%M')
p=os.path.join(os.path.dirname(__file__),'..','..','deals.json')
d=json.load(open(p,encoding='utf-8'))
n=0
for x in d['deals']:
    if x['url']=='https://item.gmarket.co.kr/Item?goodsCode=4885480024':
        x['sourceNote']=x['sourceNote'].rstrip()+' · '+short+' 재확인(G마켓 20,400원 쿠폰가·기존가 27,900원(26%) 유지·무료배송(CJ)·12/21(월) 출발·12/22 도착 99%·상품평 0) → 유지'
        x['checked']=stamp; n+=1
print('fixed',n)
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
