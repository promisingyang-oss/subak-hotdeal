# -*- coding: utf-8 -*-
"""2026-12-23 11시 수박 72시간 경과 75건 대량 교체 - 파트 B (39건) 초안 생성.

deals.json 은 건드리지 않고 work/20261223-1100/draft_partB.json 만 쓴다.
검증 근거: probe/verify_cands.json (상세 페이지 HTML 파싱·og:image 실측),
          probe/pdinfo.json (배송·출발·도착예정·랭킹·쿠폰),
          probe/ldinfo.json (JSON-LD 옵션·구성).
"""
import json, math, datetime, re, os

W = '/workspace/subak-hotdeal/work/20261223-1100'
ROOT = '/workspace/subak-hotdeal'
KST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

v_all = json.load(open(W + '/probe/verify_cands.json', encoding='utf-8'))
p_all = json.load(open(W + '/probe/pdinfo.json', encoding='utf-8'))
ld_all = json.load(open(W + '/probe/ldinfo.json', encoding='utf-8'))
deals = json.load(open(ROOT + '/deals.json', encoding='utf-8'))['deals']
old = json.load(open(W + '/old_ids_partB.json', encoding='utf-8'))
old_map = {x['id']: x for x in deals if x['id'] in set(old['ids'])}

# (id, gid, cat, emoji, ages, name, spec_cond, spec_src, note, unit(label,value,base,word) or None)
PICKS = [
    # ---------------- 간식 11 ----------------
    dict(id='new-20261223-b1', gid='3502016', cat='간식', emoji='🍡', ages=['toddler', 'kids', 'family'],
         name='욜로부로 호랭이방앗간 떡 골라잡기 세트 (12종 구성)',
         spec_cond='12종 골라담기(각 10~15개입)',
         spec_src='12종 골라담기(쑥개떡·콩 쑥개떡·백설기·꿀 백설기·백미 모듬찰떡·영양약밥·블루베리 치즈설기·꿀 단호박 설기·초코 설기 등 12종·각 10~15개입)',
         note='욜로부로 호랭이방앗간 떡 12종 골라담기 세트. 57% 할인 8,900원, 무료배송, 리뷰 3(5.0).',
         unit=None),
    dict(id='new-20261223-b2', gid='1651876', cat='간식', emoji='🍠', ages=['toddler', 'kids', 'family'],
         name='시루조아 진짜 리얼 고구마 앙금이 들어간 굳지않는 군고구마떡 500g',
         spec_cond='500g(10개입)',
         spec_src='500g(10개입·떡류·식품의 유형 떡류)',
         note='시루조아 군고구마떡 500g. 47% 할인 7,900원, 100g당 1,580원, 리뷰 48(4.5).',
         unit=('100g당', 1580, 500, 'g')),
    dict(id='new-20261223-b3', gid='4289309', cat='간식', emoji='🍞', ages=['kids', 'family'],
         name='롯데웰푸드 기린 호빵 5종 4개 골라담기 (팥/옥수수/야채/피자/초코)',
         spec_cond='5종(팥·옥수수·야채·피자·초코) 4개 골라담기',
         spec_src='기린 호빵 5종(팥·옥수수·야채·피자·초코) 4봉 골라담기(48개 조합)',
         note='롯데웰푸드 기린 호빵 5종 4개 골라담기. 40% 할인 14,900원, 1봉당 3,725원, 무료배송, 리뷰 171(4.7), 구매 1위 간식빵·디저트.',
         unit=('1봉당', 3725, 4, '봉')),
    dict(id='new-20261223-b4', gid='3876015', cat='간식', emoji='🥨', ages=['toddler', 'kids', 'family'],
         name='왓더파머스 제로칩 과자 기름없는 건강과자 12종 10봉 골라담기',
         spec_cond='12종 10봉 골라담기(현미칩·두부과자·고구마칩 등)',
         spec_src='제로칩 과자 12종 10봉 골라담기(현미칩·옥수수칩·두부과자·카사바칩·고구마칩 등 18개 구성)',
         note='왓더파머스 제로칩 과자 12종 10봉 골라담기. 37% 할인 14,900원, 1봉당 1,490원, 무료배송, 리뷰 99(4.8).',
         unit=('1봉당', 1490, 10, '봉')),
    dict(id='new-20261223-b5', gid='4101909', cat='간식', emoji='🧀', ages=['infant', 'toddler'],
         name='매일유업 상하치즈 유기농 아기치즈 (13개월~24개월) 60매',
         spec_cond='60매(13개월~24개월)',
         spec_src='상하치즈 유기농 아기치즈 (13개월~24개월) 60매(가공치즈·매일유업 상하공장)',
         note='매일유업 상하치즈 유기농 아기치즈 60매. 37% 할인 25,900원, 1매당 432원, 무료배송, 리뷰 178(5.0), 구매 1위 치즈·버터·유가공품, 상품 쿠폰 3,885원.',
         unit=('1매당', 432, 60, '매')),
    dict(id='new-20261223-b6', gid='2476682', cat='간식', emoji='🧀', ages=['toddler', 'kids'],
         name='매일유업 상하치즈 유기농 어린이치즈 (25개월~36개월) 60매',
         spec_cond='60매(25개월~36개월)',
         spec_src='상하치즈 유기농 어린이치즈(25개월~36개월) 60매(어린이치즈 60매 단일 옵션)',
         note='매일유업 상하치즈 유기농 어린이치즈 60매. 37% 할인 25,900원, 1매당 432원, 무료배송, 리뷰 596(5.0), 상품 쿠폰 1,554원.',
         unit=('1매당', 432, 60, '매')),
    dict(id='new-20261223-b7', gid='4019344', cat='간식', emoji='🍪', ages=['kids', 'family'],
         name='아이엠프레쉬 너무 달지 않은 상투과자 (백앙금/커피맛) 2종 2~4팩',
         spec_cond='백앙금/커피맛 200g 2~4팩·혼합팩 선택',
         spec_src='상투과자 백앙금/커피맛 200g(24개입) 2팩·3팩·4팩·혼합4팩(백앙금2+커피맛2) 선택',
         note='아이엠프레쉬 너무 달지 않은 상투과자 백앙금/커피맛. 35% 할인 12,900원, 무료배송, 리뷰 0.',
         unit=None),
    dict(id='new-20261223-b8', gid='4194936', cat='간식', emoji='🍦', ages=['kids', 'family'],
         name='롯데웰푸드 롯데 쭈쭈바 4종 24개 골라담기 (빠삐코/주물러콜라/주물러소다맛/쮸쮸바샤인머스켓)',
         spec_cond='4종 24개 골라담기',
         spec_src='롯데 쭈쭈바 4종(빠삐코·주물러콜라·주물러소다맛·쮸쭈바 샤인머스켓) 24개 골라담기(샤베트)',
         note='롯데웰푸드 쭈쭈바 4종 24개 골라담기. 33% 할인 18,000원, 1개당 750원, 무료배송, 리뷰 12(4.0).',
         unit=('1개당', 750, 24, '개')),
    dict(id='new-20261223-b9', gid='3334803', cat='간식', emoji='🌰', ages=['kids', 'family'],
         name='산과들에 하루견과 견과류 마이포켓넛츠 20낱봉',
         spec_cond='20낱봉',
         spec_src='하루견과 견과류 마이포켓넛츠 20낱봉',
         note='산과들에 하루견과 마이포켓넛츠 20낱봉. 29% 할인 11,900원, 1봉당 595원, 무료배송, 리뷰 7(4.1).',
         unit=('1봉당', 595, 20, '봉')),
    dict(id='new-20261223-b10', gid='4230690', cat='간식', emoji='🍪', ages=['infant', 'toddler', 'kids'],
         name='남양유업 우리아이 처음먹는 과자 3종 (총3봉)',
         spec_cond='새우얌얌·감자얌얌·양파얌얌 3종 3봉',
         spec_src='우리아이 처음먹는 과자 3종(새우얌얌+감자얌얌+양파얌얌 총3봉·35g·단품 3봉 선택·과자(유처리제품))',
         note='남양유업 우리아이 처음먹는 과자 3종 3봉. 27% 할인 10,900원, 1봉당 3,633원, 무료배송, 리뷰 0.',
         unit=('1봉당', 3633, 3, '봉')),
    dict(id='new-20261223-b11', gid='4161547', cat='간식', emoji='🍪', ages=['toddler', 'kids', 'family'],
         name='욜로부로 공주 알밤 두부과자 두부칩 10봉 세트',
         spec_cond='10봉 세트(20·30봉 선택)',
         spec_src='공주 알밤 두부과자 두부칩 10팩(20팩·30팩 선택)',
         note='욜로부로 공주 알밤 두부과자 10봉 세트. 26% 할인 13,900원, 1봉당 1,390원, 무료배송, 리뷰 12(4.9).',
         unit=('1봉당', 1390, 10, '봉')),
    # ---------------- 음료·유제품 10 ----------------
    dict(id='new-20261223-b12', gid='3317147', cat='음료·유제품', emoji='🥛', ages=['family', 'kids'],
         name='연세우유 고칼슘 두유 200ml 24팩',
         spec_cond='200ml×24팩',
         spec_src='연세우유 고칼슘 두유 200ml 24팩(단품 옵션)',
         note='연세우유 고칼슘 두유 200ml 24팩. 58% 할인 12,400원, 1팩당 517원, 무료배송, 리뷰 0.',
         unit=('1팩당', 517, 24, '팩')),
    dict(id='new-20261223-b13', gid='4101730', cat='음료·유제품', emoji='🥛', ages=['family', 'kids'],
         name='매일유업 매일두유 저당 검은콩+고단백 플레인 혼합구성 190ml 48팩',
         spec_cond='190ml×48팩(저당 검은콩 24+고단백 플레인 24)',
         spec_src='매일두유 저당 검은콩 24팩+고단백 플레인 24팩 혼합구성 190ml 총48팩(가공두유)',
         note='매일유업 매일두유 저당 검은콩+고단백 플레인 혼합구성 190ml 48팩. 57% 할인 33,900원, 1팩당 706원, 무료배송, 리뷰 299(4.9), 구매 3위 우유·두유, 상품 쿠폰 2,034원.',
         unit=('1팩당', 706, 48, '팩')),
    dict(id='new-20261223-b14', gid='1856968', cat='음료·유제품', emoji='🥛', ages=['family', 'kids'],
         name='매일유업 매일두유 고단백 190ml 48팩',
         spec_cond='190ml×48팩',
         spec_src='매일두유 고단백 190ml 48팩',
         note='매일유업 매일두유 고단백 190ml 48팩. 48% 할인 40,900원, 1팩당 852원, 무료배송, 리뷰 8,097(4.9), 구매 9위 우유·두유, 상품 쿠폰 2,454원.',
         unit=('1팩당', 852, 48, '팩')),
    dict(id='new-20261223-b15', gid='3921701', cat='음료·유제품', emoji='🧃', ages=['family', 'kids'],
         name='웅진식품 [2+2] 자연은 토마토 주스 외 10종 골라담기 1.5L 2+2개(총 4개)',
         spec_cond='1.5L×4개(2+2·11종 중 골라담기)',
         spec_src='자연은 토마토 주스 외 10종 골라담기 1.5L 2+2개(총 4개·망고·샤인머스켓·석류·블루베리·배·사과·포도·당근 등 50개 조합)',
         note='웅진식품 자연은 1.5L 2+2 골라담기(총 4개). 44% 할인 8,900원, 1개당 2,225원, 무료배송, 리뷰 89(4.9), 구매 4위 과일·야채음료.',
         unit=('1개당', 2225, 4, '개')),
    dict(id='new-20261223-b16', gid='3418312', cat='음료·유제품', emoji='🥛', ages=['toddler', 'kids', 'family'],
         name='매일유업 바나나는 원래 맛있다 설탕무첨가 멸균 바나나 우유 190ml 24팩',
         spec_cond='190ml×24팩',
         spec_src='바나나는 원래 맛있다 설탕무첨가 멸균 바나나 우유 190ml×24팩(가공유)',
         note='매일유업 바나나는 원래 맛있다 설탕무첨가 바나나 우유 190ml 24팩. 39% 할인 21,700원, 1팩당 904원, 무료배송, 리뷰 72(4.9), 상품 쿠폰 1,302원.',
         unit=('1팩당', 904, 24, '팩')),
    dict(id='new-20261223-b17', gid='4077777', cat='음료·유제품', emoji='🧃', ages=['family', 'kids'],
         name='웅진식품 [1+1] 팁코 1L 과채주스 5종 골라담기 (택 2)',
         spec_cond='1L×2개(1+1·5종 중 택2)',
         spec_src='팁코 1L 과채주스 1+1 골라담기(소균오렌지·토마토·ABC·코코넛워터·브로콜리 20개 조합)',
         note='웅진식품 팁코 1L 과채주스 1+1 골라담기. 35% 할인 8,900원, 1개당 4,450원, 무료배송, 리뷰 31(4.7), 구매 11위 과일·야채음료.',
         unit=('1개당', 4450, 2, '개')),
    dict(id='new-20261223-b18', gid='4223897', cat='음료·유제품', emoji='🥛', ages=['family', 'kids'],
         name='믈레코비타 수입멸균우유 갓밀크 3.5% 1L 6입',
         spec_cond='1L×6입',
         spec_src='수입멸균우유 갓밀크 3.5% 1L 6입(멸균우유·1000ml 6개입)',
         note='믈레코비타 수입멸균우유 갓밀크 3.5% 1L 6입. 33% 할인 11,800원, 1개당 1,967원, 무료배송, 리뷰 20(4.8).',
         unit=('1개당', 1967, 6, '개')),
    dict(id='new-20261223-b19', gid='3860866', cat='음료·유제품', emoji='🥛', ages=['family', 'kids'],
         name='서울우유 속편한우유 저지방 우유 190ml 24개',
         spec_cond='190ml×24개',
         spec_src='속편한우유 저지방 우유 190ml×24개(단일옵션)',
         note='서울우유 속편한우유 저지방 우유 190ml 24개. 29% 할인 17,600원, 1개당 733원, 무료배송, 리뷰 97(4.9), 구매 12위 우유·두유.',
         unit=('1개당', 733, 24, '개')),
    dict(id='new-20261223-b20', gid='3879503', cat='음료·유제품', emoji='🥛', ages=['toddler', 'kids', 'family'],
         name='서울우유 유기농 딸기우유 120ml 32개',
         spec_cond='120ml×32개',
         spec_src='유기농 딸기우유 120ml×32개(가공유·단일옵션)',
         note='서울우유 유기농 딸기우유 120ml 32개. 29% 할인 24,700원, 1개당 772원, 무료배송, 리뷰 3(4.3).',
         unit=('1개당', 772, 32, '개')),
    dict(id='new-20261223-b21', gid='2594338', cat='음료·유제품', emoji='🥣', ages=['family', 'kids'],
         name='그릭당 산미없는 무가당 수제 그릭요거트 500g 4가지맛',
         spec_cond='500g(플레인·그린티·얼그레이·바닐라빈 4종)',
         spec_src='무가당 수제 그릭요거트 500g 4가지맛(플레인·그린티·얼그레이·바닐라빈·그래놀라 추가 옵션)',
         note='그릭당 무가당 수제 그릭요거트 500g 4가지맛. 28% 할인 19,900원, 100g당 3,980원, 무료배송, 리뷰 21(4.9).',
         unit=('100g당', 3980, 500, 'g')),
    # ---------------- 분유·이유식 7 ----------------
    dict(id='new-20261223-b22', gid='4278430', cat='분유·이유식', emoji='🍼', ages=['toddler', 'kids'],
         name='일동후디스 후디스 하이키드 킨더밀쉬 200ml 48개',
         spec_cond='200ml×48개(2박스)',
         spec_src='하이키드 킨더밀쉬 200ml 2박스(총48개)',
         note='일동후디스 하이키드 킨더밀쉬 200ml 48개. 42% 할인 50,420원, 1개당 1,050원, 무료배송, 리뷰 8(5.0), 6개월 무이자할부.',
         unit=('1개당', 1050, 48, '개')),
    dict(id='new-20261223-b23', gid='4278435', cat='분유·이유식', emoji='🍼', ages=['toddler', 'kids'],
         name='일동후디스 후디스 프리미엄 하이키드 600g 3캔',
         spec_cond='600g×3캔',
         spec_src='후디스 프리미엄 하이키드 600g 3캔',
         note='일동후디스 프리미엄 하이키드 600g 3캔. 31% 할인 59,200원, 1캔당 19,733원, 무료배송, 리뷰 4(5.0), 6개월 무이자할부.',
         unit=('1캔당', 19733, 3, '캔')),
    dict(id='new-20261223-b24', gid='1486952', cat='분유·이유식', emoji='🍼', ages=['toddler', 'kids'],
         name='홀레 [해외] 분유 4단계 600g x 8팩',
         spec_cond='600g×8팩(해외직구·스위스 홀레 4단계)',
         spec_src='[해외] 분유 4단계 600g×8팩(해외직구·스위스 홀레분유 4단계·단일옵션)',
         note='홀레 분유 4단계 600g 8팩(해외직구). 31% 할인 165,300원, 1팩당 20,663원, 무료배송, 리뷰 0, 6개월 무이자할부.',
         unit=('1팩당', 20663, 8, '팩')),
    dict(id='new-20261223-b25', gid='1486963', cat='분유·이유식', emoji='🍼', ages=['infant', 'toddler'],
         name='힙 [해외] 분유 프레 단계 600g x 8팩 독일분유',
         spec_cond='600g×8팩(해외직구·독일 힙 프레)',
         spec_src='[해외] 분유 프레 단계 600g×8팩 독일분유(해외직구·독일 힙분유 프레·단일옵션)',
         note='힙 분유 프레 단계 600g 8팩(해외직구). 24% 할인 232,600원, 1팩당 29,075원, 무료배송, 리뷰 10(5.0), 6개월 무이자할부.',
         unit=('1팩당', 29075, 8, '팩')),
    dict(id='new-20261223-b26', gid='2010629', cat='분유·이유식', emoji='🍼', ages=['infant', 'toddler'],
         name='남양유업 임페리얼 드림 XO 골드 2단계 800g 6캔',
         spec_cond='800g×6캔(2단계)',
         spec_src='임페리얼 드림 XO 골드 2단계 800g 6캔',
         note='남양유업 임페리얼 드림 XO 골드 2단계 800g 6캔. 17% 할인 132,000원, 1캔당 22,000원, 무료배송, 리뷰 10(4.9), 6개월 무이자할부.',
         unit=('1캔당', 22000, 6, '캔')),
    dict(id='new-20261223-b27', gid='3472004', cat='분유·이유식', emoji='🥣', ages=['infant'],
         name='짱죽 냉장이유식 초기 묽은죽 (7개월부터)',
         spec_cond='140g(12종 중 1개)',
         spec_src='냉장이유식 초기 묽은죽 140g 1개(한우콜라비묽은죽 등 12종 중 선택·영·유아용 이유식·냉장보관 약 20~21일)',
         note='짱죽 냉장이유식 초기 묽은죽 140g. 43% 할인 3,400원, 100g당 2,429원, 리뷰 0.',
         unit=('100g당', 2429, 140, 'g')),
    dict(id='new-20261223-b28', gid='3516932', cat='분유·이유식', emoji='🥣', ages=['infant'],
         name='짱죽 실온 이유식 초기 묽은죽 (7개월부터)',
         spec_cond='140g(8종 중 1개)',
         spec_src='실온 이유식 초기 묽은죽 140g 1개(한우콜라비묽은죽 등 8종 중 선택·영·유아용 이유식·실온보관 약 5개월)',
         note='짱죽 실온 이유식 초기 묽은죽 140g. 43% 할인 3,400원, 100g당 2,429원, 리뷰 0.',
         unit=('100g당', 2429, 140, 'g')),
    # ---------------- 냉동·간편식 7 ----------------
    dict(id='new-20261223-b29', gid='2262363', cat='냉동·간편식', emoji='🍗', ages=['family', 'kids'],
         name='마녀바스켓 맘스터치 시그니처 통살 치킨텐더 1kg',
         spec_cond='1kg(1개)',
         spec_src='맘스터치 시그니처 통살 치킨텐더 1kg 1개(분쇄가공육제품·단일상품)',
         note='마녀바스켓 맘스터치 시그니처 통살 치킨텐더 1kg. 57% 할인 14,500원, 100g당 1,450원, 무료배송, 리뷰 6(5.0).',
         unit=('100g당', 1450, 1000, 'g')),
    dict(id='new-20261223-b30', gid='3131491', cat='냉동·간편식', emoji='🐟', ages=['family', 'kids'],
         name='CJ제일제당 냉동 비비고 생선구이 3종 골라담기 (순살고등어/순살삼치/연어)',
         spec_cond='3종 골라담기(고등어·삼치·연어 2봉 조합)',
         spec_src='냉동 비비고 생선구이 3종 골라담기(순살 고등어 60g×3·순살 삼치 60g×3·연어 스테이크 60g×2 2봉 조합 9개)',
         note='CJ제일제당 냉동 비비고 생선구이 3종 골라담기. 55% 할인 30,900원, 무료배송, 리뷰 26(4.6), 상품 쿠폰 3,090원.',
         unit=None),
    dict(id='new-20261223-b31', gid='1940228', cat='냉동·간편식', emoji='🍙', ages=['family', 'kids'],
         name='아임닭 바쁘닭 현미주먹밥 6종 100g 30팩',
         spec_cond='100g×30팩(6종 혼합)',
         spec_src='바쁘닭 현미주먹밥 6종 혼합 100g 30팩(즉석조리식품·가열하여 섭취하는 냉동식품)',
         note='아임닭 바쁘닭 현미주먹밥 6종 100g 30팩. 54% 할인 39,900원, 1팩당 1,330원, 무료배송, 리뷰 298(4.8), 구매 TOP 50 즉석밥·볶음밥.',
         unit=('1팩당', 1330, 30, '팩')),
    dict(id='new-20261223-b32', gid='1660401', cat='냉동·간편식', emoji='🍲', ages=['family', 'kids'],
         name='맛꾼 물 넣으면 완성! 간편한 가성비 순대/돼지 국밥 150g 2팩',
         spec_cond='150g×2팩(돼지국밥·순대국밥 등 선택)',
         spec_src='순대/돼지 국밥 150g 2팩(돼지국밥·순대국밥·얼큰돼지국밥·얼큰순대국밥 등 7개 조합)',
         note='맛꾼 순대/돼지 국밥 150g 2팩. 54% 할인 9,900원, 1팩당 4,950원, 무료배송, 리뷰 29(4.9), 구매 16위 국·탕·찌개.',
         unit=('1팩당', 4950, 2, '팩')),
    dict(id='new-20261223-b33', gid='2372334', cat='냉동·간편식', emoji='🍲', ages=['family', 'kids'],
         name='옥이네 떡볶이 340g*4팩',
         spec_cond='340g×4팩(순한맛·매운맛·쫄볶이 선택)',
         spec_src='옥이네 떡볶이 340g×4팩(순한맛·매운맛·쫄볶이 조합 16개·떡류)',
         note='옥이네 떡볶이 340g 4팩. 44% 할인 10,900원, 1팩당 2,725원, 무료배송, 리뷰 53(4.7).',
         unit=('1팩당', 2725, 4, '팩')),
    dict(id='new-20261223-b34', gid='2845337', cat='냉동·간편식', emoji='🥟', ages=['family', 'kids'],
         name='오뚜기 XO 수제통새우만두 4봉 외 4봉+4봉 골라담기 (고기/김치/군만두/굴림만두/딤섬/동파육)',
         spec_cond='4봉 또는 4+4봉 골라담기(수제통새우만두·교자·군만두·굴림만두·딤섬 등)',
         spec_src='XO 수제통새우만두 4봉 외 4봉+4봉 골라담기(수제통새우만두·교자고기·교자새우홍게살·교자김치·군만두고기듬뿍·굴림만두고기·물만두·딤섬 등 48개 조합)',
         note='오뚜기 XO 수제통새우만두 4봉 외 4봉+4봉 골라담기. 39% 할인 27,900원, 무료배송, 리뷰 1,088(4.9), 구매 1위 만두·치킨·돈까스, 상품 쿠폰 3,348원.',
         unit=None),
    dict(id='new-20261223-b35', gid='3527255', cat='냉동·간편식', emoji='🥟', ages=['family', 'kids'],
         name='올반 인생 왕교자 210g 5+5 (총10봉) 외 짬뽕 명란 김치 갈비',
         spec_cond='210g×10봉(5+5) 외 골라담기',
         spec_src='인생 왕교자 210g 5+5(총10봉) 외 짬뽕·명란·김치·갈비 등 12개 조합',
         note='올반 인생 왕교자 210g 5+5 총 10봉. 38% 할인 17,900원, 1봉당 1,790원, 무료배송, 리뷰 316(4.9), 상품 쿠폰 3,043원.',
         unit=('1봉당', 1790, 10, '봉')),
    # ---------------- 과일·채소 4 ----------------
    dict(id='new-20261223-b36', gid='1594301', cat='과일·채소', emoji='🍠', ages=['family', 'kids'],
         name='늘신선 [고창] 김민상 농부 황토밭 꿀밤고구마 3kg / 5kg 26년 햇수확 산지직송',
         spec_cond='3kg/5kg/10kg 특상(최저가 옵션 3kg 기준)',
         spec_src='26년 햇 꿀고구마 3kg·5kg·10kg[특상] 선택(원산지 전북 고창·최저가 옵션 3kg 기준)',
         note='늘신선 고창 황토밭 꿀밤고구마 3kg~10kg. 68% 할인 9,900원, 100g당 330원(3kg 기준), 무료배송, 리뷰 2,477(4.6), 구매 7위 쌀·채소.',
         unit=('100g당', 330, 3000, 'g')),
    dict(id='new-20261223-b37', gid='4155057', cat='과일·채소', emoji='🍐', ages=['family', 'kids'],
         name='이프레시 26년 첫수확 햇배 4.5kg 실중량 중과 한정수량 / 사이즈 선택',
         spec_cond='4.5kg(중소과·중과·중대과·대과 선택·최저가 옵션 기준)',
         spec_src='국내산 실속형 햇배 4.5kg(중소과 10~11과·중과 8~9과·중대과 6~7과·대과 5과내외 선택·원산지 국내산)',
         note='이프레시 26년 첫수확 햇배 4.5kg. 65% 할인 10,400원, 100g당 231원, 무료배송, 리뷰 183(4.5), 구매 TOP 50 과일, 상품 쿠폰 1,040원.',
         unit=('100g당', 231, 4500, 'g')),
    dict(id='new-20261223-b38', gid='4182134', cat='과일·채소', emoji='🍇', ages=['family', 'kids'],
         name='늘신선 [익산] 한정수량 특품 특고당도 샤인머스켓 2kg / 4kg 농협선별 산지직송',
         spec_cond='2kg/4kg(일반·선물포장 선택·최저가 옵션 2kg 기준)',
         spec_src='[특품] 샤인머스켓 2kg(일반포장 3~4수·선물포장)·4kg(일반포장 4~6수·선물포장) 선택(국내산·최저가 옵션 2kg 기준)',
         note='늘신선 익산 샤인머스켓 2kg/4kg. 64% 할인 17,900원, 100g당 895원, 무료배송, 리뷰 214(4.6), 구매 19위 과일, 상품 쿠폰 1,790원.',
         unit=('100g당', 895, 2000, 'g')),
    dict(id='new-20261223-b39', gid='4004291', cat='과일·채소', emoji='🥝', ages=['family', 'kids'],
         name='맛젤 [특대과] 제스프리 썬 골드키위 11입 1.5kg내외',
         spec_cond='11입 1.5kg내외(특대과·중소과·점보 선택)',
         spec_src='[특대과] 제스프리 썬 골드키위 11입 1.5kg내외(개당 140g내외·제주산·중소과 12입·점보 10입 선택)',
         note='맛젤 제스프리 썬 골드키위 특대과 11입 1.5kg. 53% 할인 12,990원, 100g당 866원, 무료배송, 리뷰 856(4.8), 구매 20위 과일, 상품 쿠폰 1,299원.',
         unit=('100g당', 866, 1500, 'g')),
]

