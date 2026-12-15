import json,re,os
D=json.load(open('deals.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x['source']!='쿠팡' and x['checked'].startswith('2026-12-15 07:0')]
def lds(h):
    out=[]
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',h,re.S):
        try: out.append(json.loads(m.group(1)))
        except Exception: pass
    return out
def find_product(objs):
    for o in objs:
        cands = [o]+o.get('@graph',[]) if isinstance(o,dict) else []
        for cand in cands:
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
out=[]
for x in ts:
    fn=f"work/20261215-0900/pages/{x['id']}.html"
    if not os.path.exists(fn) or os.path.getsize(fn)<20000:
        out.append({'id':x['id'],'source':x['source'],'cur':x['price'],'price':None,'avail':'','name':x['name'][:40],'note':'nopage'}); continue
    h=open(fn,encoding='utf-8',errors='ignore').read()
    price=avail=None; nm=''
    p=find_product(lds(h))
    if p:
        off=p.get('offers') or {}
        if isinstance(off,list): off=off[0]
        price=off.get('price'); avail=off.get('availability','')
        nm=p.get('name','')
    else:
        gp=brace_json(h,'goodsPrice')
        if gp: price=gp.get('finalPrice') or gp.get('salePrice')
    out.append({'id':x['id'],'source':x['source'],'cur':x['price'],'price':price,'avail':avail,'name':x['name'][:40],'pname':(nm or '')[:50]})
for r in out: print(json.dumps(r,ensure_ascii=False))
json.dump(out,open('work/20261215-0900/parsed.json','w'),ensure_ascii=False,indent=1)
