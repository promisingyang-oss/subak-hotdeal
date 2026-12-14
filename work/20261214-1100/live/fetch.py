from curl_cffi import requests as cr
urls={
 'nv_kids_1220':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A6&d=20261220',
 'nv_food_1220':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A2&d=20261220',
 'nv_kids_1214':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A6&d=20261214',
 'nv_food_1214':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A2&d=20261214',
 'kakao_cal':'https://shoppinglive.kakao.com/calendar',
}
s=cr.Session(impersonate='chrome124')
for k,u in urls.items():
    try:
        r=s.get(u,timeout=40)
        open(f'live/{k}.html','w').write(r.text)
        print(k,r.status_code,len(r.text))
    except Exception as e:
        print(k,'ERR',repr(e)[:100])
