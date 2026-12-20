# -*- coding: utf-8 -*-
import json, math, re
W='/workspace/subak-hotdeal/work/20261220-1100'
oh=json.load(open(W+'/verify_ohou.json',encoding='utf-8'))
v29=json.load(open(W+'/verify29.json',encoding='utf-8'))
imgs=json.load(open(W+'/imgcheck.json',encoding='utf-8'))
CHECKED="2026-12-20 11:12"
ADDED="2026-12-20T11:10:00+09:00"
D=[]
seq=0
def nid():
    global seq; seq+=1; return f"new-20261220-a{seq}"

def plain(cat, ages, emoji, name, brand, price, was, disc, badges, condition, source, sourceNote, url, image, note, gid=None):
    # verify against live data
    if source=='오늘의집':
        r=oh[gid]
        assert r['price']==price, (gid,r['price'],price)
        assert r['listPrice']==was, (gid,r['listPrice'],was)
        assert not r['isSoldOut'] and r['isBuyable'], gid
        assert r.get('ogimg')==image or imgs.get('ohou_'+gid,{}).get('url')==image, (gid,image)
    elif source=='29CM':
        r=v29[gid]
        assert r['visPrice']==price, (gid,r['visPrice'],price)
    assert was>price and abs(disc - (1-price/was)*100) <= 1.05, (name,was,price,disc,(1-price/was)*100)
    return dict(id=nid(), name=name, brand=brand, price=price, was=was, disc=disc,
        unitLabel="", unitValue=None, unitBase=None, unitWord="",
        badges=badges, condition=condition, source=source, sourceNote=sourceNote,
        checked=CHECKED, url=url, refUrl="", note=note, ages=ages, cat=cat, emoji=emoji, image=image, addedAt=ADDED)

def unit_item(cat, ages, emoji, name, brand, price, was, disc, ulabel, uval, ubase, uword, badges, condition, source, sourceNote, url, image, note, gid):
    r=oh[gid]
    assert r['price']==price and r['listPrice']==was and not r['isSoldOut'] and r['isBuyable'], gid
    assert was>price and abs(disc - (1-price/was)*100) <= 1.05, (name,disc,(1-price/was)*100)
    return dict(id=nid(), name=name, brand=brand, price=price, was=was, disc=disc,
        unitLabel=ulabel, unitValue=uval, unitBase=ubase, unitWord=uword,
        badges=badges, condition=condition, source=source, sourceNote=sourceNote,
        checked=CHECKED, url=url, refUrl="", note=note, ages=ages, cat=cat, emoji=emoji, image=image, addedAt=ADDED)

K=["kids"]; IT=["infant","toddler"]

# ============ 키즈 20 (a1~a20) ============
# --- 29CM (9) ---
def c29(pid, disp, was, disc, badges, condition, note, emoji='🧥', ages=K, cat='키즈'):
    r=v29[pid]
    nm=r['name']; b=r['brand']
    if b.replace(' ','').endswith('키즈') and nm.startswith('키즈 '): nm=nm[3:]
    name = nm if nm.replace(' ','').startswith(b.replace(' ','')) else f"{b} {nm}"
    sn = (f"2026-12-20 11:12 29CM 상품 페이지 확인 · {was:,}원 → {disp:,}원({disc}%)" +
          (" · 상품 쿠폰 적용 표시가" if r.get('couponType')=='PRODUCT_SINGLE_COUPON' else " · 장바구니 쿠폰 적용 표시가" if r.get('couponType')=='CART_SINGLE_COUPON' else "") +
          f" · 재고 있음(InStock)" + (f" · 리뷰 {r['reviews']}({float(r['rating']):.1f})" if r.get('reviews') else "") +
          " · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록")
    url=f"https://www.29cm.co.kr/products/{pid}"
    return plain(cat, ages, emoji, name, r['brand'], disp, was, disc, badges, condition, "29CM", sn, url, r['image'], note, gid=pid)

D.append(c29('4236191', 8400, 35000, 76, ["클리어런스","조건부 무료배송"],
 "클리어런스 · 35,000 → 8,400원(76%) · 배송비 3,000원(5만원 이상 무료배송) · 제주/도서 3,000원 추가 · 리뷰 7(5.0) · 사이즈 90~150",
 "국내생산 소프킨 프레첼 원단 키즈 실내복 세트. 76% 클리어런스, 리뷰 7(5.0).", emoji='🌙'))
D.append(c29('4327895', 65000, 159000, 59, ["무료배송"],
 "159,000 → 65,000원(59%) · 무료배송(제주/도서 5,000원 추가) · 사이즈 120~150",
 "컬럼비아 키즈 소프트 미드 패딩점퍼(모스). 59% 할인·무료배송.", emoji='🧥'))
