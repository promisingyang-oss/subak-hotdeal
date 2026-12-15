import json,re,os
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x['source']!='쿠팡' and (x.get('checked') or '').startswith('2026-12-15 23:12')]
def lds(h):
    out=[]
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',h,re.S):
        try: out.append(json.loads(m.group(1)))
        except Exception: pass
    return out
def find_product(objs):
    for o in objs:
        for cand in ([o]+o.get('@graph',[]) if isinstance(o,dict) else []):
            if isinstance(cand,dict) and cand.get('@type')=='Product':
                return cand
    return None
def brace_json(h,key):
    i=h.find('"%s":{'%key)
    if i<0: return None
    j=h.find('{',i); depth=0
    for k in range(j,len(h)):
        c=h[k]
        if c=='{': depth+=1
        elif c=='}':
            depth-=1
            if depth==0:
                try: return json.loads(h[j:k+1])
                except Exception: return None
    return None
for x in ts:
    fn=f"work/20261216-0700/pages/{x['id']}.html"
    if not os.path.exists(fn) or os.path.getsize(fn)<20000:
        print(f"{x['id']:18s} {x['source']:6s} NO-PAGE"); continue
    h=open(fn,encoding='utf-8',errors='ignore').read()
    p=find_product(lds(h))
    price=avail=norm=''
    if p:
        off=p.get('offers') or {}
        if isinstance(off,list): off=off[0]
        price=off.get('price'); avail=(off.get('availability') or '').split('/')[-1]
        ps=off.get('priceSpecification')
        if isinstance(ps,list): ps=[q for q in ps if isinstance(q,dict)]
        elif isinstance(ps,dict): ps=[ps]
        for q in (ps or []):
            if 'Strikethrough' in str(q.get('priceType','')): norm=q.get('price')
    extra=''
    if x['source']=='무신사':
        g=brace_json(h,'goodsPrice') or {}
        if g: price=g.get('salePrice'); norm=g.get('normalPrice')
        m=re.search(r'"isSoldOut":(true|false),"couponPrice":(\d+),"couponSaleRate":(\d+),"hasOptionPrice":\w+,"extraDiscountAmount":(\d+),"finalPrice":(\d+)',h)
        if m:
            avail='SoldOut' if m.group(1)=='true' else 'InStock'
            extra=f"final={m.group(5)} extra={m.group(4)}"
    if x['source']=='29CM':
        m=re.search(r'"salePrice":(\d+)',h); n=re.search(r'"normalPrice":(\d+)',h)
        s=re.search(r'"soldOut":(true|false)',h) or re.search(r'"isSoldOut":(true|false)',h)
        if m: price=m.group(1)
        if n: norm=n.group(1)
        if s: avail='SoldOut' if s.group(1)=='true' else 'InStock'
    if x['source']=='오늘의집':
        m=re.search(r'"price":(\d+)',h)
    flag='' if str(x['price'])==str(price) else '  <== DIFF'
    print(f"{x['id']:18s} {x['source']:6s} deal={x['price']:>7} page={str(price):>7} norm={norm} {avail} {extra}{flag}")
