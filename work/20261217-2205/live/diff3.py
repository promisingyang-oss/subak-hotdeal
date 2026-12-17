import json,re,datetime
KST=datetime.timezone(datetime.timedelta(hours=9))
now=datetime.datetime.now(KST)
d=json.load(open('../../../deals.json'))
lives=d['lives']
have_urls={l['url'] for l in lives}
have_ids=set()
for u in have_urls:
    m=re.search(r'livebridge/(\d+)',u) or re.search(r'/live/(\d+)',u)
    if m: have_ids.add(m.group(1))

KW=['키즈','아기','유아','아동','베이비','baby','분유','이유식','기저귀','물티슈','완모','젖병','수유','육아','어린이','주니어','아가','간식','과일','식품','먹거리','정육','수산','채소','김치','반찬','유제품','우유','주스','음료','커피','빵','디저트','건강','홍삼','유산균','영양','밥','요리','밀키트','장보기','마트','컬리','푸드','food','먹방','제철','딸기','귤','감귤','사과','배','고구마','떡','한우','돼지','닭','계란','생선','새우','오징어','견과','차','티','캔디','초콜릿','젤리','과자','시리얼','토이','장난감','완구','옷','의류','패딩','신발','양말','내의','문구','학용품','가방','침구','욕실','세제','생활','가전','주방','이불','매트','유모차','카시트','이동','수납','인테리어']
re_pat=re.compile('|'.join(KW),re.I)

def rel(title, prods):
    t=title+' '+' '.join(prods)
    return bool(re_pat.search(t))

print('=== NAVER ===')
nv=json.load(open('nv_timeline_2205.json'))
cands=[]
for k,v in sorted(nv.items()):
    for it in v:
        b=it.get('broadcast') or {}
        bid=str(b.get('id'))
        if bid in have_ids: continue
        esd=b.get('expectedStartDate')  # yyyymmddHHMM
        if not esd: continue
        dt=datetime.datetime.fromisoformat(esd).replace(tzinfo=KST)
        if dt<=now: continue
        prods=[]
        for p in (it.get('broadcasts') or []):
            pass
        title=b.get('title') or ''
        subs=[]
        for key in ('name','displayName'):
            pass
        cands.append((dt,'네이버 쇼핑라이브',bid,title,b))
for dt,pl,bid,title,b in sorted(cands):
    print(dt.strftime('%m/%d %H:%M'),pl,bid,'|',title[:80],'| rel' if rel(title,[]) else '| --')
print(len(cands))
print('=== KAKAO ===')
kk=json.load(open('kk_cal_2205.json'))
cc=[]
for key,v in kk.items():
    if not key.endswith('_ALL'): continue
    for c in v.get('contents') or []:
        cid=str(c.get('liveContentId'))
        if cid in have_ids: continue
        ls=c.get('liveStartAt')
        if not ls: continue
        dt=datetime.datetime.strptime(ls,'%Y%m%d%H%M%S').replace(tzinfo=KST)
        if dt<=now: continue
        prods=[p.get('name') or '' for p in (c.get('mainProducts') or [])]
        st=c.get('liveStatus')
        cc.append((dt,cid,c.get('displayTitle','').replace('\n',' / '),st,prods,c.get('landingUrl')))
seen=set()
for dt,cid,title,st,prods,url in sorted(cc):
    if cid in seen: continue
    seen.add(cid)
    print(dt.strftime('%m/%d %H:%M'),'카카오',cid,st,'|',title[:70],'|',(' '.join(prods))[:60],'| rel' if rel(title,prods) else '| --')
print(len(seen))