D.append(c29('4144972', 33900, 77800, 56, ["클리어런스","조건부 무료배송"],
 "클리어런스 · 77,800 → 33,900원(56%) · 배송비 3,000원(5만원 이상 무료배송) · 제주/도서 3,000원 추가 · 리뷰 2(5.0) · 2벌 세트",
 "오프아워 버터크림 키즈 긴팔 잠옷 2SET. 56% 클리어런스.", emoji='🌙'))
D.append(c29('4309995', 39870, 79000, 50, ["무료배송"],
 "79,000 → 39,870원(장바구니 쿠폰 적용가·50%) · 무료배송(제주/도서 3,000원 추가) · 사이즈 120~160",
 "예일키즈 핸섬댄 경량 패딩 점퍼. 장바구니 쿠폰 적용 50% 할인.", emoji='🧥'))
D.append(c29('4261167', 55590, 109000, 49, ["무료배송"],
 "109,000 → 55,590원(49%) · 무료배송(제주/도서 3,000원 추가) · 리뷰 3(4.5) · 사이즈 190~240 · 일부 사이즈(230·240) 품절",
 "커버낫키즈 커버 퍼그 부츠 블랙. 49% 할인·무료배송.", emoji='🥾'))
D.append(c29('3880805', 21680, 39800, 46, ["클리어런스","조건부 무료배송"],
 "클리어런스 · 39,800 → 21,680원(46%) · 배송비 3,000원(6만원 이상 무료배송) · 제주/도서 5,000원 추가 · 리뷰 3(4.5) · 사이즈 70~85",
 "엠엠즈 Daymood 데이무드 슬릭핏 키즈 주니어 오픈 잠옷. 46% 클리어런스.", emoji='🌙'))
D.append(c29('4260291', 12900, 23000, 44, ["조건부 무료배송"],
 "23,000 → 12,900원(44%) · 배송비 2,500원(10,000원 이상 무료배송) · 제주/도서 1,000원 추가 · 사이즈 100~140 · 일부 사이즈 품절",
 "오즈키즈 부들푸들 실내복 상하복 세트. 44% 할인.", emoji='🌙'))
D.append(c29('4307980', 31250, 47000, 34, ["조건부 무료배송"],
 "47,000 → 31,250원(34%) · 배송비 2,500원(10,000원 이상 무료배송) · 제주/도서 1,000원 추가",
 "오즈키즈 구름데이 경량 패딩 점퍼. 34% 할인.", emoji='🧥'))
D.append(c29('4372182', 24900, 34000, 27, ["조건부 무료배송"],
 "34,000 → 24,900원(27%) · 배송비 2,500원(10,000원 이상 무료배송) · 제주/도서 1,000원 추가",
 "오즈키즈 베어곰 털안감 부츠. 27% 할인.", emoji='🥾'))

# --- G마켓 (2) ---
D.append(dict(id=nid(), name="키즈꼬모 26 겨울 신상 + 인기 상하복세트 특가 모음 (등원복/상하복/세트복)", brand="키즈꼬모",
    price=10200, was=43000, disc=76, unitLabel="", unitValue=None, unitBase=None, unitWord="",
    badges=["무료배송"],
    condition="43,000 → 10,200원(쿠폰가·76%) · 무료배송(롯데택배, 제주 3,000/도서산간 6,000) · 12/22(화) 출발 예정 · 12/23(수) 도착 91% · 판매자할인 -30,100 + 스포츠 유아동 16% 쿠폰 -2,060 + [누구나] 빅세일 크리스마스선물 5% 쿠폰 -640 · KC 어린이제품 안전확인",
    source="G마켓",
    sourceNote="2026-12-20 11:12 G마켓 상품 페이지 확인 · 기존가 43,000원·할인률 76%·쿠폰가 10,200원 · 무료배송(롯데택배) · 12/22(화) 출발 예정·12/23(수) 도착 91% · 제주 3,000/도서산간 6,000 · KC 안전확인 · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록",
    checked=CHECKED, url="https://item.gmarket.co.kr/Item?goodscode=2101090110", refUrl="",
    note="키즈꼬모 26 겨울 신상 상하복세트 모음. 쿠폰가 10,200원, 무료배송.", ages=K, cat="키즈", emoji="🧥",
    image="https://gdimg.gmarket.co.kr/2101090110/still/1000", addedAt=ADDED))
