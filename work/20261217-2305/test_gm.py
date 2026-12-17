import re
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
url="https://item.gmarket.co.kr/Item?goodscode=221697646"
r=cr.get(url, impersonate="chrome124", timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
print(r.status_code, len(r.text), r.url)
h=r.text
open('pages/test_gm.html','w',encoding='utf-8').write(h)
for k in ['price','salePrice','normalPrice','discountRate']:
    m=re.findall(r'"%s"\s*:\s*([0-9"\']+)'%k,h)[:5]
    print(k,m)
m=re.search(r'<title>(.*?)</title>',h,re.S); print('title',m.group(1)[:100] if m else None)
print('품절' in h, '판매종료' in h)
