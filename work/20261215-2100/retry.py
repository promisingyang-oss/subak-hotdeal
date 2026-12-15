import time,sys
from curl_cffi import requests as cr
targets={
 'gm1':('new-20261214-6','https://item.gmarket.co.kr/Item?goodscode=221707680'),
 'cm02':('cm29-02','https://www.29cm.co.kr/products/4369343'),
 'kk1':('new-20261129-37','https://store.kakao.com/fraisbellon/products/88715049'),
}
imps=['safari184','chrome131','chrome124','chrome120','chrome110','safari170','edge101']
for key,(iid,u) in targets.items():
    for imp in imps:
        try:
            r=cr.get(u,impersonate=imp,timeout=40,allow_redirects=True,headers={'Accept-Language':'ko-KR,ko;q=0.9'})
            t=r.text
            mark='OK' if r.status_code==200 and len(t)>30000 else 'blocked'
            print(key,imp,r.status_code,len(t),mark,flush=True)
            if mark=='OK':
                open(f'work/20261215-2100/pages/{iid}.html','w',encoding='utf-8').write(t)
                break
        except Exception as e:
            print(key,imp,'ERR',repr(e)[:80],flush=True)
        time.sleep(0.5)
