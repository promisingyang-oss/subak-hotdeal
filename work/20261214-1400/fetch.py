import json, os, time
from curl_cffi import requests as cr
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=[x for x in D['deals'] if x.get('checked','').startswith('2026-12-14 12:0')]
print('targets',len(targets))
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','29cm.co.kr':'chrome124','gmarket':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
for x in targets:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    if not k:
        print(x['id'],x['source'],'NOSESS'); continue
    fn=f"pages/{x['id']}.html"
    try:
        r=sess[k].get(u,timeout=40,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        open(fn,'w').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),r.url[:60])
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:100])
    time.sleep(0.4)