D.append(dict(id=nid(), name="밀크마일 겨울 세일페스타 데일리 기모 홀리데이룩 특가 모음", brand="밀크마일",
    price=7500, was=33300, disc=77, unitLabel="", unitValue=None, unitBase=None, unitWord="",
    badges=["무료배송"],
    condition="33,300 → 7,500원(쿠폰가·77%) · 무료배송(CJ택배) · 12/22(화) 출발 예정 · 12/23(수) 도착 93% · 어린이제품 안전인증",
    source="G마켓",
    sourceNote="2026-12-20 11:12 G마켓 상품 페이지 확인 · 기존가 33,300원·할인률 77%·쿠폰가 7,500원 · 무료배송(CJ택배) · 12/22(화) 출발 예정·12/23(수) 도착 93% · 어린이제품 안전인증 · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록",
    checked=CHECKED, url="https://item.gmarket.co.kr/Item?goodscode=2722549520", refUrl="",
    note="밀크마일 겨울 세일페스타 기모 홀리데이룩 특가 모음. 쿠폰가 7,500원, 무료배송.", ages=K, cat="키즈", emoji="🧥",
    image="https://gdimg.gmarket.co.kr/2722549520/still/1000", addedAt=ADDED))

# --- 오늘의집 키즈 (9) ---
def oh_item(gid, disp, was, disc, badges, ship, extra, note, emoji, ages=K, cat='키즈', name=None, brand=None):
    r=oh[gid]
    b = brand or r['brand']; nm = name or r['name']
    full = nm if nm.replace(' ','').startswith(b.replace(' ','')) else f"{b} {nm}"
    rv = f" · 리뷰 {r['reviews']}({float(r['rating']):.1f})" if r.get('reviews') else ""
    cond = f"{was:,} → {disp:,}원({disc}%) · {ship}{extra}{rv}"
    sn = (f"2026-12-20 11:12 오늘의집 상품 페이지 확인 · {was:,}원 → {disp:,}원({disc}%) · {ship}"
          + (f"{extra}" if extra else "") + (f" · 평점 {float(r['rating']):.1f}·리뷰 {r['reviews']}" if r.get('reviews') else "")
          + " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록")
    return plain(cat, ages, emoji, full, b, disp, was, disc, badges, cond, "오늘의집", sn, f"https://store.ohou.se/goods/{gid}", r['ogimg'], note, gid=gid)

D.append(oh_item('3657601', 9900, 18900, 47, ["무료배송"], "무료배송(제주/도서 3,000원)", "", "아동 욕실화(발등 낮은 미끄럼방지 슬리퍼). 47% 할인, 리뷰 175(4.9).", "🥿"))
D.append(oh_item('3373453', 15900, 27900, 43, ["무료배송"], "무료배송(제주/도서 3,000원)", "", "아동 실내 슬리퍼(층간소음 거실화, 36개월 이상). 43% 할인, 리뷰 334(4.8).", "🥿"))
D.append(oh_item('3097405', 7950, 15900, 50, ["무료배송"], "무료배송", "", "모던하우스 마이 윈터 패딩 모자(로맨스핑크, 만 4~12세). 50% 할인.", "🧣"))
D.append(oh_item('2297643', 19800, 34000, 41, [], "배송비 3,000원", " · 제주/도서 5,000원", "아기 거즈햇 벙거지 모자. 41% 할인, 리뷰 37(4.9).", "🧣"))
D.append(oh_item('3312943', 39800, 59900, 33, ["무료배송"], "무료배송", "", "아가드 키즈 방한 패딩 부츠(140~170mm). 33% 할인, 리뷰 5(5.0).", "🥾"))
D.append(oh_item('2110722', 12900, 21900, 41, ["무료배송"], "무료배송(제주/도서 3,000원)", "", "아가드 베베 비비 유아 투명 안전 우산(36~72개월). 41% 할인, 리뷰 19(5.0).", "☔"))
D.append(oh_item('3798815', 24900, 45000, 44, ["조건부 무료배송"], "배송비 3,000원(50,000원 이상 무료배송)", " · 제주/도서 3,000원", "비비엔다 윈터 부클 아기 겨울 실내 수면조끼(1~5세). 44% 할인.", "🧥", ages=["toddler","kids"]))
D.append(oh_item('2132171', 19900, 34900, 42, ["무료배송"], "무료배송(제주/도서 3,000원)", "", "아동 핸들 장화(레인부츠). 42% 할인, 리뷰 2(5.0).", "🥾"))
D.append(oh_item('3645110', 22000, 45000, 51, ["조건부 무료배송"], "배송비 4,000원(100,000원 이상 무료배송)", " · 제주/도서 5,000원", "프랑브아즈 시그니처 에코백. 51% 할인, 리뷰 1(5.0).", "👜"))

