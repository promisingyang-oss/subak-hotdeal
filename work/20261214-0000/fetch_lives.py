from curl_cffi import requests as cr
import re
items={
 'nv_2117945':'https://shoppinglive.naver.com/livebridge/2117945',
 'nv_2117948':'https://shoppinglive.naver.com/livebridge/2117948',
 'nv_2111333':'https://shoppinglive.naver.com/livebridge/2111333',
 'ka_62365':'https://shoppinglive.kakao.com/live/62365',
 'ka_61819':'https://shoppinglive.kakao.com/live/61819',
 'ka_62876':'https://shoppinglive.kakao.com/live/62876',
 'ka_62606':'https://shoppinglive.kakao.com/live/62606',
}
s=cr.Session(impersonate='chrome124')
for k,u in items.items():
    try:
        r=s.get(u,timeout=40)
        open(f'pages/{k}.html','w').write(r.text)
        t=r.text
        og=re.search(r'<meta property="og:image" content="([^"]+)"',t)
        ti=re.search(r'<meta property="og:title" content="([^"]*)"',t)
        print(k,r.status_code,len(t),'|og:',(og.group(1)[:90] if og else None),'|title:',(ti.group(1)[:60] if ti else None))
    except Exception as e:
        print(k,'ERR',repr(e)[:100])
