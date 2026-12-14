import json, os, time
from curl_cffi import requests as cr
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x['source']!='쿠팡' and (x.get('checked') or '').startswith('2026-12-14 22:')]
print('targets',len(ts),flush=True)
imp={'store.ohou.se':'chrome124','musinsa.com':'safari184','29cm.co.kr':'safari184','gmarket.co.kr':'chrome124','store.kakao.com':'chrome124'}
sess={k:cr.Session(impersonate=v) for k,v in imp.items()}
os.makedirs('/workspace/subak-hotdeal/work/20261215-0000/pages',exist_ok=True)
for x in ts:
    u=x['url']
    k=next((k for k in imp if k in u),None)
    if not k:
        print(x['id'],x['source'],'BROWSER-NEEDED',u,flush=True); continue
    fn=f"/workspace/subak-hotdeal/work/20261215-0000/pages/{x['id']}.html"
    if os.path.exists(fn) and os.path.getsize(fn)>20000:
        print(x['id'],x['source'],'CACHED',os.path.getsize(fn),flush=True); continue
    try:
        r=sess[k].get(u,timeout=40,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        open(fn,'w').write(r.text)
        print(x['id'],x['source'],r.status_code,len(r.text),flush=True)
    except Exception as e:
        print(x['id'],x['source'],'ERR',repr(e)[:120],flush=True)
    time.sleep(0.4)
