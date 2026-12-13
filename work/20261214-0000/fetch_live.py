from curl_cffi import requests as cr
import sys
urls={
 'nv_kids_1219':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A6&d=20261219',
 'nv_kids_1220':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A6&d=20261220',
 'nv_food_1219':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A2&d=20261219',
 'nv_food_1220':'https://shoppinglive.naver.com/calendar?categoryId=dc%3A2&d=20261220',
 'kakao':'https://shoppinglive.kakao.com/calendar',
}
s=cr.Session(impersonate='chrome124')
for k,u in urls.items():
    try:
        r=s.get(u,timeout=40)
        open(f'pages/{k}.html','w').write(r.text)
        print(k,r.status_code,len(r.text))
    except Exception as e:
        print(k,'ERR',repr(e)[:100])