# ============ 유아용품 12 (a21~a32) ============
D.append(oh_item('3559531', 13230, 23900, 44, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 93%", "퍼기 이유식찜기(550/800/1200ml). 44% 할인, 이유식조리기 2위, 리뷰 590(4.9).", "🥣", ages=IT, cat='유아용품'))
D.append(oh_item('3831694', 23900, 71500, 66, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 92%", "퍼기 실리콘 지퍼백 소+중+대 3P세트. 66% 할인, 리뷰 333(4.9).", "🗄️", ages=IT, cat='유아용품'))
D.append(oh_item('1700346', 14900, 29900, 50, ["무료배송"], "무료배송(제주/도서 5,000원)", "", "퍼기 유아 하트 손잡이 실리콘 과일 과즙망. 50% 할인, 리뷰 60(4.9).", "🍽️", ages=IT, cat='유아용품'))
D.append(oh_item('3672269', 16120, 28800, 44, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 82%", "퍼기 [1+1] 곰돌이 채망 S+M 2종 세트. 44% 할인, 리뷰 63(4.9).", "🥣", ages=IT, cat='유아용품'))
D.append(oh_item('3529649', 7700, 15400, 50, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 97%", "쁘띠누베 실리콘 멀티 큐브 20·12·6·4구 택1. 50% 할인, 리뷰 51(4.8).", "🗄️", ages=IT, cat='유아용품'))
D.append(oh_item('3485007', 21900, 38000, 42, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 87%", "그로미미 노티드 콜라보 PPSU 빨대컵 300ml. 42% 할인, 리뷰 136(4.9).", "🥤", ages=IT, cat='유아용품'))
D.append(oh_item('3672919', 17000, 28000, 39, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 90%", "퍼기 토핑 이유식 멀티 큐브 세트(2P~8P). 39% 할인, 리뷰 302(4.9).", "🥣", ages=IT, cat='유아용품'))
D.append(oh_item('3559522', 22900, 38700, 40, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 99%", "퍼기 실리콘 이유식 조리도구 3종 세트. 40% 할인, 리뷰 59(4.9).", "🥣", ages=IT, cat='유아용품'))
D.append(oh_item('3490248', 19500, 34000, 42, ["조건부 무료배송"], "배송비 2,500원(20,000원 이상 무료배송)", " · 제주/도서 3,000원 · 12/23(수) 이내 도착 81%", "그로미미 노티드 스테인리스 5구 흡착 식판. 42% 할인, 리뷰 58(4.8).", "🍽️", ages=IT, cat='유아용품'))
D.append(oh_item('3795108', 25900, 40000, 35, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 99%", "도노 맘마존 케이크 이유식 흡착식판+볼 세트. 35% 할인, 리뷰 19(4.9).", "🍽️", ages=IT, cat='유아용품'))
D.append(oh_item('3302193', 12900, 18900, 31, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 91%", "아띠래빗 실리콘 아기 곰 이유식 흡착볼. 31% 할인, 리뷰 51(5.0).", "🍽️", ages=IT, cat='유아용품'))
D.append(oh_item('3618992', 82000, 109000, 24, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 93%", "브라운체온계 IRT-6030/6510/6525 + 필터 21개. 24% 할인, 리뷰 5,191(4.9).", "🌡️", ages=IT, cat='유아용품', name="브라운체온계 IRT-6030, IRT-6510, IRT-6525 + 필터 21개", brand="브라운체온계"))

# ============ 기저귀·물티슈 9 (a33~a41) ============
def wipe(gid, disp, was, disc, badges, ship, extra, note, brand, name=None):
    r=oh[gid]; nm=name or r['name']; b=brand
    maesu=1400
    uv=int(disp/maesu+0.5)
    rv=f" · 리뷰 {r['reviews']}({float(r['rating']):.1f})" if r.get('reviews') else ""
    cond=f"{was:,} → {disp:,}원({disc}%) · {ship} · 70매×20팩({maesu:,}매)·1매당 {uv}원{extra}{rv}"
    sn=(f"2026-12-20 11:12 오늘의집 상품 페이지 확인 · {was:,}원 → {disp:,}원({disc}%) · {ship} · 70매×20팩({maesu:,}매)·1매당 {uv}원"
        + (f" · 평점 {float(r['rating']):.1f}·리뷰 {r['reviews']}" if r.get('reviews') else "")
        + " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록")
    return unit_item("기저귀·물티슈", IT, "🧻", f"{b} {nm}" if not nm.replace(' ','').startswith(b.replace(' ','')) else nm, b, disp, was, disc,
        "1매당", uv, maesu, "매", badges, cond, "오늘의집", sn, f"https://store.ohou.se/goods/{gid}", r['ogimg'], note, gid)

def diaper(gid, disp, was, disc, badges, ship, extra, packs, note, brand, name=None):
    r=oh[gid]; nm=name or r['name']; b=brand
    uv=int(disp/packs+0.5)
    rv=f" · 리뷰 {r['reviews']}({float(r['rating']):.1f})" if r.get('reviews') else ""
    cond=f"{was:,} → {disp:,}원({disc}%) · {ship} · 1BOX {packs}팩·1팩당 {uv:,}원{extra}{rv}"
    sn=(f"2026-12-20 11:12 오늘의집 상품 페이지 확인 · {was:,}원 → {disp:,}원({disc}%) · {ship} · 1BOX {packs}팩·1팩당 {uv:,}원"
        + (f" · 평점 {float(r['rating']):.1f}·리뷰 {r['reviews']}" if r.get('reviews') else "")
        + " · 재고 있음(isSoldOut false)·구매가능(isBuyable true) · 교체 사유: addedAt 72시간 경과(2026-12-17) 상품 대체 등록")
    return unit_item("기저귀·물티슈", IT, "🧷", f"{b} {nm}" if not nm.replace(' ','').startswith(b.replace(' ','')) else nm, b, disp, was, disc,
        "1팩당", uv, packs, "팩", badges, cond, "오늘의집", sn, f"https://store.ohou.se/goods/{gid}", r['ogimg'], note, gid)

D.append(wipe('3827559', 41800, 79800, 47, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 88%", "베베앙 두꺼운 82g 골드 블랙 캡형 물티슈 70매 20팩. 47% 할인, 물티슈 1위, 리뷰 5,082(4.9).", "베베앙 아기물티슈"))
D.append(wipe('2180249', 36700, 77960, 52, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 92%", "베베앙 프리미엄 73평량 클래스 캡형 70매 20팩. 52% 할인, 물티슈 4위, 리뷰 20,434(4.9).", "베베앙 아기물티슈"))
D.append(wipe('3535471', 39900, 79800, 50, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 82%", "무표 물티슈 82평량 70매 20팩. 50% 할인, 물티슈 6위, 리뷰 4,929(4.9).", "무표", name="[오늘의집 단독] 물티슈 82평량 70매 20팩"))
D.append(wipe('2844684', 24900, 42600, 41, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 99%", "슈퍼대디 미스터펭 그린 캡형 70매 20팩. 41% 할인, 리뷰 2,183(4.9).", "슈퍼대디"))
D.append(wipe('3475974', 25900, 38900, 33, ["무료배송"], "무료배송(제주/도서 8,000원)", " · 12/23(수) 이내 도착 92%", "아망떼 두꺼운 70평량 프리미엄 고평량 물티슈 70매 20팩. 33% 할인, 리뷰 709(4.8).", "아망떼", name="아망떼 두꺼운 70평량 프리미엄 고평량 물티슈 70매 20팩"))
D.append(diaper('4304470', 45500, 67000, 32, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 91%", 3, "킨도 오슬림 가디언즈 팬츠 4~7단계 1BOX(3팩). 32% 할인, 리뷰 420(5.0).", "킨도"))
D.append(diaper('4137145', 59800, 82000, 27, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 93%", 4, "킨도 뉴올데이 팬티형 4~6단계 1BOX(4팩). 27% 할인, 리뷰 470(5.0).", "킨도"))
D.append(diaper('4331901', 66300, 94000, 29, ["무료배송"], "무료배송(제주/도서 5,000원)", " · 12/23(수) 이내 도착 98%", 4, "킨도 오슬림 에어쿨쿨 팬티형 4~7단계 1BOX(4팩). 29% 할인, 리뷰 254(4.9).", "킨도"))
D.append(diaper('4226936', 53900, 69000, 21, ["무료배송"], "무료배송(제주/도서 3,000원)", " · 12/23(수) 이내 도착 91%", 6, "나비잠 울트라씬듀얼핏 팬티 기저귀 중형~주니어형 1박스(6팩). 21% 할인, 리뷰 934(4.9).", "나비잠"))

json.dump(D, open(W+'/draft_partA.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('count', len(D))
from collections import Counter
print(Counter(x['cat'] for x in D))
print(Counter(x['source'] for x in D))
print(Counter(x['id'] for x in D).most_common(2))
for x in D:
    print(x['id'], x['cat'], x['source'], x['price'], x['was'], x['disc'], x['name'][:55], '|', x['unitLabel'], x['unitValue'])
