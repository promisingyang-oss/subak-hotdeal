# -*- coding: utf-8 -*-
import json, datetime

NOW = "2026-12-17 10:52"
ADD = "2026-12-17T10:50:00+09:00"
OH = "https://store.ohou.se/goods/"
P = "https://prs.ohousecdn.com/apne2/any/uploads/productions/"
I = "https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/"

def oh(gid, img):
    return OH + str(gid), img

rows = []
def add(**kw):
    rows.append(kw)

# ---------------- 간식 12 ----------------
add(cat="간식", emoji="🍪", brand="남양유업", name="남양 아이꼬야 불가리스 요거트볼 사과/딸기/블루베리 8봉 택1",
    price=25900, was=41000, disc=36, source="오늘의집", url=oh(3278289, P+"v1-354471675215872.jpg?w=1200")[0],
    image=P+"v1-354471675215872.jpg?w=1200", ages=["toddler","kids"],
    unit=("1봉당", 3238, 8, "봉"), badges=["무료배송"],
    condition="무료배송 · 유산균 발효유 볼 과자 17g×8봉 · 사과/딸기/블루베리 중 택1",
    note="불가리스 발효유를 넣은 요거트볼. 8개월 이후 간식으로 무난하고 8봉 구성이라 나눠 먹이기 좋아요.")
