import json, re
from curl_cffi import requests
d=json.load(open('../../deals.json'))
sel=[x for x in d['deals'] if x['checked']=='2026-12-17 18:09']
HDR={'Accept-Language':'ko-KR,ko;q=0.9'}
s=requests.Session(impersonate='chrome124')
res={}
for x in sel:
    gid=x['url'].split('/goods/')[1]
    url='https://store.ohou.se/goods/'+gid
    try:
        r=s.get(url, headers=HDR, timeout=30)
    except Exception as e:
        print(x['id'],gid,'ERR',e,flush=True); continue
    h=r.text
    def g(k):
        m=re.search(r'"%s":\s*"?([^,}"]+)"?'%k,h)
        return m.group(1) if m else None
    row=dict(status=r.status_code, price=g('sellingPrice'), reg=g('regularPrice'), sold=g('isSoldOut'), buy=g('isBuyable'), disc=g('discountRate'), rev=g('reviewCount'), rating=g('reviewScore'))
    res[x['id']]=row
    flag='OK' if (row['price'] and int(row['price'])==x['price']) else 'DIFF'
    print(x['id'], gid, flag, 'card', x['price'], x.get('was'), '| live', row['price'], row['reg'], 'disc',row['disc'], 'sold',row['sold'],'buy',row['buy'],'rev',row['rev'],'rate',row['rating'], 'http',row['status'], len(h), flush=True)
json.dump(res, open('verify_result.json','w'), ensure_ascii=False, indent=1)
