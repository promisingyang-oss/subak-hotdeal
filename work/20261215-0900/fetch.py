import json, os, time
from curl_cffi import requests as cr
D=json.load(open('deals.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x['source']!='쿠팡' and x['checked'].startswith('2026-12-15 07:0')]
print('targets',len(ts))
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','29cm.co.kr':'safari184','store.kakao.com':'chrome124','gmarket.co.kr':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
os.makedirs('work/20261215-0900/pages',exist_ok=True)
for x in ts:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    if not k:
        print(x['id'],x['source'],'NO-SESSION',u,flush=True); continue
    if x['source']=='G마켓':
        print(x['id'],x['source'],'BROWSER-NEEDED',u,flush=True); continue
    fn=f"work/20261215-0900/pages/{x['id']}.html"
    try:
        r=sess[k].get(u,timeout=40,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        open(fn,'w').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),flush=True)
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:120],flush=True)
    time.sleep(0.3)
