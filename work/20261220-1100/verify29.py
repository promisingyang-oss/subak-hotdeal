import json, re, time, sys, html as H
from curl_cffi import requests as cr
W="/workspace/subak-hotdeal/work/20261220-1100"
ids=[x.strip() for x in open(sys.argv[1]) if x.strip()]
s=cr.Session(impersonate='chrome110')
res={}
for pid in ids:
    try:
        r=s.get(f'https://www.29cm.co.kr/products/{pid}',timeout=40,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
        h=r.text; open(f'{W}/pages/c29_{pid}.html','w',encoding='utf-8').write(h)
    except Exception as e:
        print(pid,'ERR',e,flush=True); continue
    row={'status':r.status_code,'len':len(h)}
    m=re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S)
    d=json.loads(m.group(1)) if m else {}
    off=d.get('offers',{}) or {}
    row['name']=d.get('name'); row['brand']=(d.get('brand') or {}).get('name'); row['desc']=d.get('description')
    row['price']=off.get('price'); row['avail']=(off.get('availability') or '').split('/')[-1]
    img=d.get('image'); row['image']=img[0]['contentUrl'] if isinstance(img,list) and img and isinstance(img[0],dict) else (img[0] if isinstance(img,list) and img else img)
    sd=off.get('shippingDetails') or {}
    row['shipRate']=(sd.get('shippingRate') or {}).get('value')
    ar=d.get('aggregateRating') or {}
    row['rating']=ar.get('ratingValue'); row['reviews']=ar.get('reviewCount')
    # escaped embedded JSON: unescape for regex
    u=h.replace('\\\\"','"').replace('\\"','"')
    m=re.search(r'"sellPrice":(\d+),"consumerPrice":(\d+)',u)
    row['sellPrice']=int(m.group(1)) if m else None; row['consumerPrice']=int(m.group(2)) if m else None
    m=re.search(r'"discountRate":(\d+)',u); row['discountRate']=int(m.group(1)) if m else None
    row['onStock']=len(re.findall(r'"optionStatusTypeName":"ON_STOCK"',u)); row['soldOutOpt']=len(re.findall(r'"optionStatusTypeName":"SOLD_OUT"',u))
    row['optOther']=sorted(set(re.findall(r'"optionStatusTypeName":"([A-Z_]+)"',u)))
    m=re.search(r'<meta name="description" content="([^"]+)"',h); row['meta']=H.unescape(m.group(1)) if m else None
    m=re.search(r'<meta property="og:image" content="([^"]+)"',h); row['ogimg']=H.unescape(m.group(1)) if m else None
    # shipping text visible
    txt=re.sub(r'<[^>]+>',' ',h); txt=H.unescape(re.sub(r'\s+',' ',txt))
    ms=re.findall(r'[\d,]+원 \([^)]{0,30}무료배송\)|[\d,]+원 이상 [^,]{0,10}무료배송|무료배송',txt)
    row['shipTexts']=list(dict.fromkeys(ms))[:4]
    m=re.search(r'제주[^ ]{0,20} ?[\d,]+원[^ ]{0,10}',txt); row['jeju']=m.group(0) if m else None
    row['soldword']=('품절' in txt)
    res[pid]=row
    print(pid,'price',row['sellPrice'],'was',row['consumerPrice'],'disc',row['discountRate'],'avail',row['avail'],'stock',row['onStock'],'soldopt',row['soldOutOpt'],'rev',row['reviews'],row['rating'],'ship',row['shipRate'],'|',(row['name'] or '')[:48],flush=True)
    time.sleep(0.4)
json.dump(res,open(f'{W}/verify29.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
