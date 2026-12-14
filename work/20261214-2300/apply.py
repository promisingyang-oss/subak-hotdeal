import json,re,os
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
B=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_2300.json',encoding='utf-8'))
ts=[x for x in D['deals'] if x['source']!='쿠팡' and (x['checked'] or '').startswith('2026-12-14 21:')]
assert len(ts)==33, len(ts)
def lds(h):
    out=[]
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',h,re.S):
        try: out.append(json.loads(m.group(1)))
        except Exception: pass
    return out
def product(h):
    for o in lds(h):
        for c in ([o]+o.get('@graph',[]) if isinstance(o,dict) else []):
            if isinstance(c,dict) and c.get('@type')=='Product': return c
def brace(h,key):
    i=h.find('"'+key+'":{')
    if i<0: return None
    j=h.find('{',i); d=0
    for k in range(j,len(h)):
        if h[k]=='{': d+=1
        elif h[k]=='}':
            d-=1
            if d==0: return json.loads(h[j:k+1])
stamp={'오늘의집':'2026-12-14 23:03','29CM':'2026-12-14 23:03','카카오톡딜':'2026-12-14 23:03','무신사':'2026-12-14 23:04','G마켓':'2026-12-14 23:05'}
GM={ # 업종별 web_fetch 확인값: (쿠폰가/할인가, 기존가, 할인율, 비고)
 'new-20261214-6':(11820,46300,74,'내일출발'),
 'new-20261205-04':(20720,79900,74,'내일 12/15(화) 출발 예정'),
 'new-20261201-14':(21200,26500,20,'내일출발'),
 'new-20261129-32':(12760,14500,12,'내일출발'),
 'new-20261129-12':(11990,14100,14,'12/17(목) 출발 예정'),
 'new-20261214-5':(10950,11900,7,'12/16(수) 출발 예정'),
}
MUS={'new-20261208-4':(21330,40000,47,'타임특가 D-2 · 오늘 22시까지 결제 시 모레 도착보장'),
     'new-20261201-08':(12900,21000,39,'최저가 도전 · 내일(화) 발송'),
     'new-20261129-25':(120340,239000,50,'최저가 도전'),
     'new-20261203-07':(63000,115000,45,'최저가 도전'),
     'new-20261201-07':(12900,21000,39,'최저가 도전')}
cnt={}
for x in ts:
    fn=f"/workspace/subak-hotdeal/work/20261214-2300/pages/{x['id']}.html"
    s=x['source']; price=x['price']
    if s in ('오늘의집','29CM','카카오톡딜'):
        h=open(fn,encoding='utf-8',errors='ignore').read()
        p=product(h); off=p['offers'] if isinstance(p.get('offers'),dict) else p['offers'][0]
        assert int(off['price'])==price, (x['id'],off['price'],price)
        assert 'InStock' in off.get('availability',''), x['id']
        ps=off.get('priceSpecification'); ps=ps if isinstance(ps,list) else [ps] if ps else []
        norm=next((int(q['price']) for q in ps if isinstance(q,dict) and 'Strikethrough' in str(q.get('priceType',''))),None)
        if s=='오늘의집':
            txt=f"{s} 판매가 {price:,}원(정가 {norm:,}원) 유지·판매중 → 유지" if norm else f"{s} 판매가 {price:,}원 유지·판매중 → 유지"
        elif s=='29CM':
            txt=f"29CM {price:,}원(정가 {norm:,}원) 유지·판매중 → 유지"
        else:
            txt=f"카카오톡딜 {price:,}원 유지·판매중 → 유지"
    elif s=='G마켓':
        p2,n2,d2,etc=GM[x['id']]
        assert p2==price, (x['id'],p2,price)
        txt=f"G마켓 {price:,}원 쿠폰가(기존가 {n2:,}원·{d2}%) 유지·무료배송·{etc} → 유지" if '쿠폰' in x['sourceNote'] else f"G마켓 {price:,}원 할인가(기존가 {n2:,}원·{d2}%) 유지·무료배송·{etc} → 유지"
    elif s=='무신사':
        p2,n2,d2,etc=MUS[x['id']]
        assert p2==price, (x['id'],p2,price)
        if x['id'] in ('new-20261208-4','new-20261203-07','new-20261201-07'):
            pass
        txt=f"무신사 최종 {price:,}원(정가 {n2:,}원·{d2}%) 유지·구매 가능·{etc} → 유지"
    x['checked']=stamp[s]
    x['sourceNote']=x['sourceNote']+f" · 12/14 {x['checked'][11:]} 재확인({txt})"
    cnt[s]=cnt.get(s,0)+1
print('stamped',cnt)
# 쿠팡 황금농원 귤
y=next(x for x in D['deals'] if x['id']=='new-20261130-04')
assert y['price']==8130 and y['checked']=='2026-12-12 08:08'
y['checked']='2026-12-14 23:02'
y['sourceNote']=y['sourceNote']+ " · 12/14 23:02 재확인(쿠팡: 8,130원(41,900원)·5kg 중대과(L-2L)·상품평 75,987·수요일 12/16 도착 예정 → 유지)"
# 라이브 1건 추가: 네이버 키즈 12/17 19:00 레고 어덜트 선물 추천
L=D['lives']
assert not any(x['id']=='lv-20261217-1900' for x in L)
new={'id':'lv-20261217-1900','date':'2026-12-17','time':'19:00','platform':'네이버 쇼핑라이브',
 'title':'레고 크리스마스 - 어덜트 선물 추천','tag':'한정 사은품 증정',
 'note':'레고 공식스토어 · 레고 스페셜 40820 대형 산타 미니피겨 80,900원 → 64,700원(20%) 외 · 배송 3,000원 · 키즈 카테고리 편성 · 12/14 23:06 네이버 캘린더 확인',
 'url':'https://shoppinglive.naver.com/livebridge/2108846',
 'image':'https://g-selected.pstatic.net/MjAyNjExMjNfMTc3/MDAxNzk1Mzk3NjY4Mzg5.eYFxDtX_tSE0CbtGWuDo0Is3-kpGWcrhNjU8hWaKK9Ug.AGNHSCbKq-jIaI-roQBwV8SwR1NEHgNZKGXH3j5e-T4g.JPEG/image.jpg?type=w600_q90'}
idx=next(i for i,x in enumerate(L) if x['id']=='lv-20261217-229')
L.insert(idx,new)
D['updatedAt']='2026-12-14T23:07:00+09:00'
for k in ['weekend','gonggu','weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt']:
    assert D[k]==B[k], k
assert len(D['deals'])==100 and len(D['weekend'])==35 and len(D['gonggu'])==50 and len(D['lives'])==109
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok deals',len(D['deals']),'lives',len(D['lives']))
