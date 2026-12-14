import json, shutil, re
from collections import Counter

SRC='deals.json'
shutil.copy(SRC,'work/deals.before.1214_1100.json')
d=json.load(open(SRC,encoding='utf-8'))
TS='2026-12-14 11:06'
by={x['id']:x for x in d['deals']}

targets=[x for x in d['deals'] if x.get('checked')=='2026-12-14 09:06']
print('targets',len(targets))

# --- 오늘의집 / 무신사 / 29CM (curl_cffi 페이지 확인) ---
upd=0
for x in targets:
    if x['source'] in ('G마켓','카카오톡딜'):
        continue
    fp=f"work/20261214-1100/pages/{x['id']}.html"
    s=open(fp,encoding='utf-8').read()
    if 'store.ohou.se' in x['url']:
        m=re.search(r'"regularPrice":(\d+),"sellingPrice":(\d+),"salePrice":(\d+)',s)
        orig,sell,_=map(int,m.groups())
        assert sell==x['price'] and (x['was'] is None or orig==x['was']), (x['id'],sell,orig)
        assert '"isSoldOut":true' not in s
        arr=re.search(r'(\d+/\d+\([월화수목금토일]\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
        note=f"오늘의집 {sell:,}원({orig:,}원) 유지·판매중"+(f"·{arr.group(1)} {arr.group(2)}%" if arr else "")
        t='11:04'
    elif 'musinsa.com' in x['url']:
        sale=int(re.search(r'"finalPrice":(\d+)',s).group(1))
        orig=int(re.search(r'"normalPrice":(\d+)',s).group(1))
        assert sale==x['price'] and orig==x['was'], (x['id'],sale,orig)
        assert 'InStock' in s
        note=f"무신사 최종 {sale:,}원(정가 {orig:,}원·{round((orig-sale)/orig*100)}%) 유지·재고 있음"
        t='11:04'
    elif '29cm.co.kr' in x['url']:
        sale=int(re.search(r'"offers":\{[^}]*?"price":(\d+)',s).group(1))
        assert sale==x['price'], (x['id'],sale)
        assert 'InStock' in s
        note=f"29CM {sale:,}원 유지·구매 가능"
        t='11:04'
    else:
        raise SystemExit('unexpected '+x['id'])
    x['sourceNote']=x['sourceNote']+f" · 12/14 {t} 재확인({note} → 유지)"
    x['checked']=f'2026-12-14 {t}'
    upd+=1

# --- G마켓 4건 (브라우저 확인) ---
gm={
 'new-20261205-04':("G마켓 20,720원 쿠폰가(74%, 79,900원) 유지·무료배송(한진)·내일 12/15(화) 출발 예정·12/16(수) 93%",None),
 'new-20261201-14':("G마켓 21,200원 쿠폰가(20%, 26,500원) 유지·무료배송(한진)·오늘출발(15시 전 주문)·12/17(목) 96%",
                    "쿠폰가 · 무료배송(한진) · 오늘출발(15시 전) · 12/17(목)까지 96%"),
 'new-20261129-32':("G마켓 12,760원 쿠폰가(12%, 14,500원) 유지·무료배송(CJ)·오늘출발 마감→내일 출발·12/16(수) 96%",
                    "쿠폰가 · 무료배송(CJ) · 1.4kg × 2봉 · 오늘출발 마감(내일 출발) · 12/16(수)까지 96%"),
 'new-20261129-12':("G마켓 12,920원(15%, 15,200원) 유지·무료배송(CJ)·12/17(목) 출발 예정·12/19(토) 97%·'평소보다 390원 저렴' 표기",None),
}
for x in targets:
    if x['id'] in gm:
        note,cond=gm[x['id']]
        x['sourceNote']=x['sourceNote']+f" · 12/14 11:06 재확인({note} → 유지)"
        x['checked']='2026-12-14 11:06'
        if cond: x['condition']=cond
        upd+=1

# --- 카카오톡딜 1건 ---
for x in targets:
    if x['id']=='new-20261129-37':
        x['sourceNote']=x['sourceNote']+" · 12/14 11:05 재확인(카카오톡딜 28,500원~(13%, 33,000원) 유지·판매중·무료배송·누적구매 819 → 유지)"
        x['checked']='2026-12-14 11:05'
        upd+=1
print('checked updated',upd)

# --- 라이브: 11시 현재 이미 시작한 10:30·11:00 방송 제거 ---
before=len(d['lives'])
rm=[(l['date'],l['time'],l['platform'],l['title']) for l in d['lives']
    if l['date']=='2026-12-14' and l['time'] in ('10:30','11:00')]
d['lives']=[l for l in d['lives'] if not (l['date']=='2026-12-14' and l['time'] in ('10:30','11:00'))]
print('lives removed',len(rm))
for r in rm: print('  -',r)
print('lives',before,'->',len(d['lives']))

d['updatedAt']='2026-12-14T11:06:00+09:00'
json.dump(d,open(SRC,'w',encoding='utf-8'),ensure_ascii=False,indent=1)

# 검증
d=json.load(open(SRC,encoding='utf-8'))
print('deals',len(d['deals']),'lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
print('checked dist',sorted(Counter(x['checked'] for x in d['deals']).items()))
print('source dist',Counter(x['source'] for x in d['deals']))
print('future',[x['id'] for x in d['deals'] if x['checked']>'2026-12-14 11:06'])
print('dup ids',[k for k,v in Counter(x['id'] for x in d['deals']).items() if v>1])
print('lives per date',sorted(Counter(l['date'] for l in d['lives']).items()))
print('today lives',[(l['time'],l['title'][:20]) for l in d['lives'] if l['date']=='2026-12-14'])
