import json,re,os
from collections import Counter
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
targets=[x for x in D['deals'] if x.get('checked')=='2026-12-14 09:06']
for x in targets:
    fp=f"pages/{x['id']}.html"
    if not os.path.exists(fp) or os.path.getsize(fp)<20000:
        print(x['id'],'NOPAGE'); continue
    s=open(fp,encoding='utf-8').read()
    out={'id':x['id'],'src':x['source'],'stored':x['price'],'was':x['was']}
    if 'store.ohou.se' in x['url']:
        m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
        if m: out['orig'],out['sell'],out['sale']=map(int,m.groups())
        out['soldout']='"isSoldOut":true' in s
        m=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
        out['arr']=(m.group(1)+' '+m.group(2)+'%') if m else ''
        m=re.search(r'<title>(.*?)</title>',s)
        out['title']=m.group(1)[:60] if m else ''
        m=re.search(r'<meta property="og:image" content="([^"]+)"',s)
        out['og']=m.group(1)[:80] if m else ''
    elif 'musinsa.com' in x['url']:
        m=re.search(r'"finalPrice":(\d+)',s); out['sell']=int(m.group(1)) if m else None
        m=re.search(r'"normalPrice":(\d+)',s); out['orig']=int(m.group(1)) if m else None
        av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); out['avail']=av.group(1) if av else None
    elif '29cm.co.kr' in x['url']:
        m=re.search(r'"offers":\{[^}]*?"price":(\d+)',s)
        out['sell']=int(m.group(1)) if m else None
        av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); out['avail']=av.group(1) if av else None
        m=re.search(r'content="[^"]*?· ([\d,]+)원',s)
    elif 'kakao' in x['url']:
        out['len']=len(s)
    print(json.dumps(out,ensure_ascii=False))