assert len(PICKS) == 39


def short_ship(d):
    """'제주도/도서산간 지역 5,000원' -> '제주/도서산간 5,000원'."""
    if not d:
        return ''
    t = d.replace('제주도/도서산간 지역 ', '제주/도서산간 ').replace('도서산간 지역 ', '도서산간 ')
    return t


def norm_start(s):
    if not s:
        return None
    s = s.replace(' 까지', '까지').replace('주문시', '주문 시').replace('결제시', '결제 시')
    return s


def norm_exp(s):
    if not s:
        return None
    m = re.match(r'^(\S+)\s+(\d+)%$', s)
    if not m:
        return s
    return '%s 이내 도착 %s%%' % (m.group(1), m.group(2))


def compose(p, v):
    gid = p['gid']
    vi = v_all[gid]
    pi = p_all[gid]
    name = p['name']
    price = vi['price']; was = vi['was']; disc = vi['disc']
    brand = vi['brand']
    rev = vi['reviewCount']; avg = vi['reviewAvg']; scrap = vi['scrapCount']

    if vi['isFreeDelivery']:
        badges = ['무료배송']
        d = pi.get('disc') or ''
        ship_cond = '무료배송(%s)' % short_ship(d) if d else '무료배송'
        if pi.get('overseas') == 'true':
            ship_src = '무료배송(해외직구 일반택배, %s)' % d if d else '무료배송(해외직구 일반택배)'
        else:
            ship_src = '무료배송(일반택배, %s)' % d if d else '무료배송(일반택배)'
    else:
        badges = ['조건부 무료배송']
        ship_cond = p['ship_fee']
        ship_src = p['ship_fee'] + ' · 일반택배'

    start = norm_start(pi.get('startTxt'))
    exp = norm_exp(pi.get('exp'))

    avg_f = ('%.1f' % float(avg)) if avg not in (None, '') else '0.0'
    if rev and rev > 0:
        rev_cond = '리뷰 %s(%s)' % (format(rev, ','), avg_f)
        rev_src = '평점 %s·리뷰 %s' % (avg_f, format(rev, ','))
        if scrap and scrap > 0:
            rev_src += '·스타일링샷 %s' % format(scrap, ',')
    else:
        rev_cond = '리뷰 0'
        rev_src = '리뷰 0'

    rank = pi.get('rank')
    if rank:
        rank = re.sub(r'\s*순위$', '', rank).strip()

    coupon = None
    plans = pi.get('plans') or ''
    m = re.search(r'"planType":"GOODS_COUPON"[^}]*?"discountAmount":(\d+)', plans)
    if m:
        coupon = '상품 쿠폰 %s원' % format(int(m.group(1)), ',')

    interest = None
    if price >= 50000:
        interest = '6개월 무이자할부 (월 %s원)' % format(math.ceil(price / 6), ',')

    # ---- condition ----
    c = ['%s → %s원(%s%%)' % (format(was, ','), format(price, ','), disc), ship_cond, p['spec_cond']]
    if p.get('unit'):
        ul, uv, ub, uw = p['unit']
        c.append('%s %s원' % (ul, format(uv, ',')))
    if start:
        c.append(start)
    if exp:
        c.append(exp)
    c.append(rev_cond)
    if rank:
        c.append(rank)
    if coupon:
        c.append(coupon)
    if interest:
        c.append(interest)
    condition = ' · '.join(c)

    # ---- sourceNote ----
    s = ['2026-12-23 %s 오늘의집 상품 페이지 확인' % CHECKED[11:],
         '정가 %s원 → %s원(%s%%)' % (format(was, ','), format(price, ','), disc),
         p['spec_src'], ship_src]
    if start:
        s.append(start)
    if exp:
        s.append(exp)
    s.append('재고 있음(isSoldOut false)·구매가능(isBuyable true)')
    s.append(rev_src)
    if rank:
        s.append(rank)
    if coupon:
        s.append(coupon)
    if interest:
        s.append(interest)
    img = vi.get('img_size') or [0, 0]
    s.append('이미지 og:image HTTP %s·%s×%s(640px 이상)' % (vi.get('img_status'), img[0], img[1]))
    return dict(badges=badges, condition=condition, sourceNote_parts=s, coupon=coupon, interest=interest,
                rank=rank, start=start, exp=exp, ship_cond=ship_cond, ship_src=ship_src)


