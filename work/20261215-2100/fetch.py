import json, time, re, sys
from curl_cffi import requests as cr
D=json.load(open('/workspace/subak-hotdeal/work/20261215-2100/deals.before.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x.get('checked')=='2026-12-15 19:06' and x['source']!='쿠팡']
print('targets',len(ts),flush=True)
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','gmarket.co.kr':'chrome124','29cm.co.kr':'chrome124','store.kakao.com':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
for x in ts:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    if not k:
        print(x['id'],x['source'],'NO-IMP',flush=True); continue
    fn=f"/workspace/subak-hotdeal/work/20261215-2100/pages/{x['id']}.html"
    try:
        r=sess[k].get(u,timeout=45,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        open(fn,'w',encoding='utf-8').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),flush=True)
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:120],flush=True)
    time.sleep(0.4)
