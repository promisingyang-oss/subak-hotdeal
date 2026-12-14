import json, sys, datetime
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
before=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_2100.json',encoding='utf-8'))
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
nowstr=now.strftime('%Y-%m-%d %H:%M')
cp=now.strftime('%Y-%m-%d %H:%M')

T=('2026-12-14 19:05','2026-12-14 19:06','2026-12-14 19:07')
ts=[x for x in D['deals'] if x['checked'] in T]
assert len(ts)==33, len(ts)
stamp={'오늘의집':'2026-12-14 21:06','G마켓':'2026-12-14 21:10','무신사':'2026-12-14 21:14','29CM':'2026-12-14 21:07','카카오톡딜':'2026-12-14 21:15'}
for x in ts:
    x['checked']=stamp[x['source']]

# ---- 쿠팡 22건 확인분 ----
VER=['ggomaggokka-02','new-20261203-02','new-20261203-06','new-20261204-03','new-20261207-02','new-20261209-3',
     'new-20261201-03','new-20261201-04','new-20261202-03','ggomaggokka-05','ggomayongpum-04','new-20261129-08',
     'new-20261209-1','ggomayongpum-02','new-20261129-27','new-20261201-05','new-20261202-02','new-20261202-06',
     'new-20261202-07','new-20261208-2','new-20261130-15','new-20261130-13']
D2={x['id']:x for x in D['deals']}
for i in VER:
    assert D2[i]['source']=='쿠팡', i
    D2[i]['checked']=cp

def note(x,txt):
    x['sourceNote']=(x['sourceNote']+(' · ' if x['sourceNote'] else '')+f'2026-12-14 {cp[11:]} 재확인(쿠팡: '+txt+')')

# 도착일만 바뀐 항목들(가격 유지)
deliv={'ggomaggokka-02':'내일(화) 12/15 도착','new-20261207-02':'내일(화) 12/15 도착','new-20261201-03':'내일(화) 12/15 도착',
 'new-20261201-04':'내일(화) 12/15 도착','new-20261202-03':'내일(화) 12/15 도착','ggomayongpum-04':'내일(화) 12/15 도착',
 'new-20261129-08':'내일(화) 12/15 도착','new-20261209-1':'내일(화) 12/15 도착','ggomayongpum-02':'내일(화) 12/15 도착',
 'new-20261202-02':'내일(화) 12/15 도착','new-20261202-06':'내일(화) 12/15 도착','new-20261202-07':'내일(화) 12/15 새벽 도착',
 'new-20261208-2':'내일(화) 12/15 도착','new-20261130-13':'모레(수) 12/16 도착 예정'}
for i,d in deliv.items():
    x=D2[i]
    for old in ['내일(토) 12/12 새벽 도착','내일(토) 12/12 도착']:
        if old in x['condition']:
            x['condition']=x['condition'].replace(old,d); break
    else:
        raise AssertionError(('no deliv token',i,x['condition']))
    note(x,f"가격 {x['price']:,}원 유지 · {d}")

# 가격 변동 4건 + 사과 도착일
x=D2['new-20261203-06']; x['price']=15820; x['was']=16660; x['disc']=5
x['condition']='1매당 8원 · 15,820원(일반판매가 16,660원) · 무료배송 · 내일(화) 12/15 도착'
note(x,'16,660원 → 와우할인가 15,820원(5%·1매당 8원)·일반 16,660원·무료배송·내일(화) 12/15 도착 (15,780→15,820, +40원)')

x=D2['new-20261204-03']; x['price']=15790; x['was']=31200; x['disc']=49
x['condition']='무료배송 · 정가 31,200원 · 235ml 24개 15,790원 · 내일(화) 12/15 도착'
note(x,'235ml 24개 옵션 15,790원(정가 31,200원·49%·48개 31,590원/72개 47,370원)·무료배송·내일(화) 12/15 도착·재고임박 표기 사라짐 (16,400→15,790, -610원)')

x=D2['new-20261209-3']; x['price']=14320; x['was']=39840; x['disc']=64
x['condition']='와우할인가 14,320원(64%) · 일반 15,920원(60%) · 품절임박(8개) · 상품평 264 · 내일(화) 12/15 도착'
note(x,'39,840원·64% → 와우할인가 14,320원·일반판매가 15,920원(60%)·품절임박 8개·상품평 264·무료배송(로켓 19,800원↑)·내일(화) 12/15 도착 (일반 16,920→15,920, 와우 14,320)')

x=D2['ggomaggokka-05']; x['price']=28880; x['was']=79880; x['disc']=63
x['condition']='무료배송 · 79,880원 → 28,880원(10,000원 쿠폰) · KC인증 · 내일(화) 12/15 도착 · 상품평 37'
note(x,'79,880원·63% → 28,880원(10,000원 쿠폰 적용)·상품평 37·무료배송·내일(화) 12/15 도착 (29,880→28,880, -1,000원)')

x=D2['new-20261130-15']; x['price']=15730; x['was']=26000; x['disc']=39
x['condition']='120g 2세트(8봉·240g) · 무료배송 · 내일(화) 12/15 도착 · 상품평 2,015'
note(x,'26,000원·39% → 와우할인가 15,730원(10g당 655원)·일반 15,890원(38%)·무료배송(판매자배송)·내일(화) 12/15 도착·상품평 2,015 (15,150→15,730, +580원)')

x=D2['new-20261203-02']
x['condition']='무료배송 · 3kg 1박스(소과·15brix) · 단 5개 남음 · 11,000원 쿠폰 2시간 남음(적용 시 20,900원) · 목요일 12/17 도착 예정'
note(x,'29,900원·66% → 9,900원(100g당 330원)·상품평 436·단 5개 남음·11,000원 타임딜 2시간 남음(적용 시 20,900원)·목요일 12/17 도착 예정 (수 12/16→목 12/17)')

x=D2['new-20261129-27']
x['condition']='200ml 24입 · 100ml당 325원 · 상품평 10,105 · 모레(수) 12/16 도착 예정'
note(x,'20,000원·21% → 15,610원(100ml당 325원)·상품평 10,105·무료배송(판매자배송 롯데)·모레(수) 12/16 도착 예정 (화 12/15→수 12/16)')

x=D2['new-20261201-05']
x['condition']='무료배송 · 230g 10개 · 100g당 633원 · 모레(수) 12/16 도착 예정 · 상품평 1,197'
note(x,'22,900원·36% → 14,570원(100g당 633원)·상품평 1,197·무료배송(판매자배송 롯데)·모레(수) 12/16 도착 예정')

# ---- lives: 12/14 20:30 시작 3건 제거 ----
rem=[x for x in D['lives'] if x['date']=='2026-12-14' and x['time']=='20:30']
assert len(rem)==3, len(rem)
D['lives']=[x for x in D['lives'] if not (x['date']=='2026-12-14' and x['time']=='20:30')]

D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:00+09:00')
for k in ['weekend','gonggu','weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt']:
    assert D[k]==before[k], k
assert len(D['deals'])==100 and len(D['weekend'])==35 and len(D['gonggu'])==50
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('coupang stamp',cp)
print('deals',len(D['deals']),'lives',len(D['lives']),'updatedAt',D['updatedAt'])
print('removed lives:')
for r in rem: print('  -',r['time'],r['title'][:50],r['id'])
print('filled/nonempty checked all:',all(x['checked'] for x in D['deals']))
