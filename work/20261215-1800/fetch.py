import json, time
from curl_cffi import requests as cr
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
T=('2026-12-15 16:08',)
ts=[x for x in D['deals'] if x['checked'] in T]
print('targets',len(ts))
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','gmarket.co.kr':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
for x in ts:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    if not k:
        print(x['id'],x['source'],'NO-IMPRESSION'); continue
    fn=f"pages/{x['id']}.html"
    try:
        r=sess[k].get(u,timeout=40,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        open(fn,'w').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),flush=True)
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:120],flush=True)
    time.sleep(0.4)