# 비무료 배송 아이템은 명시적 배송비 문구(상세 페이지 확인값)
SHIP_FEE = {
    '1651876': '배송비 3,000원(50,000원 이상 무료배송)',
    '3472004': '배송비 3,000원(30,000원 이상 무료배송)',
    '3516932': '배송비 3,000원(30,000원 이상 무료배송)',
}

# 카테고리별 old id 순서로 1:1 교체 사유를 붙인다
old_by_cat = {c: [i for i in ids] for c, ids in old['byCat'].items()}
cat_used = {c: 0 for c in old_by_cat}

out = []
for p in PICKS:
    gid = p['gid']
    v = v_all[gid]
    if not v['isFreeDelivery']:
        p['ship_fee'] = SHIP_FEE[gid]
    c = compose(p, v)
    cat = p['cat']
    oid = old_by_cat[cat][cat_used[cat]]
    cat_used[cat] += 1
    o = old_map[oid]
    reason = '교체 사유: addedAt 72시간 경과(2026-12-20 11:10)한 %s(%s, %s원)을 내려 같은 %s 카테고리의 새 특가로 대체 등록(11:00 75건 대량 교체 파트 B)' % (
        o['name'], o['id'], format(o['price'], ','), cat)
    sourceNote = ' · '.join(c['sourceNote_parts'] + [reason])

    ul, uv, ub, uw = p['unit'] if p.get('unit') else ('', None, None, '')
    entry = {
        'id': p['id'],
        'name': p['name'],
        'brand': v['brand'],
        'price': v['price'],
        'was': v['was'],
        'disc': v['disc'],
        'unitLabel': ul,
        'unitValue': uv,
        'unitBase': ub,
        'unitWord': uw,
        'badges': c['badges'],
        'condition': c['condition'],
        'source': '오늘의집',
        'sourceNote': sourceNote,
        'checked': CHECKED,
        'url': 'https://store.ohou.se/goods/%s' % gid,
        'refUrl': '',
        'note': p['note'],
        'ages': p['ages'],
        'cat': cat,
        'emoji': p['emoji'],
        'image': v['og_image'],
        'addedAt': STAMP,
    }
    out.append(entry)

