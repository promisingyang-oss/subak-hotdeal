import json, time
from curl_cffi import requests as cr

D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=[x for x in D['deals'] if x.get('checked')=='2026-12-14 09:06']
fails=['new-20261214-1','new-20261205-04','new-20261201-14','new-20261129-32','new-20261129-12','cm29-07','cm29-06','cm29-02']
imp=['safari184','chrome131','chrome124','chrome110','safari170','chrome99']
for x in targets:
    if x['id'] not in fails: continue
    u=x['url']
    got=False
    for im in imp:
        try:
            r=cr.get(u,impersonate=im,timeout=40,allow_redirects=True,
                     headers={'Accept-Language':'ko-KR,ko;q=0.9'})
            if r.status_code==200 and len(r.text)>20000:
                open(f"pages/{x['id']}.html",'w').write(r.text)
                print(x['id'],im,r.status_code,len(r.text),'OK'); got=True; break
            else:
                print(x['id'],im,r.status_code,len(r.text))
        except Exception as e:
            print(x['id'],im,'ERR',repr(e)[:80])
        time.sleep(0.5)
