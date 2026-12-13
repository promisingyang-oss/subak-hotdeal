import json,re,time
from curl_cffi import requests as cr
d=json.load(open('deals.json',encoding='utf-8'))
targets=[x for x in d['deals'] if x.get('checked')=='2026-12-13 09:12']
print('targets',len(targets))
out=[]
H={'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'ko-KR,ko;q=0.9'}
for x in targets:
    info={'id':x['id'],'src':x['source'],'card':x['price'],'url':x['url']}
    try:
        if x['source']=='무신사':
            gid=re.search(r'/products/(\d+)',x['url']).group(1)
            r=cr.get(f'https://goods-detail.musinsa.com/api2/goods/{gid}',headers=H,impersonate='safari',timeout=25)
            j=r.json()
            info['status']=r.status_code
            g=j.get('data',{})
            info['sale']=g.get('finalPrice') or j.get('data',{}).get('goodsPrice',{}).get('finalPrice')
            info['orig']=(g.get('goodsPrice') or {}).get('normalPrice')
            info['soldout']=g.get('isSoldOut')
            info['name_ok']=x['name'][:12] in json.dumps(j,ensure_ascii=False)
        else:
            r=cr.get(x['url'],headers=H,impersonate='safari',timeout=25)
            s=r.text
            info['status']=r.status_code; info['len']=len(s)
            if x['source']=='오늘의집':
                m=re.search(r'"salePrice":(\d+)',s); n=re.search(r'"originalPrice":(\d+)',s)
                info['sale']=int(m.group(1)) if m else None
                info['orig']=int(n.group(1)) if n else None
                info['soldout']=('"isSoldOut":true' in s)
                dd=re.search(r'(\d+/\d+\([월화수목금토일]\)) 이내 도착 예정 (\d+)%',s)
                info['deliv']=dd.group(0) if dd else ''
                info['title_ok']=x['name'][:8] in s
            else:  # G마켓
                info['title_ok']=x['name'][:8] in s
                for pat in [r'"price":\s*(\d+)', r'"salePrice":\s*(\d+)', r'"Price":\s*(\d+)']:
                    mm=re.findall(pat,s)
                    if mm: info.setdefault('price_cands',mm[:5])
                open(f"work/20261213-1100/{x['id']}.html",'w',encoding='utf-8').write(s)
    except Exception as e:
        info['err']=str(e)[:100]
    out.append(info)
    print(json.dumps(info,ensure_ascii=False))
    time.sleep(1.1)
json.dump(out,open('work/20261213-1100/prices.json','w'),ensure_ascii=False,indent=1)
