import json, re, os
B='/workspace/subak-hotdeal/work/20261215-2100/'
D=json.load(open(B+'deals.before.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x.get('checked')=='2026-12-15 19:06' and x['source']!='쿠팡']
for x in ts:
    fp=f"{B}pages/{x['id']}.html"
    if not os.path.exists(fp) or os.path.getsize(fp)<20000:
        print(x['id'],x['source'],'NOPAGE', x['price'],x['name'][:24]); continue
    s=open(fp,encoding='utf-8').read()
    r={'id':x['id'],'src':x['source'],'card':x['price'],'was':x['was'],'nm':x['name'][:26]}
    if 'store.ohou.se' in x['url']:
        m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+)',s)
        m2=re.search(r'"sellingPrice":(\d+),"salePrice":(\d+)',s)
        r['orig']=int(m.group(1)) if m else None
        r['sale']=int(m2.group(2)) if m2 else (int(m.group(2)) if m else None)
        r['soldout']='"isSoldOut":true' in s
        st=re.search(r'"goodsStatus":"(\w+)"',s); r['status']=st.group(1) if st else None
        arr=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
        r['arr']=(arr.group(1)+' '+arr.group(2)+'%') if arr else ''
        og=re.search(r'<meta property="og:title" content="([^"]{3,80})"',s); r['og']=og.group(1) if og else ''
    elif 'musinsa.com' in x['url']:
        gid=x['url'].rstrip('/').split('/')[-1]
        m=re.search(r'"@type":"Offer","url":"https://www\.musinsa\.com/products/'+gid+r'","price":(\d+)',s)
        r['sale']=int(m.group(1)) if m else None
        st=re.search(r'"@type":"StrikethroughPrice","price":(\d+)',s); r['orig']=int(st.group(1)) if st else None
        av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); r['status']=av.group(1) if av else None
        r['soldout']=bool(av and av.group(1)!='InStock')
        og=re.search(r'<meta property="og:title" content="([^"]{3,80})"',s); r['og']=og.group(1) if og else ''
    else:
        r['sale']=None
    r['diff']=[k for k in ('sale','orig') if r.get(k) is not None and r[k]!=r.get('card' if k=='sale' else 'was')]
    print(json.dumps(r,ensure_ascii=False))
