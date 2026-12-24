# -*- coding: utf-8 -*-
import json, re
W = '/workspace/subak-hotdeal/work/20261224-0900'
cards = json.load(open(W + '/probe_kids.json', encoding='utf-8'))
deals = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))['deals']
have_gid=set(); have_name=set()
for x in deals:
    m = re.search(r'/goods/(\d+)', x['url'])
    if m: have_gid.add(m.group(1))
    have_name.add(re.sub(r'\s+','',x['name']).lower())
INC=['아동','키즈','유아','실내복','잠옷','파자마','상하복','패딩','점퍼','내복','부츠','방한화','실내화','슬리퍼','장화','우비','우산','목도리','장갑','방한모','귀달이','니트','맨투맨','후드집업','조끼','기모팬츠','레깅스','양말','가방','운동화','스니커즈','베스트','수면조끼','털부츠','삭스','모자','볼캡','비니','코트','자켓','재킷','셔츠','티셔츠','바지','원피스','점프수트','세트','욕실화']
EXC=['어른','성인','남성','여성','주방','수납','장난감','식기','그릇','컵','기저귀','물티슈','분유','이유식','침대','매트','의자','책상','커튼','이불','베개','조명','스탠드','액자','화분','장식','트리','오너먼트','선물세트','랜덤박스']
def disc_of(t):
    m=re.search(r'\| (\d+) \| %',t); return int(m.group(1)) if m else 0
def price_of(t):
    ms=re.findall(r'([\d,]+)원',t); return int(ms[0].replace(',','')) if ms else 0
def name_of(t):
    p=t.split('|'); return p[1].strip() if len(p)>1 else t
def brand_of(t):
    return t.split('|')[0].strip()
c=[]
for gid,v in cards.items():
    if gid in have_gid: continue
    t=v['txt']; d=disc_of(t); p=price_of(t); nm=name_of(t)
    if p<1000: continue
    if re.sub(r'\s+','',nm).lower() in have_name: continue
    if not any(k in nm for k in INC) and not any(k in brand_of(t) for k in INC): continue
    if any(k in nm for k in EXC): continue
    c.append((d,p,gid,nm,t))
c.sort(key=lambda x:(-x[0],x[1]))
with open(W+'/cands_kids.tsv','w',encoding='utf-8') as f:
    for d,p,gid,nm,t in c: f.write('%s\t%d\t%d\t%s\n'%(gid,d,p,t))
print(len(c))
for d,p,gid,nm,t in c[:25]:
    print(gid,d,p,nm[:60],'||',t[:160].replace('\n',' '))
