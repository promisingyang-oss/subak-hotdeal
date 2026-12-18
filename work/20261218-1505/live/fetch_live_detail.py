import json, re, sys, time
from curl_cffi import requests as cr
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
for lid in sys.argv[1:]:
    url='https://shoppinglive.naver.com/livebridge/'+lid
    done=False
    for prof in ['chrome124','chrome110','safari184']:
        try:
            r=cr.get(url, impersonate=prof, timeout=40, headers={'User-Agent':UA,'Accept-Language':'ko-KR,ko;q=0.9'})
            print(lid, prof, r.status_code, len(r.text), flush=True)
            if r.status_code==200 and len(r.text)>20000:
                open('nv%s_%s.html'%(lid,prof),'w',encoding='utf-8').write(r.text)
                h=r.text
                def og(p):
                    m=re.search(r'<meta property="%s" content="([^"]*)"'%p, h)
                    return m.group(1) if m else ''
                print(' og:url', og('og:url'))
                print(' og:title', og('og:title'))
                print(' og:image', og('og:image'))
                print(' og:desc', og('og:description')[:200])
                hh=h.replace('\\\\"','"').replace('\\/','/')
                for m in re.finditer(r'\{"key":"\d+","productNo":\d+.*?"todayDispatchDeadlineText":[^}]*\}', hh):
                    s=m.group(0)
                    try: p=json.loads(s)
                    except Exception as e: 
                        print(' parse err', e); continue
                    print('  P:', p.get('name'), '|', p.get('price'), '<-', p.get('salePrice'), 'disc', p.get('discountRate'), '| brand', p.get('brandName'), '| mall', p.get('mallName'), '| freeDel', p.get('freeDelivery'), '| status', p.get('status'), p.get('broadcastProductStatus'), '| cat', p.get('rightLayerCategoryName'))
                done=True; break
        except Exception as e:
            print(lid, prof, 'ERR', str(e)[:100], flush=True)
        time.sleep(1)
    if not done: print(lid, 'ALLFAIL')
