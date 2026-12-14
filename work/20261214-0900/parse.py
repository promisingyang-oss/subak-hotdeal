import json, re, os
D=json.load(open('/workspace/subak-hotdeal/deals.json',encoding='utf-8'))
byid={x['id']:x for x in D['deals']}
targets=[x for x in D['deals'] if x.get('checked')=='2026-12-14 07:10']

def ohou(s):
    r={}
    m=re.search(r'"sellingPrice":(\d+),"salePrice":(\d+)',s)
    r['sale']=int(m.group(2)) if m else None
    m=re.search(r'"regularPrice":(\d+)',s); r['orig']=int(m.group(1)) if m else None
    r['soldout']='"isSoldOut":true' in s
    r['selling']=re.search(r'"isSelling":(true|false)',s)
    r['selling']=r['selling'].group(1) if r['selling'] else None
    r['disc']=re.search(r'"isDiscontinued":(true|false)',s)
    r['disc']=r['disc'].group(1) if r['disc'] else None
    m=re.search(r'"name":"([^"]*)","reviewAvg"',s); r['name']=m.group(1) if m else None
    m=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
    r['arr']=(m.group(1)+' 도착 '+m.group(2)+'%') if m else ''
    return r

def musinsa(s,gid):
    r={}
    m=re.search(r'"@type":"Offer","url":"https://www\.musinsa\.com/products/'+gid+r'","price":(\d+)',s)
    r['sale']=int(m.group(1)) if m else None
    m=re.search(r'"@type":"StrikethroughPrice","price":(\d+)',s); r['orig']=int(m.group(1)) if m else None
    av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); r['soldout']=bool(av and av.group(1)!='InStock')
    m=re.search(r'"goodsNm":"([^"]*)"',s); r['name']=m.group(1) if m else None
    m=re.search(r'"reviewCount":(\d+)',s); r['review']=int(m.group(1)) if m else None
    m=re.search(r'"salePrice":(\d+),"normalPrice":(\d+)',s)
    if m: r['salePrice'],r['normalPrice']=map(int,m.groups())
    return r

out=[]
for x in targets:
    fp=f"pages/{x['id']}.html"
    if not os.path.exists(fp): continue
    s=open(fp,encoding='utf-8').read()
    if '"sellingPrice"' not in s and 'musinsa' not in x['url']: continue
    r={'id':x['id'],'src':x['source'],'card':x['price'],'cardWas':x.get('was'),'cardDisc':x.get('disc')}
    if 'store.ohou.se' in x['url']: r.update(ohou(s))
    elif 'musinsa' in x['url']: r.update(musinsa(s,x['url'].rstrip('/').split('/')[-1]))
    else: continue
    d=[]
    if r.get('sale')!=x['price']: d.append(f"sale {x['price']}->{r.get('sale')}")
    if r.get('orig')!=x.get('was'): d.append(f"was {x.get('was')}->{r.get('orig')}")
    if r.get('soldout'): d.append('SOLDOUT')
    r['diff']=d
    out.append(r)
json.dump(out,open('parsed.json','w'),ensure_ascii=False,indent=1)
for r in out: print(json.dumps(r,ensure_ascii=False))
