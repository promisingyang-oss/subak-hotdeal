import json, os, re, datetime, shutil
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
os.chdir('/workspace/subak-hotdeal/work/20261214-1600')

gm_notes={
 'new-20261201-20':'14,080원(17,600원·20%) 유지·배송비 3,000원(3만↑ 무료)·CJ·내일 12/15(화) 출발 예정 → 유지',
 'new-20261201-19':'24,510원 쿠폰가(25,800원·5%) 유지·무료배송(CJ) → 유지',
 'new-20261201-01':'16,990원 쿠폰가(20,900원·18%) 유지·무료배송(롯데택배)·1매당 13원·오늘출발 마감(내일 출발)·12/16(수)까지 90% → 유지',
 'gmarket-new-01':'16,630원(28,180원·40%) 유지·배송비 3,000원(10만↑ 무료)·오늘출발 마감(내일 출발)·12/16(수) 81% → 유지',
}
def ohou_deliv(fid):
    s=open(f'pages/{fid}.html').read()
    m=re.search(r'>(\d\d/\d\d\(.\))</span> 이내 도착 예정 <b[^>]*>(\d+)',s)
    return f"· {m.group(1)} 이내 도착 {m.group(2)}%" if m else ""

targets=[x for x in D['deals'] if x['checked'] in ('2026-12-14 14:04','2026-12-14 14:06')]
assert len(targets)==29
n_ohou=n_mu=n_gm=0
for x in targets:
    fid=x['id']
    if x['source']=='오늘의집':
        s=open(f'pages/{fid}.html').read()
        m=re.search(r'"price":\{"regularPrice":(\d+),"sellingPrice":(\d+)',s)
        so=re.search(r'"isSoldOut":(true|false)',s)
        assert m and m.group(2)==str(x['price']) and m.group(1)==str(x['was']), (fid,m.groups(),x['price'],x['was'])
        assert so and so.group(1)=='false', fid
        note=f"· 12/14 16:05 재확인(오늘의집 판매가 {x['price']:,}원(정가 {x['was']:,}원) 유지·판매중{ohou_deliv(fid)} → 유지)"
        x['sourceNote']=x['sourceNote'].rstrip()+' '+note
        x['checked']='2026-12-14 16:05'; n_ohou+=1
    elif x['source']=='무신사':
        s=open(f'pages/{fid}.html').read()
        gp=re.search(r'"goodsPrice":\{"salePrice":(\d+),"normalPrice":(\d+),"discountRate":(\d+)',s)
        assert gp and gp.group(2)==str(x['was']), (fid,gp.groups() if gp else None,x['was'])
        assert f'"finalPrice":{x["price"]}' in s or f'"couponPrice":{x["price"]}' in s, fid
        assert '"availability":"https://schema.org/InStock"' in s and '"isSoldOut":true' not in s, fid
        disc=round(100-100*x['price']/x['was'])
        note=f"· 12/14 16:05 재확인(무신사 최종 {x['price']:,}원(정가 {x['was']:,}원·{disc}%) 유지·재고 있음 → 유지)"
        x['sourceNote']=x['sourceNote'].rstrip()+' '+note
        x['checked']='2026-12-14 16:05'; n_mu+=1
    elif x['source']=='G마켓':
        note='· 12/14 16:06 재확인(G마켓 '+gm_notes[fid]+')'
        assert note.endswith('→ 유지)'), note
        x['sourceNote']=x['sourceNote'].rstrip()+' '+note
        x['checked']='2026-12-14 16:06'; n_gm+=1
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
D['updatedAt']=now.replace(microsecond=0).isoformat()
json.dump(D,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ohou',n_ohou,'musinsa',n_mu,'gmarket',n_gm,'updatedAt',D['updatedAt'])
print('deals',len(D['deals']),'lives',len(D['lives']),'weekend',len(D['weekend']),'gonggu',len(D['gonggu']))
