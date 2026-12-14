import json, re, os, datetime, collections

P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
before=json.load(open('/workspace/subak-hotdeal/work/deals.before.1214_1400.json',encoding='utf-8'))

def won(n): return format(n,',')

# 1) 오늘의집·무신사: pages/ 에서 확인된 25건
STRONG={}  # id -> note text
for x in D['deals']:
    if x['checked'] not in ('2026-12-14 12:05','2026-12-14 12:06','2026-12-14 12:07'): continue
    fp='/workspace/subak-hotdeal/work/20261214-1400/pages/%s.html'%x['id']
    if x['source'] in ('오늘의집','무신사'):
        if not os.path.exists(fp) or os.path.getsize(fp)<20000:
            print('SKIP nopage',x['id']); continue
        s=open(fp,encoding='utf-8').read()
        if x['source']=='오늘의집':
            m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
            orig,sell=(m.group(1),m.group(2)) if m else (None,None)
            sold='"isSoldOut":true' in s
            ok = m and int(sell)==x['price'] and int(orig)==x['was'] and not sold
            note=f"12/14 14:04 재확인(오늘의집 판매가 {won(int(sell))}원(정가 {won(int(orig))}원) 유지·판매중 → 유지)" if ok else f"12/14 14:04 재확인(오늘의집 판매가 {sell}·정가 {orig}·품절 {sold})"
            if not ok: print('!!! 오늘의집 변동', x['id'], x['price'], x['was'], '->', sell, orig, sold)
        else:
            m=re.search(r'"finalPrice":(\d+)',s); sell=int(m.group(1)) if m else None
            m=re.search(r'"normalPrice":(\d+)',s); orig=int(m.group(1)) if m else None
            av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); avail=av.group(1) if av else '?'
            ok = sell==x['price'] and orig==x['was'] and avail=='InStock'
            note=f"12/14 14:04 재확인(무신사 최종 {won(sell)}원(정가 {won(orig)}원·{round(100*(orig-sell)/orig)}%) 유지·재고 있음 → 유지)" if ok else f"12/14 14:04 재확인(무신사 {sell}·정가 {orig}·{avail})"
            if not ok: print('!!! 무신사 변동', x['id'], x['price'], x['was'], '->', sell, orig, avail)
        x['sourceNote']=x['sourceNote']+' · '+note
        x['checked']='2026-12-14 14:04'
        STRONG[x['id']]=note

# 2) G마켓: 브라우저로 직접 확인한 4건
GM={
 'new-20261201-20': ('14:06', '델리 파스텔 세라믹 이유식 가위 14,080원(정가 17,600원·20%) 유지·구매 가능·배송비 3,000원(30,000원↑ 무료)·내일 12/15(화) 출발 → 유지'),
 'new-20261201-19': ('14:06', "'짱죽 실온 이유식 골고루 8팩 세트' 쿠폰가 24,510원(정가 25,800원·5%) 유지·구매 가능·무료배송(CJ) → 유지"),
 'new-20261201-01': ('14:06', '베베앙 로얄 플러스 물티슈 70매 20팩 쿠폰가 16,990원(정가 20,900원·18%) 확인 → 17,070원에서 80원 인하(페이지 \"오늘 820원 저렴해졌어요\")·무료배송(롯데택배)·1매당 13원·오늘출발 마감(내일 출발)·12/16(수)까지 90% 유지'),
 'gmarket-new-01': ('14:06', '유아식 식판 세트 16,630원(정가 28,180원·40%) 유지·구매 가능·배송비 3,000원(100,000원↑ 무료)·오늘출발 마감(내일 출발 예정) → 유지'),
}
for x in D['deals']:
    if x['id'] in GM:
        tm,note=GM[x['id']]
        x['sourceNote']=x['sourceNote']+' · 12/14 '+note
        x['checked']='2026-12-14 '+tm
        if x['id']=='new-20261201-01':
            x['price']=16990
            x['disc']=round(100*(20900-16990)/20900)
            x['condition']=x['condition'].replace('쿠폰가 · 무료배송(롯데택배)','쿠폰가 · 무료배송(롯데택배)')
    if x['id']=='gmarket-new-01':
        x['condition']='16,630원 · 배송비 3,000원(100,000원 이상 무료) · 오늘출발 마감(내일 출발 예정)'

now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:00+09:00')

# 보존 확인
for k in ('weekend','gonggu'):
    print(k, len(D[k]), 'same' if D[k]==before[k] else 'CHANGED!!')
for k in ('weekendNote','gongguNote','weekendUpdatedAt','gongguUpdatedAt','gongguLinkCheckedAt'):
    print(k, 'same' if D.get(k)==before.get(k) else 'CHANGED!!')

json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('updatedAt',D['updatedAt'])
print('checked dist', collections.Counter(x['checked'] for x in D['deals']).most_common(8))
print('deals',len(D['deals']),'lives',len(D['lives']))
for x in D['deals']:
    if x['id'] in ('new-20261201-01','gmarket-new-01'):
        print(json.dumps({k:x[k] for k in ('id','name','price','was','disc','condition','checked','sourceNote')},ensure_ascii=False,indent=1))
