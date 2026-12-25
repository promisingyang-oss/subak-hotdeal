import json, re, sys, time, io
from curl_cffi import requests as cr
from PIL import Image
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261225-2200"
s=cr.Session(impersonate='chrome124')
out={}
for gid in sys.argv[1:]:
    r=s.get('https://store.ohou.se/goods/'+gid, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
    h=r.text
    open(W+'/pages/cand_%s.html'%gid,'w',encoding='utf-8').write(h)
    def g(k):
        m=re.search(r'"%s":\s*"?([^,}"]+)"?'%k,h)
        return m.group(1) if m else None
    og=re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"',h)
    og=og.group(1) if og else None
    title=re.search(r'<title>([^<]+)</title>',h)
    dims=None; imstatus=None
    if og:
        try:
            ir=s.get(og, timeout=30, headers={"User-Agent":UA})
            imstatus=ir.status_code
            im=Image.open(io.BytesIO(ir.content)); dims=list(im.size)
        except Exception as e:
            dims='ERR '+str(e)[:60]
    row=dict(status=r.status_code,price=g('sellingPrice'),reg=g('regularPrice'),orig=g('originalPrice'),status2=g('goodsStatus'),selling=g('isSelling'),sold=g('isSoldOut'),buy=g('isBuyable'),rev=g('reviewCount'),rating=g('reviewScore'),brand=g('brandName'),name=g('name'),og=og,img_status=imstatus,dims=dims,title=title.group(1) if title else None,soldout=h.count('품절'))
    out[gid]=row
    print(gid, r.status_code, 'price',row['price'],'reg',row['reg'],'orig',row['orig'],'status',row['status2'],'sell',row['selling'],'sold',row['sold'],'buy',row['buy'],'rev',row['rev'],'rating',row['rating'],'brand',row['brand'],'name',row['name'],'soldoutTxt',row['soldout'],'img',row['img_status'],row['dims'],flush=True)
    time.sleep(0.4)
json.dump(out, open(W+'/cand_check.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
