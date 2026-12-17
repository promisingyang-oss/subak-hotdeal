import json, re, sys
from curl_cffi import requests
d=json.load(open('../../deals.json'))
ids=[l.strip() for l in open('ids.txt') if l.strip()]
HDR={'Accept-Language':'ko-KR,ko;q=0.9'}
s=requests.Session(impersonate='chrome124')
out={}
for gid in ids:
    url=f'https://store.ohou.se/goods/{gid}'
    try:
        r=s.get(url, headers=HDR, timeout=30)
    except Exception as e:
        print(gid,'ERR',e); continue
    h=r.text
    def g(k):
        m=re.search(r'"%s":\s*("?[^,}"]+"?)'%k,h)
        return m.group(1).strip('"') if m else None
    name=re.search(r'"name":"([^"]{0,80})"',h)
    print(gid, r.status_code, len(h), '| price', g('sellingPrice'), 'reg', g('regularPrice'), 'soldout', g('isSoldOut'), 'buy', g('isBuyable'), '| disc', g('discountRate'), '| rev', g('reviewCount'), '|', (name.group(1)[:40] if name else ''), flush=True)
