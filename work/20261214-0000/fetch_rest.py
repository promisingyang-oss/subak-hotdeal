from curl_cffi import requests as cr
items={
 'gm_4754696210':('https://item.gmarket.co.kr/Item?goodscode=4754696210','chrome124'),
 'gm_4522060131':('https://item.gmarket.co.kr/Item?goodscode=4522060131','chrome124'),
 'gm_4681511206':('https://item.gmarket.co.kr/Item?goodscode=4681511206','chrome124'),
 'gm_3383368133':('https://item.gmarket.co.kr/Item?goodscode=3383368133','chrome124'),
 'mu_5734671':('https://www.musinsa.com/products/5734671','safari184'),
 'mu_7216346':('https://www.musinsa.com/products/7216346','safari184'),
 'mu_7523650':('https://www.musinsa.com/products/7523650','safari184'),
 'cm_3604529':('https://www.29cm.co.kr/products/3604529','chrome124'),
 'cp_9785624195':('https://www.coupang.com/vp/products/9785624195','chrome124'),
}
for k,(u,imp) in items.items():
    try:
        s=cr.Session(impersonate=imp)
        r=s.get(u, timeout=40, allow_redirects=True)
        open(f'pages/{k}.html','w').write(r.text)
        print(k, r.status_code, len(r.text), r.url[:70])
    except Exception as e:
        print(k,'ERR',repr(e)[:120])
