import json,re,time,sys
from curl_cffi import requests as cr
d=json.load(open('deals.json',encoding='utf-8'))
targets=[x for x in d['deals'] if x['checked']=='2026-12-13 08:11' and x['source'] in ('오늘의집','29CM','카카오톡딜')]
print('targets',len(targets))
out=[]
for x in targets:
    try:
        r=cr.get(x['url'],headers={'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'ko-KR,ko;q=0.9'},impersonate='safari',timeout=25)
        s=r.text
        info={'id':x['id'],'src':x['source'],'card':x['price'],'status':r.status_code,'len':len(s)}
        if x['source']=='오늘의집':
            m=re.search(r'"salePrice":(\d+)',s); n=re.search(r'"originalPrice":(\d+)',s)
            info['sale']=int(m.group(1)) if m else None
            info['orig']=int(n.group(1)) if n else None
            info['soldout']=('"isSoldOut":true' in s)
            dd=re.search(r'(\d+/\d+\([월화수목금토일]\)) 이내 도착 예정 (\d+)%',s)
            info['deliv']=dd.group(0) if dd else ''
            ship=re.search(r'제주도/도서산간[^<]{0,30}',s)
        elif x['source']=='29CM':
            m=re.search(r'totalDiscountedItemPrice\\*":\s*(\d+)',s.replace('\\"','"'))
            info['sale']=int(m.group(1)) if m else None
            info['soldout']=('"isSoldOut":true' in s.replace('\\"','"'))
        else:
            m=re.search(r'"price":(\d+)',s); info['sale']=int(m.group(1)) if m else None
        out.append(info)
    except Exception as e:
        out.append({'id':x['id'],'src':x['source'],'err':str(e)[:80]})
    time.sleep(1.2)
for o in out: print(json.dumps(o,ensure_ascii=False))
json.dump(out,open('work/20261213-1000/prices_a.json','w'),ensure_ascii=False)
