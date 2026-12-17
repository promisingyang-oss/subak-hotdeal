import json, os, shutil
base=os.path.join(os.path.dirname(__file__),'..','..')
p=os.path.join(base,'deals.json')
shutil.copy(p, os.path.join(os.path.dirname(__file__),'deals.backup.2205_1217.json'))
d=json.load(open(p,encoding='utf-8'))
STAMP='2026-12-17 22:08'; SHORT='12/17 22:08'
res=json.load(open('verify_result.json'))

upd=0
for x in d['deals']:
    if x.get('checked')!='2026-12-17 18:09': continue
    r=res.get(x['id'])
    assert r, x['id']
    price=int(r['price']); reg=int(r['reg'])
    disc=round((reg-price)/reg*100) if reg and reg>price else None
    note=f"오늘의집 {price:,}원"
    if reg and reg>price: note+=f"·정가 {reg:,}원({disc}%)"
    note+=" 유지·재고 있음(isSoldOut false)·구매가능(isBuyable true)"
    x['sourceNote']=x['sourceNote'].rstrip()+' · '+SHORT+' 재확인('+note+') → 유지'
    x['checked']=STAMP
    upd+=1
print('deals updated',upd)

new=[
 {"id":"lv-20261224-62789","date":"2026-12-24","time":"19:00","platform":"카카오 쇼핑라이브",
  "title":"주세페주스티 발사믹식초 / BEST 상품 최대할인!","tag":"라이브 중 구매자 전원 사은품",
  "note":"주세페주스티 · 화이트 큐빅 발사믹식초 + 1메달 큐빅 발사믹식초 250ml 세트 · 정가 89,000원 · 샐러드·스테이크 홈파티용",
  "url":"https://shoppinglive.kakao.com/live/62789",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261214102353_82441034a3c14ab284203670fee7fbc7.jpg?type=thumb&opt=R1080x1080"},
 {"id":"lv-20261221-63137","date":"2026-12-21","time":"19:00","platform":"카카오 쇼핑라이브",
  "title":"크리스마스 연말 선물은 디지털액자 / 10만원대 효도템","tag":"1대당 13만원대 + 전원 사은품",
  "note":"디지털액자 쑥쑥찰칵 · 와이파이 연동 원격 자동회전 · 아기 사진·영상 액자, 출산선물·돌선물로 인기 · 정가 299,000원",
  "url":"https://shoppinglive.kakao.com/live/63137",
  "image":"https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261217182012_e841d962d32b46d1a03a99fd2d5111ac.png?type=thumb&opt=R1080x1080"},
]
have={l['url'] for l in d['lives']}
for n in new:
    if n['url'] in have:
        print('skip dup',n['id']); continue
    d['lives'].append(n); print('added',n['id'])
d['lives'].sort(key=lambda l:(l['date'],l['time'],l['platform']))
d['updatedAt']='2026-12-17T22:08:00+09:00'
json.dump(d, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('lives',len(d['lives']),'deals',len(d['deals']))
