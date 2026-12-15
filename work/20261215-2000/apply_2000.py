import json, datetime, copy
P='/workspace/subak-hotdeal/deals.json'
D=json.load(open(P,encoding='utf-8'))
BEFORE=json.load(open('/workspace/subak-hotdeal/work/20261215-2000/deals.before.json',encoding='utf-8'))
now=datetime.datetime.now()
STAMP=now.strftime('%Y-%m-%d %H:%M')
T='2026-12-15 18:15'
targets=[x for x in D['deals'] if x.get('checked')==T]
assert len(targets)==34, len(targets)

ohou_arr={
 'new-20261205-01':'12/17(목) 90%','new-20261214-2':'12/17(목) 97%','new-20261205-03':'12/17(목) 96%',
 'new-20261129-20':'12/17(목) 88%','new-20261129-06':'12/17(목) 99%','new-20261129-02':'12/17(목) 86%',
 'ohou-new-13':'12/21(월) 92%','ohou-new-12':'12/17(목) 99%','ohou-new-07':'12/17(목) 94%',
 'ohou-new-04':'12/17(목) 92%','ohou-new-03':'12/17(목) 80%','new-20261214-3':'12/17(목) 99%',
 'ohou-new-01':'12/17(목) 87%','new-20261214-4':'12/17(목) 99%','meokkaebi-02':'12/18(금) 91%',
 'meokkaebi-01':'12/17(목) 94%',
}
gm_extra={
 'new-20261215-3':'·무료배송(피앤지 스타배송)·내일(12/16) 도착보장',
 'new-20261201-20':'·배송비 3,000원(3만원↑ 무료)·내일(12/16) 출발 예정',
 'new-20261201-19':'·무료배송(CJ)·판매중',
 'new-20261201-14':'·무료배송(한진)·오늘출발 마감(내일 출발)·12/18(금) 85%',
 'new-20261201-01':'·무료배송(롯데)·오늘출발 마감(내일 출발)·12/17(목) 90%',
 'new-20261129-32':'·무료배송(CJ)·오늘출발 마감(내일 출발)·12/17(목) 96%',
 'new-20261129-12':'·무료배송(CJ)·12/18(금) 출발·12/21(월) 97%',
 'gmarket-new-01':'·배송비 3,000원(10만원↑ 무료)·오늘출발 마감(내일 출발)·12/18(금) 87%',
 'new-20261214-5':'·무료배송(CJ)·12/17(목) 출발·12/18(금) 87%',
}
ms_extra={
 'new-20261215-1':'·최저가 도전가·후기 9(평점 5.0)',
 'new-20261203-05':'·총 34,320원(쿠폰가 35,700원 + 즉시할인 1,380원)·후기 6',
 'new-20261210-1':'·후기 4.3(4)',
 'new-20261207-03':'·쿠폰적용가·후기 5(5)',
}
kept=[]; missing=[]
for x in targets:
    p,w,d=x['price'],x['was'] or 0,x['disc']
    if x['source']=='오늘의집':
        s=f"오늘의집 판매가 {p:,}원(정가 {w:,}원·{d}%) 유지·품절 아님·판매중"
        e=f"·{ohou_arr[x['id']]} 도착 예정" if x['id'] in ohou_arr else ''
    elif x['source']=='무신사':
        s=f"무신사 {p:,}원(정가 {w:,}원·{d}%) 유지·재고 있음"
        e=ms_extra.get(x['id'],'')
    elif x['source']=='G마켓':
        s=f"G마켓 쿠폰가 {p:,}원(기존가 {w:,}원·{d}%) 유지·판매중"
        e=gm_extra.get(x['id'],'')
    else:
        missing.append(x['id']); continue
    x['sourceNote']=x['sourceNote']+f" · 12/15 {STAMP[11:]} 재확인({s}{e})"
    x['checked']=STAMP
    kept.append(x['id'])
assert not missing, missing

# ── lives: 시작한 방송 제거 (19:30 트위스트앤드링크, 20:00 엘빈즈)
removed=[]
keep=[]
for l in D['lives']:
    if l['id'] in ('lv-20261215-309','lv-20261215-311'):
        removed.append(l['id']); continue
    keep.append(l)
D['lives']=keep

# ── lives: 신규 1 (오늘 20:30 컬리x사과)
new_lv={
 "id":"lv-20261215-312","date":"2026-12-15","time":"20:30","platform":"네이버 쇼핑라이브",
 "title":"[컬리x사과] 지금 가장 맛있는 햇사과 ~35%할인",
 "tag":"🍎부사 햇사과 최대 35% 할인 · 알림받기 쿠폰",
 "note":"컬리N마트 라이브 — 고랭지 햇 부사·시나노골드 등 제철 사과 모아 최대 35% 할인 · 방송알림 설정 시 쿠폰 지급 · 12월 15일 오후 8시 30분 라이브 시작(방송 페이지)",
 "url":"https://shoppinglive.naver.com/livebridge/2123614",
 "image":"https://g-selected.pstatic.net/MjAyNjEyMDdfMjQ3/MDAxNzk2NjI3Njk3MDI0.UfW0HGOEsNB1sZyFqm8XLmIZJLOgi8VXo31kbwC7K5kg.3mSXyafDJXRVVCcg14QmybnTxvOd8vKaYAmAptHW6Ecg.PNG/image.png?type=w600_q90"
}
have={l['id'] for l in D['lives']}
if new_lv['id'] not in have:
    D['lives'].append(new_lv)
D['lives'].sort(key=lambda y:(y['date'],y['time']))

D['updatedAt']=now.strftime('%Y-%m-%dT%H:%M:%S+09:00')
# 불변 확인
for k in ('weekend','weekendNote','weekendUpdatedAt','gonggu','gongguNote','gongguUpdatedAt','gongguLinkCheckedAt'):
    assert D[k]==BEFORE[k], k
assert len(D['deals'])==100
ids=[x['id'] for x in D['deals']]; assert len(ids)==len(set(ids))
lids=[l['id'] for l in D['lives']]; assert len(lids)==len(set(lids))
tri=[(l['date'],l['time'],l['title']) for l in D['lives']]; assert len(tri)==len(set(tri))
json.dump(D, open(P,'w'), ensure_ascii=False, indent=1)
print('stamp',STAMP,'kept',len(kept),'removed_lives',removed,'lives',len(D['lives']),'updatedAt',D['updatedAt'])
