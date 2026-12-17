import re, sys
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261218-0005"
code=sys.argv[1] if len(sys.argv)>1 else '399093558'
url="https://item.gmarket.co.kr/Item?goodscode="+code
r=cr.get(url, impersonate="chrome124", timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
print(r.status_code, len(r.text), r.url)
h=r.text
open(W+'/pages/gm_%s.html'%code,'w',encoding='utf-8').write(h)
for k in ['price','salePrice','normalPrice','discountRate','Price']:
    m=re.findall(r'"%s"\s*:\s*([0-9"\']+)'%k,h)[:6]
    print(k,m)
m=re.search(r'<title>(.*?)</title>',h,re.S); print('title',m.group(1)[:120] if m else None)
for mm in list(re.finditer(r'([0-9,]{4,})\s*원', h))[:12]:
    print('won:', mm.group(0), re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h[max(0,mm.start()-60):mm.start()+20]))[-70:])
print('품절' in h, '판매종료' in h, '판매중지' in h)
