import json, re, shutil, os
from collections import Counter

SRC='deals.json'
shutil.copy(SRC,'work/deals.before.1214_1200.json')
d=json.load(open(SRC,encoding='utf-8'))
TS_NOW='2026-12-14T12:09:00+09:00'
targets=[x for x in d['deals'] if x.get('checked')=='2026-12-14 10:12']
print('targets',len(targets))
assert len(targets)==29

repl={'ohou-new-02','cm29-10'}
upd=0; repl_log=[]

for x in targets:
    if x['id'] in repl:
        continue
    fp=f"work/20261214-1200/pages/{x['id']}.html"
    s=open(fp,encoding='utf-8').read()
    if 'store.ohou.se' in x['url']:
        m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
        orig,sell,_=map(int,m.groups())
        assert sell==x['price'] and (x['was'] is None or orig==x['was']), (x['id'],sell,orig,x['price'],x['was'])
        assert '"isSoldOut":true' not in s
        arr=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
        note=f"오늘의집 {sell:,}원({orig:,}원) 유지·판매중"+(f"·{arr.group(1)} 도착 {arr.group(2)}%" if arr else "")
        t='12:05'
    elif 'musinsa.com' in x['url']:
        sale=int(re.search(r'"finalPrice":(\d+)',s).group(1))
        orig=int(re.search(r'"normalPrice":(\d+)',s).group(1))
        assert sale==x['price'] and orig==x['was'], (x['id'],sale,orig)
        assert 'InStock' in s
        note=f"무신사 최종 {sale:,}원(정가 {orig:,}원·{round((orig-sale)/orig*100)}%) 유지·재고 있음"
        t='12:05'
    elif 'gmarket' in x['url']:
        gm={
         'new-20261201-20':"G마켓 14,080원(20%, 17,600원) 유지·배송비 3,000원(3만↑ 무료)·CJ·내일 12/15(화) 출발 예정",
         'new-20261201-19':"G마켓 24,510원 쿠폰가(5%, 25,800원) 유지·무료배송(CJ)·평점 4.0(상품평 2)",
         'new-20261201-01':"G마켓 17,070원 쿠폰가(18%, 20,900원) 유지·무료배송(롯데택배)·1매당 13원·오늘출발 마감(내일 출발)·12/16(수) 90%",
         'gmarket-new-01':"G마켓 16,630원(40%, 28,180원) 유지·배송비 3,000원(10만↑ 무료)·CJ·오늘출발 마감(내일 출발 예정)",
        }
        note=gm[x['id']]; t='12:07'
        if x['id']=='new-20261201-01':
            x['condition']="쿠폰가 · 무료배송(롯데택배) · 70매 20팩(1,400매) · 1매당 13원 · 오늘출발 마감(내일 출발) · 12/16(수)까지 90%"
        if x['id']=='gmarket-new-01':
            x['condition']="16,630원 · 배송비 3,000원(100,000원 이상 무료) · 내일 출발 예정 · 12/15(화) 85%"
    else:
        raise SystemExit('unexpected '+x['id'])
    x['sourceNote']=x['sourceNote']+f" · 12/14 {t} 재확인({note} → 유지)"
    x['checked']=f'2026-12-14 {t}'
    upd+=1
print('checked updated',upd)