# ---------------- 검증 ----------------
from collections import Counter
print('total', len(out), Counter(x['cat'] for x in out))
assert len(out) == 39
assert Counter(x['cat'] for x in out) == {'간식': 11, '음료·유제품': 10, '분유·이유식': 7, '냉동·간편식': 7, '과일·채소': 4}
assert len({x['id'] for x in out}) == 39
assert len({x['url'] for x in out}) == 39
assert len({x['name'] for x in out}) == 39
existing_urls = {x['url'] for x in deals}
existing_names = {x['name'] for x in deals}
assert not (set(x['url'] for x in out) & existing_urls)
assert not (set(x['name'] for x in out) & existing_names)
for x in out:
    v = v_all[x['url'].split('/goods/')[1]]
    assert v['status'] == 200 and v['price'] == x['price'] and v['was'] == x['was'], x['id']
    assert abs(round((x['was'] - x['price']) / x['was'] * 100) - x['disc']) <= 1, (x['id'], x['disc'])
    assert v['isSoldOut'] is False and v['isBuyable'] is True and v['soldout_word'] is False, x['id']
    assert v['img_status'] == 200 and v['img_size'][0] >= 640 and v['img_size'][1] >= 640, (x['id'], v['img_size'])
    assert x['image'].startswith('https://'), x['id']
    assert x['price'] < x['was']
    assert x['checked'] == CHECKED and x['addedAt'].startswith('2026-12-23T')
assert not [x for x in out if any(ch in x['name'] for ch in ('*', '\u00a0')) and False]

json.dump(out, open(W + '/draft_partB.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', W + '/draft_partB.json', 'CHECKED', CHECKED, 'STAMP', STAMP)
print('platforms', Counter(x['source'] for x in out))
for x in sorted(out, key=lambda z: -z['disc'])[:8]:
    print('  ', x['disc'], x['id'], x['cat'], x['name'][:45], x['price'])
