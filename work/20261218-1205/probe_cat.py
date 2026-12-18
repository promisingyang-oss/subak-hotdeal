from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
s=cr.Session(impersonate='chrome124')
for u in ['https://store.ohou.se/categories/27280000','https://store.ohou.se/categories/27000000']:
    try:
        r=s.get(u,timeout=40,headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
        print(u,r.status_code,len(r.text))
        t=r.text
        import re
        ids=re.findall(r'"id":(\d{6,9}),"name":"([^"]{2,60})"',t)[:10]
        print(ids[:10])
        gids=re.findall(r'/goods/(\d{5,8})',t)[:15]
        print('goods',gids[:15])
    except Exception as e:
        print(u,'ERR',str(e)[:100])
