import json, re, os, sys
from curl_cffi import requests as cr

D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=[x for x in D['deals'] if x.get('checked') in ('2026-12-13 19:15','2026-12-13 20:08')]
sess={'ohou':cr.Session(impersonate='chrome124'),'musinsa':cr.Session(impersonate='chrome99'),'cm29':cr.Session(impersonate='chrome99')}
out=[]
for x in targets:
    u=x['url']; src=x['source']
    try:
        if 'store.ohou.se' in u:
            r=sess['ohou'].get(u,timeout=30); key=('ohou',u)
        elif 'musinsa.com' in u:
            r=sess['musinsa'].get(u,timeout=30); key=('musinsa',u)
        elif '29cm.co.kr' in u:
            r=sess['cm29'].get(u,timeout=30); key=('cm29',u)
        elif 'gmarket' in u:
            out.append({'id':x['id'],'src':'gmarket','status':'browser','name':x['name']}); continue
        else:
            out.append({'id':x['id'],'src':src,'status':'unknown-url','url':u}); continue
    except Exception as e:
        out.append({'id':x['id'],'src':src,'status':'ERR '+repr(e)[:80]}); continue
    h=r.text
    gid=re.search(r'/goods/(\d+)|/products/(\d+)',u)
    fn=f"pages/{x['id']}.html"; os.makedirs('pages',exist_ok=True); open(fn,'w').write(h)
    rec={'id':x['id'],'src':src,'code':r.status_code,'len':len(h),'card_name':x['name'],'card_price':x['price']}
    if key[0]=='ohou':
        m=re.search(r'"name":"([^"]*)","reviewAvg"',h)
        rec['name']=m.group(1) if m else None
        for f in ['sellingPrice','originalPrice','isSoldOut','isSelling','isFreeDelivery','isDiscontinued']:
            mm=re.search(r'"%s":(true|false|\d+)'%f,h)
            rec[f]=mm.group(1) if mm else None
        mm=re.search(r'"fee":\{"type":\d+,"nativeType":\d+,"fee":(\d+),"backwoodsFee":(\d+),"freeThreshold":(\d+)',h)
        if mm: rec['fee'],rec['backwoodsFee'],rec['freeThreshold']=mm.groups()
        mm=re.search(r'"restrict":\{"deliveryToJeju":(true|false),"deliveryToBackwoods":(true|false),"deliveryEtc":"([^"]*)"',h)
        if mm: rec['jeju'],rec['backwoods'],rec['etcFee']=mm.groups()
        mm=re.search(r'"review":\{"averageAll":[0-9.]+,"totalCount":(\d+)',h)
        if mm: rec['reviewTotal']=mm.group(1)
        mm=re.search(r'"deliveryStartAt":\{"template":\{"text":"([^"]*)","values":\["([^"]*)"\]',h)
        if mm: rec['deliveryStart']=mm.group(1)+' '+mm.group(2)
        mm=re.search(r'"isDepartureToday":(true|false)',h)
        if mm: rec['departureToday']=mm.group(1)
    elif key[0]=='musinsa':
        mm=re.search(r'"goodsNm":"([^"]*)"',h); rec['name']=mm.group(1) if mm else None
        for f in ['finalPrice','finalDiscount','isSoldOut','reviewCount']:
            mm=re.search(r'"%s":(\d+|true|false)'%f,h); rec[f]=mm.group(1) if mm else None
        mm=re.search(r'"salePrice":(\d+),"normalPrice":(\d+)',h)
        if mm: rec['salePrice'],rec['normalPrice']=mm.groups()
    else:
        mm=re.search(r'"name":"([^"]*)"',h); rec['name']=mm.group(1) if mm else None
        mm=re.search(r'"offers":\{"@type":"Offer","price":(\d+).*?"availability":"[^"]*/(\w+)"',h)
        if mm: rec['price'],rec['availability']=mm.groups()
        mm=re.search(r'"reviewCount":(\d+)',h); rec['reviewCount']=mm.group(1) if mm else None
    out.append(rec)
    print(json.dumps(rec,ensure_ascii=False))
json.dump(out,open('results.json','w'),ensure_ascii=False,indent=1)
