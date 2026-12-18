from curl_cffi import requests as cr
from PIL import Image
import io
urls={
 'gm-1985706185':'https://gdimg.gmarket.co.kr/1985706185/still/1000',
 'gm-882092234':'https://gdimg.gmarket.co.kr/882092234/still/1000',
 'kk-63154':'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218120128_b04c7bfc0e7243b1a77461b5d3bc018b.jpg?type=thumb&opt=R1080x1080',
 'kk-62948':'https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261218114627_6db7bf404d0d46e5bd5d43f054a14336.jpg?type=thumb&opt=R1080x1080',
}
for k,u in urls.items():
    try:
        r=cr.get(u,impersonate='chrome124',timeout=40,headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.gmarket.co.kr/'})
        info=''
        try:
            im=Image.open(io.BytesIO(r.content)); info=f'{im.size} {im.format}'
        except Exception as e: info='NOIMG '+str(e)[:60]
        print(k,r.status_code,len(r.content),info,flush=True)
        if r.status_code==200 and r.content:
            open(k+'.img','wb').write(r.content)
    except Exception as e:
        print(k,'ERR',str(e)[:100])
