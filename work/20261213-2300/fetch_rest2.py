from curl_cffi import requests as cr
import json
items={
 'gm_4491106371':'https://item.gmarket.co.kr/Item?goodscode=4491106371',
 'gm_1521897344':'https://item.gmarket.co.kr/Item?goodscode=1521897344',
 'gm_4758642974':'https://item.gmarket.co.kr/Item?goodscode=4758642974',
 'gm_4205519091':'https://item.gmarket.co.kr/Item?goodscode=4205519091',
 'mu_5721821':'https://www.musinsa.com/products/5721821',
 'mu_5484581':'https://www.musinsa.com/products/5484581',
 'mu_5485430':'https://www.musinsa.com/products/5485430',
 'mu_5750801':'https://www.musinsa.com/products/5750801',
 'mu_5661722':'https://www.musinsa.com/products/5661722',
 'cm_4225474':'https://www.29cm.co.kr/products/4225474',
 'cm_4369348':'https://www.29cm.co.kr/products/4369348',
 'cm_4132936':'https://www.29cm.co.kr/products/4132936',
 'cm_4369343':'https://www.29cm.co.kr/products/4369343',
 'kk_88715049':'https://store.kakao.com/fraisbellon/products/88715049',
}
s=cr.Session(impersonate='chrome124')
for k,u in items.items():
    try:
        r=s.get(u, timeout=40, allow_redirects=True)
        open(f'{k}.html','w').write(r.text)
        print(k, r.status_code, len(r.text), r.url[:80])
    except Exception as e:
        print(k,'ERR',repr(e)[:120])
