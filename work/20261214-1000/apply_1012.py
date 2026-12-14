import json, shutil, re, os
from collections import Counter

SRC='deals.json'
TS='2026-12-14 10:12'
shutil.copy(SRC,'work/deals.before.1214_1012.json')
d=json.load(open(SRC,encoding='utf-8'))

targets=[x for x in d['deals'] if x.get('checked','').startswith('2026-12-14 08')]
print('targets',len(targets))

def ohou(s):
    r={}
    m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
    if m: r['orig'],r['sell'],r['sale']=map(int,m.groups())
    r['soldout']='"isSoldOut":true' in s
    m=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
    r['arr']=(m.group(1)+' 도착 '+m.group(2)+'%') if m else ''
    return r
def musinsa(s):
    r={}
    m=re.search(r'"finalPrice":(\d+)',s); r['sale']=int(m.group(1)) if m else None
    m=re.search(r'"normalPrice":(\d+)',s); r['orig']=int(m.group(1)) if m else None
    av=re.search(r'"availability":"https://schema\.org/(\w+)"',s); r['avail']=av.group(1) if av else None
    return r

upd=0
for x in targets:
    if x['source'] in ('G마켓','29CM'): continue
    fp=f"work/20261214-1000/pages/{x['id']}.html"
    s=open(fp,encoding='utf-8').read()
    if 'store.ohou.se' in x['url']: r=ohou(s)
    else: r=musinsa(s)
    if 'store.ohou.se' in x['url']:
        assert r['sell'] is not None, x['id']
        if r['sell']!=x['price'] or r['orig']!=x['was']:
            print('DIFF',x['id'],x['price'],'->',r['sell'],x['was'],'->',r['orig'])
            continue
        note=f"오늘의집 {r['sell']:,}원({r['orig']:,}원) 유지·판매중"+(f"·{r['arr']}" if r['arr'] else '')
    else:
        if r['sale']!=x['price'] or r['orig']!=x['was']:
            print('DIFF',x['id'],x['price'],'->',r['sale'],x['was'],'->',r['orig']); continue
        note=f"무신사 최종 {r['sale']:,}원(정가 {r['orig']:,}원·{round((r['orig']-r['sale'])/r['orig']*100)}%) 유지·재고 있음"
    x['sourceNote']=x['sourceNote']+' · 12/14 10:12 재확인('+note+' → 유지)'
    x['checked']=TS; upd+=1

# G마켓 4건
gm={
 'new-20261201-20':'G마켓 14,080원(20%, 17,600원) 유지·배송비 3,000원(3만↑ 무료)·내일 12/15(화) 출발 예정',
 'new-20261201-19':'G마켓 24,510원 쿠폰가(5%, 25,800원) 유지·무료배송(CJ)',
 'gmarket-new-01':'G마켓 16,630원(40%, 28,180원) 유지·배송비 3,000원(10만↑ 무료)·오늘출발',
}
for x in targets:
    if x['id'] in gm:
        x['sourceNote']=x['sourceNote']+' · 12/14 10:12 재확인('+gm[x['id']]+' → 유지)'
        x['checked']=TS; upd+=1
# 베베앙 물티슈: 쿠폰가 17,900 -> 17,070
for x in d['deals']:
    if x['id']=='new-20261201-01':
        x['price']=17070; x['was']=20900; x['disc']=18
        x['unitValue']=12
        x['condition']='쿠폰가 · 무료배송(롯데택배) · 70매 20팩(1,400매) · 오늘출발 · 12/15(화)까지 90%'
        x['sourceNote']='17,070원 쿠폰가(정가 20,900원·18%: 브랜드쿠폰 1,540원 + G마켓 추가할인 2,290원) · 1매당 12원 · 무료배송(롯데택배) · 상품평 43,403(4.7) · 오늘출발(12시 전)·12/15(화) 90% · 2026-12-14 10:12 G마켓 상품 페이지 확인(17,900원 → 17,070원 인하)'
        x['checked']=TS; upd+=1
        print('PRICE DOWN',x['id'],17070)
# 29CM 1건
for x in targets:
    if x['id']=='cm29-10':
        x['sourceNote']=x['sourceNote']+' · 12/14 10:12 재확인(29CM 23,800원 → 19,660원(17%)·구매 가능 → 유지)'
        x['checked']=TS; upd+=1
print('checked updated',upd)

# 교체: new-20261205-02 부대찌개 16,400 -> 19,900 (가격 인상) -> 아임닭 볶음밥
idx=[i for i,x in enumerate(d['deals']) if x['id']=='new-20261205-02'][0]
old=d['deals'][idx]
print('REPLACE', old['name'], old['price'], '->', '아임닭 닭가슴살 볶음밥 6종 혼합 10팩', 14500)
d['deals'][idx]={
 'id':'new-20261214-2',
 'name':'아임닭 닭가슴살 볶음밥 6종 혼합 10팩',
 'brand':'아임닭',
 'price':14500,
 'was':41000,
 'disc':64,
 'unitLabel':'100g당',
 'unitValue':725,
 'unitBase':1000,
 'unitWord':'g',
 'badges':[],
 'condition':'64% 할인 · 200g×10팩(2kg) · 배송비 3,000원(30,000원↑ 무료) · 12/16(수) 이내 97%',
 'source':'오늘의집',
 'sourceNote':'14,500원(정가 41,000원·64%) · 200g 10팩 2kg · 즉석밥·볶음밥 랭킹 4위 · 리뷰 1,468(4.8) · 배송비 3,000원(3만원↑ 무료) · 12/16(수) 이내 도착 97% · 2026-12-14 10:10 오늘의집 상품 페이지 확인(판매중·품절 아님)',
 'checked':TS,
 'url':'https://store.ohou.se/goods/2067772',
 'refUrl':'',
 'note':'교체사유: 신세계푸드 남해 마늘 부대찌개가 16,400원 → 19,900원(21% 인상)으로 올라, 같은 냉동·간편식 카테고리의 오늘의집 특가로 교체. 닭가슴살 볶음밥 6종 10팩(2kg)으로 아이 밥·야식용.',
 'ages':['family','kids'],
 'cat':'냉동·간편식',
 'emoji':'🍚',
 'image':'https://prs.ohousecdn.com/apne2/any/uploads/productions/v1-360415594545216.jpg?w=1200',
 'addedAt':'2026-12-14T10:12:00+09:00',
}

# 라이브: 10:00 시작 방송 제거
rm=[l['id'] for l in d['lives'] if l['date']=='2026-12-14' and l['time']=='10:00']
before=len(d['lives'])
d['lives']=[l for l in d['lives'] if l['id'] not in rm]
print('lives removed',rm,before,'->',len(d['lives']))

d['updatedAt']='2026-12-14T10:12:00+09:00'
json.dump(d,open(SRC,'w',encoding='utf-8'),ensure_ascii=False,indent=1)

# 검증
d=json.load(open(SRC,encoding='utf-8'))
print('deals',len(d['deals']),'lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
print('checked dist',Counter(x['checked'] for x in d['deals']))
print('source dist',Counter(x['source'] for x in d['deals']))
print('cat dist',Counter(x['cat'] for x in d['deals']))
print('future',[x['id'] for x in d['deals'] if x['checked']>'2026-12-14 10:12'])
print('dup ids',[k for k,v in Counter(x['id'] for x in d['deals']).items() if v>1])
print('lives per date',Counter(l['date'] for l in d['lives']))
