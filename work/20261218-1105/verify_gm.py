import re,json,time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
url='https://item.gmarket.co.kr/Item?goodsCode=4885480024'
for prof in ['chrome124','chrome110','safari184','chrome120']:
    try:
        r=cr.get(url, impersonate=prof, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
        h=r.text
        print(prof, r.status_code, len(h))
        if r.status_code==200 and len(h)>20000:
            open('pages/gm-4885480024.html','w',encoding='utf-8').write(h)
            for pat in ['"price":','salePrice','sellingPrice','isSoldOut','soldout','품절','정가']:
                m=[mm.start() for mm in re.finditer(pat,h)][:3]
                print(' pat',pat,m)
            break
    except Exception as e:
        print(prof,'ERR',e)
    time.sleep(1)
