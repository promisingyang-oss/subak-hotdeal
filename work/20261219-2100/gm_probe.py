from curl_cffi import requests as cr
import json,re
d=json.load(open('/workspace/subak-hotdeal/deals.json'))
ids=['new-20261218-2','new-20261218-3','new-20261217-a19','new-20261217-a21','new-20261217-a22','new-20261217-a23','new-20261217-a44']
tgt={x['id']:x for x in d['deals'] if x['id'] in ids}
for i in ids:
    x=tgt[i]
    for im in ('chrome124','safari184'):
        try:
            r=cr.get(x['url'], impersonate=im, timeout=30, headers={'Accept-Language':'ko-KR,ko;q=0.9'})
            print(i,im,r.status_code,len(r.text),flush=True)
            if r.status_code==200 and len(r.text)>50000:
                open('pages/%s.html'%i,'w',encoding='utf-8').write(r.text)
                break
        except Exception as e:
            print(i,im,'ERR',str(e)[:100],flush=True)