# ---- 교체 2건 ----
plate={
 "id":"new-20261214-3",
 "name":"유아식판 국내산 PLA 옥수수전분 5구 아기식판",
 "brand":"하우스팁",
 "price":14900,
 "was":25800,
 "disc":42,
 "unitLabel":"","unitValue":None,"unitBase":None,"unitWord":"",
 "badges":[],
 "condition":"배송비 3,000원(40,000원↑ 무료, 제주/도서 3,000원) · 국내산 PLA 5구 식판 · 12/16(수) 이내 도착 99%",
 "source":"오늘의집",
 "sourceNote":"25,800원 → 14,900원(42% 할인) · 리뷰 6(4.8) · 배송비 3,000원(40,000원↑ 무료)·제주/도서산간 3,000원 · 12/16(수) 이내 도착 99% · 2026-12-14 12:06 오늘의집 상품 페이지 확인(판매중·품절 아님)",
 "checked":"2026-12-14 12:06",
 "url":"https://store.ohou.se/goods/2033085",
 "refUrl":"",
 "note":"국내산 옥수수전분(PLA) 5구 유아식판. 2.58만원 → 1.49만원(2026-12-14 12:06 확인). 그로미미 노티드 흡착식판이 16,900원→19,500원으로 올라 이 상품으로 교체.",
 "ages":["infant","toddler"],
 "cat":"유아용품",
 "emoji":"🍽️",
 "image":"https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-355492825690176.jpg?w=1200",
 "addedAt":"2026-12-14T12:06:00+09:00",
}
muffler={
 "id":"new-20261214-4",
 "name":"도톰한 아기 유아 바라클라바 (선물용 쇼핑백 구성 선택가능)",
 "brand":"아띠빠스",
 "price":26900,
 "was":33900,
 "disc":21,
 "unitLabel":"","unitValue":None,"unitBase":None,"unitWord":"",
 "badges":["무료배송"],
 "condition":"무료배송(제주/도서 5,000원) · 아기 바라클라바 · 12/16(수) 이내 도착 99% · 리뷰 11",
 "source":"오늘의집",
 "sourceNote":"33,900원 → 26,900원(21% 할인) · 리뷰 11 · 무료배송(제주/도서산간 5,000원) · 12/16(수) 이내 도착 99% · 2026-12-14 12:07 오늘의집 상품 페이지 확인(판매중·품절 아님)",
 "checked":"2026-12-14 12:07",
 "url":"https://store.ohou.se/goods/3155496",
 "refUrl":"",
 "note":"도톰한 아기 바라클라바, 선물용 쇼핑백 구성 선택 가능. 3.39만원 → 2.69만원(2026-12-14 12:07 확인). 해피프린스 밍크 바라클라바(19,660원)가 17% 할인 종료로 23,800원이 되어 교체.",
 "ages":["infant"],
 "cat":"키즈",
 "emoji":"🧣",
 "image":"https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-318334135328832.jpg?w=1200",
 "addedAt":"2026-12-14T12:07:00+09:00",
}
for i,x in enumerate(d['deals']):
    if x['id']=='ohou-new-02':
        repl_log.append(('ohou-new-02 → '+plate['id'], x['price'], plate['price']))
        d['deals'][i]=plate
    elif x['id']=='cm29-10':
        repl_log.append(('cm29-10 → '+muffler['id'], x['price'], muffler['price']))
        d['deals'][i]=muffler

# ---- 라이브: 11:30 시작 방송 제거 ----
before=len(d['lives'])
rm=[(l['date'],l['time'],l['platform'],l['title'][:30]) for l in d['lives'] if l['date']=='2026-12-14' and l['time'] in ('11:30',)]
d['lives']=[l for l in d['lives'] if not (l['date']=='2026-12-14' and l['time'] in ('11:30',))]
print('lives removed',len(rm)); [print('  -',r) for r in rm]
print('lives',before,'->',len(d['lives']))

d['updatedAt']=TS_NOW
json.dump(d,open(SRC,'w',encoding='utf-8'),ensure_ascii=False,indent=1)

print('replacements',repl_log)
d=json.load(open(SRC,encoding='utf-8'))
print('deals',len(d['deals']),'lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
print('checked dist',sorted(Counter(x['checked'] for x in d['deals']).items()))
print('source dist',Counter(x['source'] for x in d['deals']))
print('future',[x['id'] for x in d['deals'] if x['checked']>'2026-12-14 12:09'])
print('dup ids',[k for k,v in Counter(x['id'] for x in d['deals']).items() if v>1])
print('dup urls',[k for k,v in Counter(x['url'] for x in d['deals']).items() if v>1])
print('lives per date',sorted(Counter(l['date'] for l in d['lives']).items()))
print('today lives',[(l['time'],l['title'][:24]) for l in d['lives'] if l['date']=='2026-12-14'])
print('missing fields',[x['id'] for x in d['deals'] if not all(k in x for k in ('id','name','price','source','checked','url','image'))])
