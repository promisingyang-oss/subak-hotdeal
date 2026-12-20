import json, re, time, sys
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
W="/workspace/subak-hotdeal/work/20261220-1100"
ids = [x.strip() for x in open(sys.argv[1]) if x.strip()]
s=cr.Session(impersonate='chrome124')
res={}
for gid in ids:
    fn=f"{W}/pages/ohou_{gid}.html"
    try:
        r=s.get('https://store.ohou.se/goods/'+gid, timeout=40, headers={"User-Agent":UA,"Accept-Language":"ko-KR,ko;q=0.9"})
        h=r.text
        open(fn,'w',encoding='utf-8').write(h)
    except Exception as e:
        print(gid,'ERR',e,flush=True); continue
    row={'status':r.status_code,'len':len(h)}
    # JSON-LD
    prod=None
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S):
        try: d=json.loads(m.group(1))
        except Exception: continue
        g=d.get('@graph',[d]) if isinstance(d,dict) else d
        for x in g if isinstance(g,list) else []:
            if isinstance(x,dict) and x.get('@type')=='Product': prod=x
    if prod:
        off=prod.get('offers') or {}
        row['name']=prod.get('name')
        row['desc']=prod.get('description')
        row['brand']=(prod.get('brand') or {}).get('name')
        row['price']=off.get('price')
        row['priceType']=off.get('priceType')
        row['listPrice']=(off.get('priceSpecification') or {}).get('price')
        row['avail']=(off.get('availability') or '').split('/')[-1]
        img=prod.get('image')
        row['image']= img[0] if isinstance(img,list) and img else img
        ar=prod.get('aggregateRating') or {}
        row['rating']=ar.get('ratingValue'); row['reviews']=ar.get('reviewCount')
    # embedded bits (first occurrence = main product)
    for key in ['isSoldOut','isBuyable','isFreeDelivery']:
        m=re.search(r'"%s":(true|false)'%key,h)
        row[key]= (m.group(1)=='true') if m else None
    m=re.search(r'"deliveryBadgeType":"([A-Z_]+)"',h)
    row['deliveryBadge']=m.group(1) if m else None
    m=re.search(r'"deliveryExpectation":\{"primary":\{"percentage":(\d+),"dateString":"([^"]+)"',h)
    row['delivExp']= f"{m.group(2)} {m.group(1)}%" if m else None
    m=re.search(r'지금 주문시[^<]{0,40}',h)
    row['depart']= m.group(0) if m else None
    m=re.search(r'제주[^<]{0,40}',h)
    row['jeju']= m.group(0) if m else None
    m=re.search(r'<meta name="description" content="([^"]+)"',h)
    row['meta']=m.group(1) if m else None
    m=re.search(r'<meta property="og:title" content="([^"]+)"',h)
    row['ogtitle']=m.group(1) if m else None
    m=re.search(r'<meta property="og:image" content="([^"]+)"',h)
    row['ogimg']=m.group(1) if m else None
    row['soldword']= ('품절' in h)
    res[gid]=row
    print(gid, row.get('status'), 'price',row.get('price'),'list',row.get('listPrice'),'disc',((row.get('listPrice') and row.get('price')) and round((1-row['price']/row['listPrice'])*100) or None),'sold',row.get('isSoldOut'),'buy',row.get('isBuyable'),'rev',row.get('reviews'),row.get('rating'),'badge',row.get('deliveryBadge'),'exp',row.get('delivExp'),'|',(row.get('name') or '')[:55],flush=True)
    time.sleep(0.4)
json.dump(res,open(W+'/verify_ohou.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
