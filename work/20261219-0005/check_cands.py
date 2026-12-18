import re, json, sys, time
from curl_cffi import requests as cr
from urllib.parse import unquote
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
s=cr.Session(impersonate='chrome124')
for gid in sys.argv[1:]:
    url='https://store.ohou.se/goods/'+gid
    try:
        r=s.get(url, timeout=40, headers={'User-Agent':UA,'Accept-Language':'ko-KR,ko;q=0.9'})
    except Exception as e:
        print(gid,'ERR',e); continue
    h=r.text
    open('pages/cand_%s.html'%gid,'w',encoding='utf-8').write(h)
    def g(k):
        m=re.search(r'"%s":\s*"?([^,}"]+)"?'%k,h)
        return m.group(1) if m else None
    ogimg=re.search(r'<meta property="og:image" content="([^"]+)"',h)
    title=re.search(r'<title>(.*?)</title>',h,re.S)
    # free delivery etc
    free = '"freeDelivery":true' in h or '무료배송' in h
    print('==',gid,r.status_code,len(h))
    print(' title:', (title.group(1).strip()[:80] if title else None))
    print(' price:',g('sellingPrice'),'reg:',g('regularPrice'),'sold:',g('isSoldOut'),'buy:',g('isBuyable'),'rev:',g('reviewCount'),'rate:',g('reviewScore'))
    print(' og:image:', ogimg.group(1)[:120] if ogimg else None)
    time.sleep(0.5)
