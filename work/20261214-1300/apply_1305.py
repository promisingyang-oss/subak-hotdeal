import json
p='/workspace/subak-hotdeal/deals.json'
d=json.load(open(p,encoding='utf-8'))
t={'curl_ohou_musinsa':'2026-12-14 13:03','cm29':'2026-12-14 13:04','gmarket':'2026-12-14 13:05','kakao':'2026-12-14 13:06'}
n=0
for x in d['deals']:
    if not x.get('checked','').startswith('2026-12-14 11:0'): continue
    src=x['source']
    if src in ('오늘의집','무신사'): x['checked']=t['curl_ohou_musinsa']
    elif src=='29CM': x['checked']=t['cm29']
    elif src=='G마켓': x['checked']=t['gmarket']
    elif src=='카카오톡딜': x['checked']=t['kakao']
    else: raise SystemExit('unexpected '+x['id'])
    n+=1
# page-stated corrections (verified this run)
for x in d['deals']:
    if x['id']=='new-20261201-14':
        x['condition']=x['condition'].replace('12/17(목)까지 96%','12/17(목)까지 97%')
    if x['id']=='new-20261129-37':  # 톡딜 페이지 표기 할인율 13%
        x['disc']=13
d['updatedAt']='2026-12-14T13:06:00+09:00'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('updated',n)
import collections,datetime
print(collections.Counter(x['checked'] for x in d['deals']).most_common(30))
print('future',[x['id'] for x in d['deals'] if x['checked']>'2026-12-14 13:06'])
print('lives',len(d['lives']),'weekend',len(d['weekend']),'gonggu',len(d['gonggu']))
