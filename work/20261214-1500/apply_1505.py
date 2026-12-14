import json,re,os,datetime,collections
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
before=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_1500.json',encoding='utf-8'))
def won(n): return format(int(n),',')

# 1) 오늘의집·무신사·29CM: pages/ 에서 자동 판독 (28건)
TIME={'오늘의집':'15:04','무신사':'15:04','29CM':'15:04'}
res=collections.Counter()
for x in D['deals']:
    if x['checked'] not in ('2026-12-14 13:03','2026-12-14 13:04','2026-12-14 13:05','2026-12-14 13:06'): continue
    if x['source'] not in ('오늘의집','무신사','29CM'): continue
    fp='/workspace/subak-hotdeal/work/20261214-1500/pages/%s.html'%x['id']
    if not os.path.exists(fp) or os.path.getsize(fp)<20000:
        print('SKIP',x['id']); continue
    s=open(fp,encoding='utf-8').read()
    if x['source']=='오늘의집':
        m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
        orig,sell=int(m.group(1)),int(m.group(2))
        sold='"isSoldOut":true' in s
        m2=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
        arr=(m2.group(1)+' '+m2.group(2)+'%') if m2 else ''
        ok = sell==x['price'] and orig==x['was'] and not sold
        note=f"12/14 15:04 재확인(오늘의집 판매가 {won(sell)}원(정가 {won(orig)}원) 유지·판매중" + (f"·{arr} 이내 도착" if arr else '') + " → 유지)"
        if not ok: print('!!! 오늘의집 변동',x['id'],x['price'],x['was'],'->',sell,orig,sold)
    elif x['source']=='무신사':
        m=re.search(r'"finalPrice":(\d+)',s); sell=int(m.group(1))
        m=re.search(r'"normalPrice":(\d+)',s); orig=int(m.group(1))
        av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); avail=av.group(1) if av else '?'
        ok = sell==x['price'] and orig==x['was'] and avail=='InStock'
        note=f"12/14 15:04 재확인(무신사 최종 {won(sell)}원(정가 {won(orig)}원·{round(100*(orig-sell)/orig)}%) 유지·재고 있음 → 유지)"
        if not ok: print('!!! 무신사 변동',x['id'],x['price'],x['was'],'->',sell,orig,avail)
    else:
        m=re.search(r'"offers":\{[^}]*?"price":(\d+)',s); sell=int(m.group(1))
        av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); avail=av.group(1) if av else '?'
        ok = sell==x['price'] and avail=='InStock'
        note=f"12/14 15:04 재확인(29CM 판매가 {won(sell)}원(정가 {won(x['was'])}원) 유지·재고 있음 → 유지)"
        if not ok: print('!!! 29CM 변동',x['id'],x['price'],'->',sell,avail)
    x['sourceNote']=x['sourceNote']+' · '+note
    x['checked']='2026-12-14 '+TIME[x['source']]
    res[x['source']]+=1
print('auto',dict(res))

# 2) 무신사 브라우저 확인 2건 (curl 403)
MUS={
 'new-20261214-1':('15:05','12/14 15:05 재확인(무신사 최종 29,910원(정가 60,000원·50%) 유지·구매 가능(내일 발송 예정)·도착 예정 12/17(목) 99% → 유지)'),
 'new-20261201-07':('15:05','12/14 15:05 재확인(무신사 최종 12,900원(정가 21,000원·39%) 유지·구매 가능·내일(화) 발송 예정 → 유지)'),
}
# 3) G마켓 4건(web_fetch 3·브라우저 1) + 카카오톡딜 1건(web_fetch)
MAN={
 'new-20261205-04':('15:05','12/14 15:05 재확인(탑텐키즈 공용 경량 점퍼 20,720원(정가 79,900원·74%) 유지·무료배송(한진)·내일 12/15(화) 출발 예정·12/16(수)까지 93% → 유지)'),
 'new-20261201-14':('15:06','12/14 15:06 재확인(G마켓 21,200원 쿠폰가(20%, 26,500원) 유지·무료배송(한진)·오늘출발 마감(내일 출발 예정)·12/17(목) 98% → 유지)'),
 'new-20261129-32':('15:06','12/14 15:06 재확인(G마켓 12,760원 쿠폰가(12%, 14,500원) 유지·무료배송(CJ)·오늘출발 마감(내일 출발 예정)·12/16(수) 96% → 유지)'),
 'new-20261129-12':('15:06',"12/14 15:06 재확인(세척사과 5kg **11,990원**(기준가 14,100원·14%)로 인하(종전 12,920원/15,200원)·'30일 내 가장 저렴한 가격' 표기·무료배송(CJ)·12/17(목) 출발 예정·12/19(토) 97% → 가격 인하 반영)"),
 'new-20261129-37':('15:07','12/14 15:07 재확인(카카오톡딜 28,500원~(13%, 33,000원) 유지·판매중·무료배송·후기 4.0(28)·20명 구경중 → 유지)'),
}
for x in D['deals']:
    if x['id'] in MUS:
        tm,note=MUS[x['id']]
        x['sourceNote']=x['sourceNote']+' · '+note
        x['checked']='2026-12-14 '+tm
        if x['id']=='new-20261214-1':
            x['condition']=x['condition'].replace('12/16(수) 도착 99%','12/17(목) 도착 99%')
    if x['id'] in MAN:
        tm,note=MAN[x['id']]
        x['sourceNote']=x['sourceNote']+' · '+note
        x['checked']='2026-12-14 '+tm
        if x['id']=='new-20261129-12':
            x['price']=11990; x['was']=14100; x['disc']=15
            x['condition']='11,990원 · 무료배송(CJ) · 5kg · 12/17(목) 출발 예정 · 12/19(토)까지 97% · 제주/도서 99,000원'

now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:00+09:00')
print('updatedAt',D['updatedAt'])
for k in ('weekend','gonggu'):
    print(k,len(D[k]),'same' if D[k]==before[k] else 'CHANGED!!')
for k in ('weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt'):
    print(k,'same' if D.get(k)==before.get(k) else 'CHANGED!!')
print('deals',len(D['deals']),'lives',len(D['lives']))
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('checked counts',collections.Counter(x['checked'] for x in D['deals']))
