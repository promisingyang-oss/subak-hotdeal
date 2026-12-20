import re, json, time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261220-1200"
d=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=set(json.load(open(W+'/targets.json')))
sel=[x for x in d['deals'] if x['id'] in targets and x['source']=='G마켓']
print('gm targets',len(sel),flush=True)
for x in sel:
    code=re.search(r'goodscode=(\d+)',x['url'],re.I).group(1)
    url='https://item.gmarket.co.kr/Item?goodscode='+code
    done=False
    for prof in ['chrome124','chrome110','safari184']:
        try:
            r=cr.get(url, impersonate=prof, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
            ok = r.status_code==200 and len(r.text)>20000
            print(x['id'],code,prof,r.status_code,len(r.text),'OK' if ok else '',flush=True)
            if ok:
                open(W+'/pages/gm-%s.html'%code,'w',encoding='utf-8').write(r.text)
                done=True
                break
        except Exception as e:
            print(x['id'],code,prof,'ERR',str(e)[:100],flush=True)
        time.sleep(1)
    if not done:
        print(x['id'],code,'ALLFAIL',flush=True)