add(cat="간식", emoji="🍪", brand="아이배냇", name="아이배냇 핑거 요거트 8개세트 유산균 유아과자",
    price=32400, was=43200, disc=25, source="오늘의집", url=OH+"3213458",
    image=P+"v1-311987356872704.jpg?w=1200", ages=["infant","toddler"],
    unit=("1봉당", 4050, 8, "봉"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(15:00까지) · 4가지 맛 8봉 세트",
    note="유산균을 넣은 핑거 요거트 8봉 세트. 처음 손에 쥐고 먹는 간식으로 많이 사는 구성입니다.")
add(cat="간식", emoji="🧀", brand="매일유업", name="상하치즈 유기농 어린이치즈(25~36개월) 60매",
    price=25900, was=41160, disc=37, source="오늘의집", url=OH+"2476682",
    image=P+"v1-491710274388032.jpg?w=1200", ages=["toddler","kids"],
    unit=("1매당", 432, 60, "매"), badges=["무료배송"],
    condition="무료배송 · 25~36개월 어린이치즈 60매 · 후기 595",
    note="돌 지난 아이가 먹는 상하 유기농 어린이치즈 60매. 후기가 595건으로 가장 많은 치즈 상품입니다.")
add(cat="간식", emoji="🧀", brand="매일유업", name="상하치즈 유기농 첫치즈(6~12개월) 60매",
    price=25900, was=41160, disc=37, source="오늘의집", url=OH+"4101907",
    image=P+"v1-491710387331200.jpg?w=1200", ages=["infant"],
    unit=("1매당", 432, 60, "매"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 치즈·버터 순위 5위 · 후기 41",
    note="6~12개월 첫 치즈 단계. 짜지 않아 이유식 시작 무렵 간식으로 쓰기 좋습니다.")
add(cat="간식", emoji="🍪", brand="퍼기", name="퍼기 1+1+1 오래먹는 아기 외출 간식 티딩러스크 개별포장 1박스 6개입 (3가지맛)",
    price=28800, was=50700, disc=43, source="오늘의집", url=OH+"3790651",
    image=P+"v1-428006900871168.png?w=1200", ages=["infant","toddler"],
    unit=("", None, None, ""), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 개별포장 6개입 ×3박스 구성",
    note="이앓이 시기 외출용으로 챙기기 좋은 개별포장 러스크. 3가지 맛이 한 박스에 들어 있습니다.")
add(cat="간식", emoji="🍪", brand="퍼기", name="퍼기x로티프렌즈 단호박 티딩러스크 120g (20g×6개)",
    price=9900, was=16900, disc=41, source="오늘의집", url=OH+"2699611",
    image=P+"v1-224232381685824.jpg?w=1200", ages=["infant"],
    unit=("100g당", 8250, 120, "g"), badges=[],
    condition="3,000원 배송비(1만원 이상 무료) · 오늘출발(14:00까지) · 단호박 6개입",
    note="국산 단호박으로 만든 이앓이용 러스크. 낱개로 들기 좋은 크기예요.")
add(cat="간식", emoji="🍮", brand="CJ제일제당", name="CJ 쁘띠첼 복숭아 푸딩 과일젤리 90g×6개",
    price=9900, was=15900, disc=37, source="오늘의집", url=OH+"2157677",
    image=I+"openapi/1635921/1687769356420.jpg?w=1200", ages=["toddler","kids","family"],
    unit=("100g당", 1833, 540, "g"), badges=["무료배송"],
    condition="무료배송 · 복숭아 푸딩 90g 3개×2 · 12/22(화) 이내 도착",
    note="아이 간식으로 부담 없는 쁘띠첼 푸딩. 냉장고에 넣어 두고 후식으로 꺼내 먹이기 좋습니다.")
add(cat="간식", emoji="🍮", brand="CJ제일제당", name="CJ 쁘띠첼 밀감 푸딩 과일젤리 90g×6개",
    price=9900, was=15900, disc=37, source="오늘의집", url=OH+"2157674",
    image=I+"openapi/1635921/1687769349677.jpg?w=1200", ages=["toddler","kids","family"],
    unit=("100g당", 1833, 540, "g"), badges=["무료배송"],
    condition="무료배송 · 밀감 푸딩 90g 3개×2 · 12/22(화) 이내 도착",
    note="밀감 맛 쁘띠첼 푸딩 6개. 복숭아와 함께 두 종류 사 두면 골라 먹는 재미가 있어요.")
add(cat="간식", emoji="🍪", brand="아이배냇", name="아이배냇 곡물친구 6개세트 유아과자",
    price=20160, was=25200, disc=20, source="오늘의집", url=OH+"3217302",
    image=P+"v1-312777995423808.jpg?w=1200", ages=["infant","toddler"],
    unit=("1봉당", 3360, 6, "봉"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(15:00까지) · 6봉 세트",
    note="곡물로 만든 유아과자 6봉. 알갱이가 부드러워 돌 전후 간식으로 무리 없습니다.")
add(cat="간식", emoji="🍪", brand="아이배냇", name="아이배냇 유기농 현미과자 핑거별 6개세트 유아과자",
    price=18720, was=23400, disc=20, source="오늘의집", url=OH+"3217303",
    image=P+"v1-312779833135232.jpg?w=1200", ages=["infant","toddler"],
    unit=("1봉당", 3120, 6, "봉"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(15:00까지) · 유기농 현미 6봉 세트",
    note="별 모양 유기농 현미과자 6봉. 손으로 집어 먹기 시작한 아이에게 맞는 크기예요.")
add(cat="간식", emoji="🍮", brand="욜로부로", name="욜로부로 탑후르츠 정품 푸딩 (망고+리치+파인애플 6개입) 1+1 박스",
    price=11900, was=15900, disc=25, source="오늘의집", url=OH+"4175128",
    image=P+"v1-527508474884160.jpg?w=1200", ages=["toddler","kids","family"],
    unit=("", None, None, ""), badges=["무료배송"],
    condition="무료배송 · 6개입 1+1 박스(480g) · 12/23(수) 이내 도착",
    note="열대과일 푸딩 6개입 1+1. 아이 간식은 물론 어른 후식으로도 나눠 먹기 좋습니다.")
add(cat="간식", emoji="🍬", brand="CJ제일제당", name="CJ 쁘띠첼 과일젤리 210g×15개 (밀감+포도+복숭아+파인애플)",
    price=29900, was=38900, disc=23, source="오늘의집", url=OH+"2918791",
    image=P+"v1-492605552058496.jpg?w=1200", ages=["toddler","kids","family"],
    unit=("100g당", 949, 3150, "g"), badges=["무료배송"],
    condition="무료배송 · 210g 컵 15개 · 후기 36",
    note="컵 과일젤리 15개 대용량. 아이들 모임이나 집에 손님 올 때 꺼내기 좋아요.")

# ---------------- 음료·유제품 11 ----------------
add(cat="음료·유제품", emoji="🧃", brand="아잇팜", name="아잇팜 올데이 키즈 배수도라지 스틱 (10g×100포)",
    price=33900, was=88000, disc=61, source="오늘의집", url=OH+"3244076",
    image=P+"v1-313804691943424.jpg?w=1200", ages=["toddler","kids"],
    unit=("1포당", 339, 100, "포"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(15:00까지) · 10g 스틱 100포 · 배70%/도라지 등 국산 원료",
    note="겨울철 아이 배도라지 스틱 100포. 물에 타거나 그대로 짜 먹이는 대용량 구성입니다.")
add(cat="음료·유제품", emoji="🧃", brand="풀무원", name="풀무원 아임리얼100 고농축 배도라지 48팩 (120ml×6입×8개)",
    price=49900, was=89760, disc=44, source="오늘의집", url=OH+"4065067",
    image=I+"openapi/20424409/1778139091482.jpg?w=1200", ages=["toddler","kids","family"],
    unit=("1팩당", 1040, 48, "팩"), badges=["무료배송"],
    condition="무료배송 · 120ml 48팩 · 12/23(수) 이내 도착",
    note="고농축 배도라지 48팩. 한 달 넘게 두고 매일 한 팩씩 챙기기 좋은 양입니다.")
add(cat="음료·유제품", emoji="🧃", brand="매일유업", name="요미요미 튼튼 배도라지 125ml×24팩",
    price=17900, was=31200, disc=42, source="오늘의집", url=OH+"4320404",
    image=P+"v1-482936420900928.jpg?w=1200", ages=["toddler","kids"],
    unit=("1팩당", 746, 24, "팩"), badges=["무료배송"],
    condition="무료배송 · 125ml 24팩 · 내일(금) 이내 도착",
    note="요미요미 튼튼 배도라지 24팩. 아이가 마시기 좋은 125ml 소용량입니다.")
add(cat="음료·유제품", emoji="🍊", brand="오가닉디노", name="오가닉디노 NFC 100% 감귤 착즙주스 제주디노 100ml 20팩",
    price=20800, was=36000, disc=42, source="오늘의집", url=OH+"3755239",
    image=P+"v1-561150257401920.jpg?w=1200", ages=["toddler","kids"],
    unit=("1팩당", 1040, 20, "팩"), badges=["무료배송"],
    condition="무료배송 · 100ml 20팩(40팩 옵션) · 12/22(화) 이내 도착",
    note="제주 감귤을 그대로 착즙한 NFC 주스. 농축액이 아니라 아이 주스로 믿고 주기 좋습니다.")
add(cat="음료·유제품", emoji="🧃", brand="매일유업", name="요미요미 유기농주스 125ml 3종 8팩씩 총 24팩",
    price=16700, was=24000, disc=30, source="오늘의집", url=OH+"3893813",
    image=P+"v1-450370484633728.jpg?w=1200", ages=["toddler","kids"],
    unit=("1팩당", 696, 24, "팩"), badges=["무료배송"],
    condition="무료배송 · 과일믹스/블루베리포도/사과포도케일 각 8팩",
    note="맛 3종이 섞인 유기농주스 24팩. 아이가 물 대신 찾는 주스로 인기 있는 구성입니다.")
add(cat="음료·유제품", emoji="🥛", brand="삼육두유", name="삼육두유 오리지널 파우치 두유 190ml 40팩",
    price=23600, was=32000, disc=26, source="오늘의집", url=OH+"2469709",
    image=I+"productions/170070813102606249.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 590, 40, "팩"), badges=["무료배송"],
    condition="무료배송 · 190ml 20팩×2 · 내일(금) 이내 도착",
    note="190ml 파우치 두유 40팩. 아이 간식 겸 어른 아침 대용으로 3천원대 미만 팩 가격입니다.")
add(cat="음료·유제품", emoji="🍐", brand="퍼기", name="퍼기 3년근 국산 도라지 진한 배도라지즙 20개입",
    price=24100, was=29900, disc=19, source="오늘의집", url=OH+"3790756",
    image=P+"v1-428014325149824.jpg?w=1200", ages=["toddler","kids"],
    unit=("1포당", 1205, 20, "포"), badges=["무료배송"],
    condition="무료배송 · 1박스 20개입 · 12/22(화) 이내 도착",
    note="3년근 국산 도라지로 짠 진한 배도라지즙. 20포라 처음 시도해 보기 좋은 양입니다.")
add(cat="음료·유제품", emoji="🥛", brand="서울우유", name="서울우유 속편한우유 저지방 190ml×24개",
    price=17600, was=24900, disc=29, source="오늘의집", url=OH+"3860866",
    image=I+"openapi/26457462/1788254736545.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 733, 24, "팩"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 190ml 24팩 · 후기 97",
    note="유당을 줄여 속이 편한 저지방 우유 24팩. 우유 먹으면 배가 아픈 아이에게 많이 찾습니다.")
add(cat="음료·유제품", emoji="🥛", brand="매일유업", name="매일우유 멸균 오리지널 200ml 24팩",
    price=20600, was=24000, disc=14, source="오늘의집", url=OH+"1665880",
    image=I+"productions/170193442671166525.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 858, 24, "팩"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 200ml 24팩 · 후기 59",
    note="매일우유 멸균 오리지널 24팩. 아이 우유는 매일 같은 맛이 좋아서 꾸준히 찾는 상품입니다.")
add(cat="음료·유제품", emoji="🥛", brand="삼육두유", name="삼육두유 오리지널 파우치 두유 190ml 15팩",
    price=10900, was=13000, disc=16, source="오늘의집", url=OH+"2469725",
    image=I+"productions/170070840224870949.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 727, 15, "팩"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(14:00까지) · 190ml 15팩 소용량",
    note="40팩이 부담스러울 때 고르는 15팩 두유. 냉장고 자리가 좁은 집에 맞습니다.")
add(cat="음료·유제품", emoji="🧃", brand="빙그레", name="빙그레 따옴 유기농주스 3종(사과/오렌지/적포도) 120ml×24팩",
    price=18500, was=22900, disc=19, source="오늘의집", url=OH+"3389349",
    image=P+"v1-569637312401408.jpg?w=1200", ages=["toddler","kids"],
    unit=("1팩당", 771, 24, "팩"), badges=["무료배송"],
    condition="무료배송 · 120ml 24팩 · 과일·야채음료 순위 17위 · 후기 11",
    note="따옴 유기농주스 3종 24팩. 사과·오렌지·적포도로 골라 마실 수 있어요.")

# ---------------- 과일·채소 7 ----------------
add(cat="과일·채소", emoji="🍊", brand="맛꾼", name="맛꾼 [산지직송] 제주 조생 노지 감귤 4.5kg",
    price=13900, was=32900, disc=57, source="오늘의집", url=OH+"1594423",
    image=P+"v1-428379053637696.jpg?w=1200", ages=["family","kids"],
    unit=("100g당", 309, 4500, "g"), badges=["무료배송"],
    condition="무료배송 · 4.5kg 1박스(9kg 옵션) · 과일 순위 1위 · 후기 4,725",
    note="제주 조생 노지감귤 4.5kg. 과일 카테고리 판매 1위 상품으로 후기가 가장 많습니다.")
add(cat="과일·채소", emoji="🍓", brand="맛꾼", name="맛꾼 새콤달콤 논산 하우스 설향 딸기 350g/700g 1팩/2팩",
    price=23900, was=65900, disc=63, source="오늘의집", url=OH+"2506949",
    image=P+"v1-572473664593920.jpg?w=1200", ages=["family","kids"],
    unit=("", None, None, ""), badges=["무료배송"],
    condition="무료배송 · 논산 설향 · 350g/700g·1팩/2팩 옵션 · 12/22(화) 이내 도착",
    note="논산 하우스 설향딸기. 옵션에 따라 무게가 달라지니 담을 때 구성을 확인하세요.")
add(cat="과일·채소", emoji="🍓", brand="마켓파머스", name="마켓파머스 산지직송 설향 딸기 생과 500g 난좌포장",
    price=16370, was=32740, disc=50, source="오늘의집", url=OH+"3264399",
    image=P+"v1-316294699987072.jpg?w=1200", ages=["family","kids"],
    unit=("100g당", 3274, 500, "g"), badges=["무료배송"],
    condition="무료배송 · 500g 난좌 1팩(2팩 옵션) · 12/21(월) 이내 도착",
    note="난좌에 담아 흔들림을 줄인 생딸기 500g. 실물 사진을 그대로 올리는 판매처입니다.")
add(cat="과일·채소", emoji="🍓", brand="맛꾼", name="맛꾼 [산지직송] 청도 노지 생 산딸기 1kg",
    price=26900, was=45900, disc=41, source="오늘의집", url=OH+"2017245",
    image=I+"productions/168137781617576276.jpg?w=1200", ages=["family","kids"],
    unit=("100g당", 2690, 1000, "g"), badges=["무료배송"],
    condition="무료배송 · 청도 노지 산딸기 1kg(500g×2 또는 250g×4) · 후기 8",
    note="청도 노지에서 딴 산딸기 1kg. 생딸기와 맛이 달라 요거트에 얹어 먹기 좋습니다.")
add(cat="과일·채소", emoji="🍌", brand="식식한상", name="식식한상 국내산 신안 무농약 바나나 1.5kg (캐번디시)",
    price=18800, was=36900, disc=49, source="오늘의집", url=OH+"4013225",
    image=I+"openapi/20768894/1774599488801.jpg?w=1200", ages=["infant","toddler","family"],
    unit=("100g당", 1253, 1500, "g"), badges=["무료배송"],
    condition="무료배송 · 신안산 1.5kg 1송이 내외 · 12/21(월) 이내 도착",
    note="국내산 무농약 바나나 1.5kg. 수입산보다 향이 진해 이유식·간식에 쓰기 좋습니다.")
add(cat="과일·채소", emoji="🍎", brand="철따라산지직송", name="산지직송 햇 부사 사과 5kg 대과 (17~19과) 가정용",
    price=20400, was=27900, disc=26, source="G마켓", url="https://item.gmarket.co.kr/Item?goodsCode=4885480024",
    image="https://gdimg.gmarket.co.kr/4885480024/still/1000", ages=["family","kids"],
    unit=("100g당", 408, 5000, "g"), badges=["무료배송"],
    condition="무료배송(CJ택배) · 경북산 부사 5kg 대과 · 표기 정가 27,900원, 누구나 쿠폰 적용가 20,400원 · 12/22(화)까지 도착 99%",
    note="경북 햇 부사 사과 5kg. 가정용이라 흠집이 조금 있을 수 있지만 값이 좋습니다.")
add(cat="과일·채소", emoji="🍠", brand="팜보스", name="팜보스 국내산 꿀고구마 못난이/랜덤과 3kg",
    price=9900, was=15900, disc=37, source="오늘의집", url=OH+"4146380",
    image=P+"v1-520029564244096.jpg?w=1200", ages=["family","kids"],
    unit=("100g당", 330, 3000, "g"), badges=["무료배송"],
    condition="무료배송 · 3kg 내외(못난이/랜덤과 선택) · 12/22(화) 이내 도착",
    note="모양은 고르지 않지만 맛은 같은 꿀고구마 3kg. 100g당 330원으로 단가가 가장 낮습니다.")

# ---------------- 분유·이유식 7 ----------------
add(cat="분유·이유식", emoji="🍼", brand="매일유업", name="앱솔루트 명작 2FL(HMO) 분유 3단계(12~24개월) 800g 3캔",
    price=67500, was=89700, disc=24, source="오늘의집", url=OH+"4041718",
    image=P+"v1-490290260561984.jpg?w=1200", ages=["toddler"],
    unit=("1캔당", 22500, 3, "캔"), badges=["무료배송"],
    condition="무료배송 · 800g 3캔 · 6개월 무이자할부 · 내일(금) 이내 도착",
    note="12~24개월 3단계 분유 3캔 묶음. 캔당 22,500원으로 한 달 치를 한 번에 채우기 좋습니다.")
add(cat="분유·이유식", emoji="🍼", brand="남양유업", name="임페리얼 드림 XO 골드 3단계 800g 3캔",
    price=69000, was=85000, disc=18, source="오늘의집", url=OH+"2010010",
    image=I+"productions/170227711175693703.jpg?w=1200", ages=["toddler"],
    unit=("1캔당", 23000, 3, "캔"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 800g 3캔 · 6개월 무이자할부",
    note="남양 임페리얼 드림 XO 3단계. 돌 지나면서 계속 먹이는 분유라 3캔 묶음이 실속 있습니다.")
add(cat="분유·이유식", emoji="🍼", brand="노발락", name="노발락 골드 1단계 800g 3캔 (프랑스 프리미엄 분유)",
    price=108000, was=134400, disc=19, source="오늘의집", url=OH+"4344037",
    image=P+"v1-568883943628800.jpg?w=1200", ages=["infant"],
    unit=("1캔당", 36000, 3, "캔"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 분유 순위 50위 내 · 800g 3캔",
    note="신생아 1단계 노발락 골드 3캔. GC녹십자 정식 수입 상품입니다.")
add(cat="분유·이유식", emoji="🥣", brand="짱죽", name="짱죽 냉장이유식 골고루 10팩 (죽1~반찬)",
    price=52000, was=65000, disc=20, source="오늘의집", url=OH+"3479670",
    image=P+"v1-361892962529344.jpg?w=1200", ages=["infant","toddler"],
    unit=("1팩당", 5200, 10, "팩"), badges=["무료배송"],
    condition="무료배송 · 냉장 이유식 10팩 · 제조일로부터 20~21일 · 12/21(월) 이내 도착",
    note="죽부터 반찬까지 골고루 담은 냉장 이유식 10팩. 한 주치로 딱 맞는 구성입니다.")
add(cat="분유·이유식", emoji="🍚", brand="짱죽", name="짱죽 실온 이유식 완료기 아기밥 (13개월부터) 160g",
    price=5200, was=6500, disc=20, source="오늘의집", url=OH+"3518569",
    image=P+"v1-371407539982464.jpg?w=1200", ages=["toddler","kids"],
    unit=("100g당", 3250, 160, "g"), badges=[],
    condition="3,000원 배송비(3만원 이상 무료) · 실온 보관 160g 1팩 · 13개월부터",
    note="유아식으로 넘어가는 시기의 완료기 아기밥. 실온 보관이라 외출 때 한 팩 챙기기 좋습니다.")
add(cat="분유·이유식", emoji="🥣", brand="짱죽", name="짱죽 실온 이유식 초기 묽은죽 (7개월부터) 140g",
    price=3400, was=6000, disc=43, source="오늘의집", url=OH+"3516932",
    image=P+"v1-371110149521408.jpg?w=1200", ages=["infant"],
    unit=("100g당", 2429, 140, "g"), badges=[],
    condition="3,000원 배송비(3만원 이상 무료) · 실온 보관 140g 1팩 · 7개월부터",
    note="실온 보관 이유식 1팩. 외출할 때 챙기기 좋고 43% 할인으로 단가가 낮습니다.")
add(cat="분유·이유식", emoji="🥣", brand="짱죽", name="짱죽 실온 이유식 중기 죽1 (8개월부터) 160g",
    price=5200, was=6500, disc=20, source="오늘의집", url=OH+"3517459",
    image=P+"v1-371126181232704.jpg?w=1200", ages=["infant"],
    unit=("100g당", 3250, 160, "g"), badges=[],
    condition="3,000원 배송비(3만원 이상 무료) · 실온 보관 160g 1팩 · 8개월부터",
    note="중기 이유식 죽1. 초기 묽은죽과 함께 단계별로 사 두면 편합니다.")

# ---------------- 냉동·간편식 7 ----------------
add(cat="냉동·간편식", emoji="🥟", brand="오뚜기", name="오뚜기 XO 수제통새우만두 4봉 골라담기 (고기/김치/군만두 등)",
    price=27900, was=45900, disc=39, source="오늘의집", url=OH+"2845337",
    image=P+"v1-569203976032256.jpg?w=1200", ages=["family","kids"],
    unit=("1봉당", 6975, 4, "봉"), badges=["무료배송"],
    condition="무료배송 · 만두·치킨·돈까스 순위 2위 · 후기 1,087 · 4봉(8봉 옵션)",
    note="XO 수제통새우만두 4봉. 후기 1,000건이 넘는 만두 카테고리 2위 상품입니다.")
add(cat="냉동·간편식", emoji="🥟", brand="풀무원", name="풀무원 간편트레이 만두 8개 (김치애호박2+부추새송이3+직화불고기3)",
    price=23900, was=36000, disc=33, source="오늘의집", url=OH+"4245727",
    image=I+"openapi/20424409/1790830131072.jpg?w=1200", ages=["family","kids"],
    unit=("1개당", 2988, 8, "개"), badges=["무료배송"],
    condition="무료배송 · 트레이 8개(3가지 맛) · 12/23(수) 이내 도착",
    note="전자레인지에 그대로 데우는 트레이 만두 8개. 아이 간식이나 저녁 반찬으로 빠릅니다.")
add(cat="냉동·간편식", emoji="🍤", brand="CJ제일제당", name="CJ 꼬마 돈까스 400g ×4개",
    price=30900, was=40900, disc=24, source="오늘의집", url=OH+"3286714",
    image=I+"openapi/1635921/1785310776045.jpg?w=1200", ages=["kids","family"],
    unit=("100g당", 1931, 1600, "g"), badges=["무료배송"],
    condition="무료배송 · 400g 4봉(1.6kg) · 12/22(화) 이내 도착",
    note="아이 한입 크기 꼬마 돈까스 4봉. 에어프라이어로 데워 저녁 반찬으로 쓰기 좋습니다.")
add(cat="냉동·간편식", emoji="🍚", brand="작심닭", name="작심닭 저당 후식 볶음밥 5종 10팩 골라담기",
    price=28900, was=50000, disc=42, source="오늘의집", url=OH+"3678527",
    image=P+"v1-403660961345600.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 2890, 10, "팩"), badges=[],
    condition="3,500원 배송비(3만원 이상 무료) · 5종 중 골라담기 10팩 · 오늘출발(12:00까지)",
    note="저당 볶음밥 10팩 골라담기. 한 팩 2,890원으로 아이 간식·야식으로 돌리기 좋습니다.")
add(cat="냉동·간편식", emoji="🍖", brand="온작", name="온작 이영자 왕떡갈비 130g×15팩",
    price=29900, was=45900, disc=34, source="오늘의집", url=OH+"3446639",
    image=P+"v1-355895036645440.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 1993, 15, "팩"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 130g 15팩 · 국내산 돼지고기",
    note="한 팩 2,000원이 안 되는 왕떡갈비 15팩. 아이 반찬으로 한 팩씩 꺼내 쓰기 좋아요.")
add(cat="냉동·간편식", emoji="🍢", brand="미도식품", name="미도식품 부산3대어묵 미도어묵 10종 10팩 (어묵탕/반찬)",
    price=30900, was=43900, disc=29, source="오늘의집", url=OH+"3451192",
    image=P+"v1-356597934088320.jpg?w=1200", ages=["family","kids"],
    unit=("1팩당", 3090, 10, "팩"), badges=["무료배송"],
    condition="무료배송 · 오늘출발(12:00까지) · 10종 10팩 · 두부·어묵 순위 15위",
    note="부산 어묵 10종 10팩. 어묵탕부터 아이 반찬까지 골라 쓰는 구성입니다.")
add(cat="냉동·간편식", emoji="🍗", brand="하림", name="하림 용가리치킨 300g 2봉+치킨너겟 300g 2봉+팝콘치킨 180g 2봉",
    price=18900, was=25600, disc=26, source="오늘의집", url=OH+"1861092",
    image=P+"v1-397989540536384.jpg?w=1200", ages=["kids","family"],
    unit=("1봉당", 3150, 6, "봉"), badges=["무료배송"],
    condition="무료배송 · 만두·치킨·돈까스 순위 15위 · 후기 381 · 3종 6봉(1.56kg)",
    note="용가리치킨·너겟·팝콘치킨 6봉 세트. 아이 간식으로 냉동실에 두고 조금씩 꺼내 쓰기 좋습니다.")

items = []
for i, r in enumerate(rows, 1):
    ul, uv, ub, uw = r["unit"]
    src = r["source"]
    note_src = ("%s %d%%(%s원→%s원) · %s · 2026-12-17 %s 상품 페이지 확인" % (
        src, r["disc"], format(r["was"], ","), format(r["price"], ","), r["condition"], NOW[11:]))
    items.append({
        "id": "new-20261217-b%d" % i,
        "name": r["name"],
        "brand": r["brand"],
        "price": r["price"],
        "was": r["was"],
        "disc": r["disc"],
        "unitLabel": ul,
        "unitValue": uv,
        "unitBase": ub,
        "unitWord": uw,
        "badges": r["badges"],
        "condition": r["condition"],
        "source": src,
        "sourceNote": note_src,
        "checked": NOW,
        "url": r["url"],
        "refUrl": ("https://item.gmarket.co.kr/Item?goodsCode=4885480024" if src == "G마켓" else ""),
        "note": r["note"],
        "ages": r["ages"],
        "cat": r["cat"],
        "emoji": r["emoji"],
        "image": r["image"],
        "addedAt": ADD,
    })

json.dump(items, open("/workspace/subak-hotdeal/work/refresh_partB.json", "w"), ensure_ascii=False, indent=1)
print("count", len(items))
import collections
print(collections.Counter(x["cat"] for x in items))
print(len(set(x["id"] for x in items)), len(set(x["url"] for x in items)), len(set(x["name"] for x in items)))
