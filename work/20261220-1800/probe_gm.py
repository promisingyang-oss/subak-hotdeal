from curl_cffi import requests as cr
for im in ('chrome124','chrome110','safari184'):
    for u in ('https://item.gmarket.co.kr/Item?goodscode=2101090110','https://item.gmarket.co.kr/Item?goodscode=2722549520'):
        try:
            r=cr.get(u, impersonate=im, timeout=30, headers={'Accept-Language':'ko-KR,ko;q=0.9'})
            print(im, u[-10:], r.status_code, len(r.text))
        except Exception as e:
            print(im, u[-10:], 'ERR', str(e)[:120])
