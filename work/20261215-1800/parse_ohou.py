import json,re
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
T=('2026-12-15 16:08',)
ts=[x for x in D['deals'] if x['checked'] in T and x['source']=='오늘의집']
for x in ts:
    try: s=open(f"pages/{x['id']}.html").read()
    except: print(x['id'],'nofile'); continue
    m=re.search(r'"price":\{"regularPrice":(\d+),"sellingPrice":(\d+)',s)
    so=re.search(r'"isSoldOut":(true|false)',s)
    gs=re.search(r'"goodsStatus":"(\w+)"',s)
    nm=re.search(r'<meta property="og:title" content="([^"]{3,120})"',s)
    dv=re.search(r'>(\d\d/\d\d\(.\))[^<]*</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
    print(x['id'],'card',x['price'],x['was'],'| page',m.groups() if m else None,'soldOut',so.group(1) if so else None,'status',gs.group(1) if gs else None,'deliv',dv.groups() if dv else None)
    print('   og:',nm.group(1) if nm else None)
