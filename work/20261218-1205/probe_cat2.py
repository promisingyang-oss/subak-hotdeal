from curl_cffi import requests as cr
import re
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
s=cr.Session(impersonate='chrome124')
urls=[
 'https://ohou.se/store?category_id=27280000',
 'https://store.ohou.se/category?category_id=27280000',
 'https://store.ohou.se/categories/27280000/best',
 'https://ohou.se/categories/27280000',
]
for u in urls:
    try:
        r=s.get(u,timeout=30,headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"},allow_redirects=True)
        t=r.text
        print(u,'->',r.url,r.status_code,len(t),'goods',len(re.findall(r'/goods/(\d{5,8})',t)))
    except Exception as e:
        print(u,'ERR',str(e)[:90])
