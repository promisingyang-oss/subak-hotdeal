import re, sys
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261218-0700"
code=sys.argv[1]
url="https://item.gmarket.co.kr/Item?goodscode="+code
for im in ("chrome124","chrome110","safari184"):
    try:
        r=cr.get(url, impersonate=im, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
        print(im, r.status_code, len(r.text), r.url)
        if r.status_code==200 and len(r.text)>20000:
            h=r.text
            open(W+'/pages/gm_%s.html'%code,'w',encoding='utf-8').write(h)
            m=re.search(r'<title>(.*?)</title>',h,re.S); print('title',m.group(1)[:100] if m else None)
            for k in ['price','salePrice','normalPrice','discountRate']:
                print(k, re.findall(r'"%s"\s*:\s*([0-9"\']+)'%k,h)[:6])
            for mm in list(re.finditer(r'([0-9,]{4,})\s*원', h))[:15]:
                ctx=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h[max(0,mm.start()-70):mm.start()+20]))
                print('won:', mm.group(0), '|', ctx[-80:])
            print('품절:', '품절' in h, '판매종료:', '판매종료' in h, '판매중지:', '판매중지' in h, '구매하기:', '구매하기' in h)
            break
    except Exception as e:
        print(im,'ERR',e)
