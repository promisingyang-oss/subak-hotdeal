import re, sys, time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
codes=sys.argv[1:]
for code in codes:
    url="https://item.gmarket.co.kr/Item?goodscode="+code
    done=False
    for im in ("chrome124","chrome110"):
        try:
            r=cr.get(url, impersonate=im, timeout=25, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9","Referer":"https://www.gmarket.co.kr/"})
            print(code, im, r.status_code, len(r.text), flush=True)
            if r.status_code==200 and len(r.text)>20000:
                open('pages/gm_%s.html'%code,'w',encoding='utf-8').write(r.text); done=True; break
        except Exception as e:
            print(code, im, 'ERR', str(e)[:80], flush=True)
        time.sleep(0.7)
    if done: continue
    time.sleep(0.5)
