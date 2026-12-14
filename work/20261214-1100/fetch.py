import json, os, re
from curl_cffi import requests as cr

D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=[x for x in D['deals'] if x.get('checked')=='2026-12-14 09:06']
print('targets',len(targets))
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','29cm.co.kr':'chrome124','gmarket':'chrome124','kakao':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
for x in targets:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    fn=f"pages/{x['id']}.html"
    try:
        r=sess[k].get(u,timeout=40,allow_redirects=True)
        open(fn,'w').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),r.url[:70])
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:120])
