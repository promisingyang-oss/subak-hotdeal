import re, json, sys, time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
s=cr.Session(impersonate='chrome124')
for cid in sys.argv[1:]:
    u='https://store.ohou.se/ranks?category_id='+cid
    r=s.get(u, timeout=40, headers={'User-Agent':UA,'Accept-Language':'ko-KR,ko;q=0.9'})
    print(cid, r.status_code, len(r.text), flush=True)
    open('pages/ranks_%s.html'%cid,'w',encoding='utf-8').write(r.text)
    time.sleep(0.5)
