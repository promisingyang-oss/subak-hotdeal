# -*- coding: utf-8 -*-
"""2026-12-17 07시 오늘공구 50건 초안 생성 (draft_gonggu.json만 씀. deals.json 건드리지 않음)"""
import json, re, datetime, subprocess

TODAY = datetime.date(2026, 12, 17)
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M')

parent_map = {
    '유아동': '유아동', '유아도서': '유아동', '완구/교구': '유아동', '베이비패션': '유아동',
    '유아용품': '유아동', '어린이건강': '유아동',
    '신발': '패션/잡화', '여성의류': '패션/잡화', '홈웨어': '패션/잡화', '패션/잡화': '패션/잡화',
    '식품': '식품', '신선식품': '식품', '가공식품': '식품', '과자/간식': '식품',
    '생활가전': '가전/디지털', '가전/디지털': '가전/디지털',
    '주방용품': '주방용품', '냄비/프라이팬': '주방용품',
    '생활용품': '생활용품', '생활잡화': '생활용품', '세탁/청소': '생활용품', '욕실용품': '생활용품', '침구': '생활용품',
    '홈인테리어': '홈인테리어', '패브릭': '홈인테리어', '홈데코/소품': '홈인테리어',
    '여행/티켓': '여행/티켓', '뷰티/미용': '뷰티/미용', '건강': '건강', '다이어트': '건강',
}

# rank, code, dealId, deadline(배지), period, leaf category, parent slug, poster path, title, hostName, price, orig, disc
ROWS = [
 (1,'DXlKCVUEYQN','1338436','오늘마감!','12/14(월) 오전 10시 ~ 12/17(목) 까지','유아동',    'kids','carousel/023_thumbnail.webp','두두스토리 그림자극장 x 네쇼라','하짱네🏡 | 꿀팁 • 육아살림템 | 김지수',110000,219000,50),
 (2,'DXERiC4CUqQ','1376387','오늘마감!','12/15(화) ~ 12/17(목) 까지','유아용품',                 'kids','poster/1f0ipwc0w4_thumbnail.webp','키즈네임 파우치 / 양치컵 / 고리수건','젤리또리 l 지혜 l 유나유준맘',9800,None,None),
 (3,'DXnFpymELwq','1376388','마감 3일전','12/14(월) 오전 10시 ~ 12/20(일) 까지','유아동',            'kids','carousel/5vm_thumbnail.webp','비나잇 가열식 가습기','스너블홈☁️🫧 | 육아 • 리빙 • 홈쿡',179000,259000,31),
 (4,'DX5sNubFwh9','1381622','마감 3일전','12/17(목) ~ 12/20(일) 오전 9시 까지','유아용품',          'kids','poster/0og8f25kl7_thumbnail.webp','블루래빗 골라담기 1만원대 핫딜(-40%)🔥','빼로맘 | 임신 • 육아 꿀팁',19200,32000,40),
 (5,'DXI9ijpjUnU','1371180','오늘마감!','12/15(화) ~ 12/17(목) 까지','유아동',                    'kids','poster/0q3cvvea1n_thumbnail.webp','베어블리 소프트블럭','미니멀맘ㅣ육아템 • 육아꿀팁 • 육아정보',19900,40000,50),
 (6,'DWVOsUPEtyf','1351669','마감 1일전','12/14(월) ~ 12/18(금) 까지','유아동',                   'kids','carousel/0h5_thumbnail.webp','아티바바블럭 (3차)','리틀혀니 | 육아정보 · 공구 · 아동복 · 육아템',23800,None,None),
 (7,'DWaLXmTjxjm','1294504','마감 4일전','12/14(월) ~ 12/21(월) 까지','베이비패션',               'kids','carousel/0vb_thumbnail.webp','🎀오뜨베베 아기옷 공구 모음전🎀','봄해쭈니맘👶',11700,49000,76),
 (8,'DXd3RaFEz6I','1371488','오늘마감!','12/14(월) ~ 12/17(목) 까지','유아용품',                  'kids','carousel/0i1_thumbnail.webp','러닝리소스 똑똑한 장난감 OPEN!','가을이네𝜗ৎ',17500,38000,54),
 (9,'DWV7-xAkSZY','1316074','마감 4일전','12/14(월) ~ 12/21(월) 까지','완구/교구',                'kids','carousel/0my_thumbnail.webp','비지북🎅 크리스마스 특가🎄','봄해쭈니맘👶',49000,129000,62),
 (10,'DWgpCYYJBxc','1328279','마감 5일전','12/15(화) ~ 12/22(화) 까지','패션/잡화',              'fashion','carousel/0w9_thumbnail.webp','UGG호주 정품어그 (온 가족 커플어그💖)','유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',55000,345000,84),
 (11,'DXwzO5UDr1z','1369082','오늘마감!','12/14(월) 밤 9시 ~ 12/17(목) 까지','냄비/프라이팬',      'kitchen','poster/07xic9ekax_thumbnail.webp','락앤락 데켓 쿡플레이트','쩝대장ㅣ라면레시피 간식추천 초간단레시피',106000,197000,46),
 (12,'DWEz6n7k3Wp','1243641','마감 6일전','12/16(수) ~ 12/23(수) 오전 10시 까지','주방용품',        'kitchen','poster/1do_thumbnail.webp','요즘 제일 핫한 가위죠!!❤️ 1개만 구매해도 6,900원에 무료배송‼️','하유네 ꔚ yumi Sim🍀',6900,11900,42),
 (13,'DWTwcfkktxt','1255984','마감 4일전','12/14(월) ~ 12/21(월) 까지','신발',                     'fashion','poster/0wcm1x5hrb_thumbnail.webp','호주어그 미국어그 어그 공구','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',90200,None,None),
 (14,'DWJ1zNcSZi_','1274635','마감 4일전','12/14(월) ~ 12/21(월) 까지','완구/교구',               'kids','poster/0rbmpr7ke4_thumbnail.webp','옴모크레용','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',21900,59900,63),
 (15,'DWbVyunkzgm','1391012','마감 5일전','12/16(수) 오전 10시 ~ 12/22(화) 까지','유아동',          'kids','carousel/0g2_thumbnail.webp','아넬라 퓨레 연말 특가 공구','으노맘 | 데일리으노마켓',36500,81600,55),
 (16,'DXq8WwWjS8N','1389069','마감 3일전','12/16(수) 오전 10시 ~ 12/20(일) 까지','완구/교구',       'kids','carousel/0of_thumbnail.webp','다원몬테소리 원목 명칭 퍼즐','윤우',18900,28000,32),
 (17,'DX6xvSGjRfJ','1331624','마감 6일전','12/16(수) ~ 12/23(수) 까지','유아동',                   'kids','poster/1bi_thumbnail.webp','한정수량🍀5만원대 세사온라인 어린이집 낮잠이불 단독특가','미쁘주 · 장주혜 | 리빙 · 육아템',59000,198000,70),
 (18,'DX0WYm-kxH7','1337853','마감 1일전','12/15(화) ~ 12/18(금) 까지','유아동',                  'kids','poster/03136ngxnv_thumbnail.webp','👩‍🍳 우디푸디 주방놀이 (소꿉놀이계의 에르메스 / 내장 자석 🧲 프리미엄 소재)','다미랜드 | 다미맘🤍 몬테소리·책육아·육아꿀팁',55000,220000,75),
 (19,'DWbt7JNgqjV','1351065','마감 3일전','12/17(목) ~ 12/20(일) 까지','완구/교구',               'kids','poster/0tulb1e8fu_thumbnail.webp','리틀홈 마켓놀이 주방놀이','젤리또리 l 지혜 l 유나유준맘',34300,None,None),
 (20,'DW-RqMzDg0f','1360696','마감 1일전','12/14(월) ~ 12/18(금) 까지','어린이건강',              'kids','carousel/0bz_thumbnail.webp','파파허그 유아용 마스크','무끼 | 육아·먹거리·자기관리',7000,8500,18),
 (21,'DXYLBwVkSlZ','1255978','마감 4일전','12/14(월) ~ 12/21(월) 까지','유아도서',                'kids','poster/0jwhu5kbji_thumbnail.webp','(EBS방영) 까이유 한글&영어 보드북 시리즈','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',53900,153000,65),
 (22,'DX3wXTBizD7','1247447','마감 6일전','12/16(수) ~ 12/23(수) 까지','뷰티/미용',                 'beauty','poster/18r_thumbnail.webp','올리브영 1위 앰플 1+1 핫딜 ! ❤️','하유네 ꔚ yumi Sim🍀',24900,48000,48),
 (23,'DXNzkaYvenU','1371094','마감 3일전','12/16(수) ~ 12/20(일) 까지','유아동',                  'kids','carousel/08h_thumbnail.webp','킨즈 마이 베이비북 비지북','─── 예준 | 𝒀𝒆𝒋𝒖𝒏 ───',49800,108000,54),
 (24,'DXOq0sMmjJ6','1339581','마감 2일전','12/12(토) 낮 12시 ~ 12/19(토) 밤 11시 까지','패션/잡화','fashion','carousel/0q5_thumbnail.webp','블랙 프라이데이 2차','시앙제이 정서연 | 84년생 아들맘',31300,99000,68),
 (25,'DXTF8XBD2DD','1335947','오픈 2일전','12/19(토) ~ 12/22(화) 까지','유아동',                  'kids','carousel/09n_thumbnail.webp','플레이맥스 과일자르기 소꿉놀이장난감 장난감카트','실버맘 | 실속있는 육아템 추천 🤍',19900,40000,50),
 (26,'DX3Tb4xC3fp','1328288','마감 5일전','12/15(화) ~ 12/22(화) 까지','유아동',                  'kids','carousel/02q_thumbnail.webp','뉴이 휴대용부스터 휴대용의자 외출꿀템','유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',49800,99800,50),
 (27,'DXEkfoMEWPB','1255988','마감 4일전','12/14(월) ~ 12/21(월) 까지','가공식품',                 'food','carousel/1lg_thumbnail.webp','경자국밥 4+1 (순대국밥, 돼지국밥)','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',6900,9900,30),
 (28,'DXYfMcVECJX','1335923','오늘마감!','12/15(화) 오전 9시 ~ 12/17(목) 까지','유아용품',        'kids','poster/0byvy4wrha_thumbnail.webp','소중한습관 물티슈 폼 패드 비데티슈','젤리또리 l 지혜 l 유나유준맘',19500,None,None),
 (29,'DWe8gSUEVak','1256021','마감 4일전','12/14(월) ~ 12/21(월) 까지','유아도서',                'kids','carousel/0xr_thumbnail.webp','튤립사운드북 & 아이스크림봉봉','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',32650,73520,56),
 (30,'DXYfV-dkg7z','1270840','마감 4일전','12/14(월) ~ 12/21(월) 까지','유아도서',                'kids','poster/0rn9kp0xeq_thumbnail.webp','추피 한글 & 영어 전집','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',178500,None,None),
 (31,'DXHi392iXkQ','1338725','마감 4일전','12/14(월) ~ 12/21(월) 까지','신선식품',                 'food','carousel/0fm_thumbnail.webp','난각번호 1번란 오복란','빵소리ㅣ신상, 신메뉴 리뷰ㅣ여수 현지인 정보',7900,None,None),
 (32,'DXFD33Njaqj','1382077','마감 4일전','12/16(수) 오전 11시 ~ 12/21(월) 까지','다이어트',          'health','carousel/0r9_thumbnail.webp','뉴치트 쉐이크','공지원 | 현실적인 자기관리✨',147900,320000,54),
 (33,'DW2eLY6Dej9','1383758','마감 6일전','12/16(수) ~ 12/23(수) 까지','신발',                     'fashion','carousel/0fc_thumbnail.webp','호주 어그 신상 최대보유 마켓 🔥','오늘희',71100,217800,67),
 (34,'DXL9BXbi1nb','1375715','마감 5일전','12/15(화) ~ 12/22(화) 까지','생활잡화',                'living','poster/197_thumbnail.webp','1.2L 대용량 텀블러가 14,900원 !!❤️1.2L 대용량 텀블러','하유네 ꔚ yumi Sim🍀',14900,21900,32),
 (35,'DXGGIGTgTDZ','1299143','마감 6일전','12/16(수) ~ 12/23(수) 까지','생활용품',                 'living','poster/1is_thumbnail.webp','뉴컬러 출시 [시즌3] 데일리 텀블러 350ml/450ml','하유네 ꔚ yumi Sim🍀',8900,15900,44),
 (36,'DXwnIlnkQki','1340731','마감 2일전','12/12(토) 밤 9시 ~ 12/19(토) 밤 11시 까지','유아도서',  'kids','poster/1hi_thumbnail.webp','공룡 대발이 생활동화 만나요 배워요','으노맘 | 데일리으노마켓',88200,140000,37),
 (37,'DWYVMP7AfyB','1256009','마감 4일전','12/14(월) ~ 12/21(월) 까지','세탁/청소',                'living','carousel/0be_thumbnail.webp','데코아르자동센서휴지통','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',39900,69800,43),
 (38,'DX8EGM6EAYG','1352944','마감 4일전','12/14(월) ~ 12/21(월) 까지','유아동',                   'kids','poster/0p7kp5ubts_thumbnail.webp','정품)) 팬콧 하프넥 티셔츠 4900원 !!','아동복공구 육아용품공구 아동복핫딜 유아복 l 노아모아',4900,29900,84),
 (39,'DXebRCXEsPx','1336459','마감 4일전','12/16(수) ~ 12/21(월) 오전 11시 까지','건강',             'health','poster/1s5_thumbnail.webp','이벤트⭐첫 공구 1만개 가까이 판매된 코앤텍 !','하유네 ꔚ yumi Sim🍀',14200,30000,53),
 # 식품 인기순 보충 (09now 전체 인기순 목록이 39위에서 끝나, 겹치지 않는 식품 인기순 상위에서 이어 붙임)
 (40,'DX0iqhwE5re','1256017','마감 4일전','12/14(월) ~ 12/21(월) 까지','과자/간식',                'food','carousel/097_thumbnail.webp','우리별피자 특별가 공구','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',11900,None,None),
 (41,'DXWooqUDkCy','1282935','마감 6일전','12/16(수) ~ 12/23(수) 까지','식품',                      'food','carousel/0it_thumbnail.webp','요리꿀템 ! 모두의푸드 야채/사골/멸치육수 오픈했어요.','하유네 ꔚ yumi Sim🍀',7900,9900,20),
 (42,'DWlV42OkjWJ','1341200','마감 1일전','12/11(금) ~ 12/18(금) 까지','과자/간식',                 'food','poster/1dd_thumbnail.webp','13겹 요즘제일핫한 겹겹이찹쌀떡 핫딜 택배로 편하게‼️','윈윈픽 WINWINPICK 다이어트 이너뷰티 에스테틱화장품',14900,78000,81),
 (43,'DXiuLESkA9k','1304626','마감 4일전','12/14(월) ~ 12/21(월) 까지','과자/간식',                'food','carousel/0za_thumbnail.webp','마이키즈 공구','닌자초퍼 꼬비도비 선풍기 냉감이불 공구중',28900,32900,12),
 (44,'DX8EOfOHdmN','1383140','마감 3일전','12/15(화) 밤 11시 ~ 12/20(일) 까지','식품',              'food','carousel/0le_thumbnail.webp','미쁨곰탕 첨가물 제로 한우 100% 곰탕(7팩)','유누유노맘 | 육아 큐레이터 | 윤선혜 🎀',396000,638000,38),
 (45,'DWMijTOm4eS','1332835','마감 6일전','12/16(수) ~ 12/23(수) 까지','식품',                      'food','poster/135_thumbnail.webp','하유맘 백번추천 닭갈비❤️정말 맛있는 닭갈비','하유네 ꔚ yumi Sim🍀',16900,23900,29),
 (46,'DXd2Xvwj4ui','1388978','마감 4일전','12/16(수) ~ 12/21(월) 오전 10시 까지','식품',            'food','carousel/0iz_thumbnail.webp','어설랑 우리아이 첫 인생어묵','보미파파 | 아기 간식·유아식',44300,55600,20),
 (47,'DXKgaqGiHoE','1389723','마감 3일전','12/16(수) 오전 10시 ~ 12/20(일) 까지','과자/간식',       'food','poster/1h6_thumbnail.webp','또또맘 인기 간식 모음전','하이얀 | 삼남매 육아 •살림',19900,70000,72),
 (48,'DWBghp2m5An','1282989','마감 6일전','12/16(수) ~ 12/23(수) 오전 11시 까지','식품',             'food','poster/1ts_thumbnail.webp','호빵과 찐빵의 장점만 모아~모아~❤️불란서 우유찐빵','하유네 ꔚ yumi Sim🍀',10900,14900,27),
 (49,'DXENAXZkT28','1389077','마감 6일전','12/16(수) 오전 11시 ~ 12/23(수) 까지','식품',             'food','poster/197_thumbnail.webp','도라에몽 초코콘 이이간식 유아간식 어린이간식','미쁘주 · 장주혜 | 리빙 · 육아템',12900,21800,41),
 (50,'DXwMlhLEX4Y','1289041','마감 6일전','12/16(수) ~ 12/23(수) 오전 11시 까지','식품',             'food','poster/3yy_thumbnail.webp','쫀득한 찹쌀떡이 품은 팥앙금과 딸기의 설레임❤️생딸기 수제 모찌','하유네 ꔚ yumi Sim🍀',16900,24000,30),
]

# 진행자 계정 (이전 회차에서 확인한 값 그대로 이어받음) / 새로 확인한 값은 evidence 있음
HOSTS = {
 'DXlKCVUEYQN': '@hazzang_tips', 'DXERiC4CUqQ': '@jelly_ddori', 'DXnFpymELwq': '@__snubble.home',
 'DX5sNubFwh9': '@luv.pero', 'DXI9ijpjUnU': '@minimal_mom.26', 'DWVOsUPEtyf': '@little__hyuni',
 'DWaLXmTjxjm': '@jun_s2_56', 'DXd3RaFEz6I': '@mybabyautumn_', 'DWV7-xAkSZY': '@jun_s2_56',
 'DWgpCYYJBxc': '@yunu_uno', 'DXwzO5UDr1z': '@jjeopdaejang', 'DWEz6n7k3Wp': '@haune_always',
 'DWTwcfkktxt': '@olijini_4', 'DWJ1zNcSZi_': '@olijini_4', 'DWbVyunkzgm': '@euno._.mommy',
 'DX0WYm-kxH7': '@in_damiland', 'DWbt7JNgqjV': '@jelly_ddori', 'DW-RqMzDg0f': '@mukizm',
 'DXYLBwVkSlZ': '@olijini_4', 'DX3wXTBizD7': '@haune_always', 'DXOq0sMmjJ6': '@chien__j',
 'DXTF8XBD2DD': '@silvermom.zip', 'DX3Tb4xC3fp': '@yunu_uno', 'DXEkfoMEWPB': '@olijini_4',
 'DXYfMcVECJX': '@jelly_ddori', 'DWe8gSUEVak': '@olijini_4', 'DXYfV-dkg7z': '@olijini_4',
 'DXHi392iXkQ': '@bbangsori', 'DXL9BXbi1nb': '@haune_always', 'DXGGIGTgTDZ': '@haune_always',
 'DXwnIlnkQki': '@euno._.mommy', 'DWYVMP7AfyB': '@olijini_4', 'DX8EGM6EAYG': '@_noa.moa',
 'DXebRCXEsPx': '@haune_always', 'DX0iqhwE5re': '@olijini_4', 'DXWooqUDkCy': '@haune_always',
 'DWlV42OkjWJ': '@hr914', 'DXiuLESkA9k': '@olijini_4', 'DX8EOfOHdmN': '@yunu_uno',
 'DWMijTOm4eS': '@haune_always', 'DXKgaqGiHoE': '@iam.hayan', 'DWBghp2m5An': '@haune_always',
 'DXENAXZkT28': '@mipp.ju', 'DXwMlhLEX4Y': '@haune_always', 'DX6xvSGjRfJ': '@mipp.ju',
}
# 새로 확인한 4건의 근거
NEW_EVIDENCE = {
 'DWbVyunkzgm': '진행자 계정은 82market 인플루언서 페이지(으노맘 | 데일리으노마켓 @euno._.mommy)와 모아드의 같은 계정 기록(공룡 대발이 전집 88,200원 등)이 09now 진행자명과 일치해 확인했습니다.',
 'DXwnIlnkQki': '진행자 계정은 82market 인플루언서 페이지(으노맘 | 데일리으노마켓 @euno._.mommy)와 모아드의 같은 계정 기록(공룡 대발이 전화 만나요 배워요 88,200원, 12/12)이 상품·가격까지 일치해 확인했습니다.',
 'DX6xvSGjRfJ': '진행자 계정은 맘캘린더·공구팡팡의 미쁘주(@mipp.ju) 페이지에서 확인했고, 같은 계정의 도라에몽 초코콘 12/16~12/23 일정이 이 목록의 다른 공구와 일치합니다.',
 'DXENAXZkT28': '진행자 계정은 맘캘린더의 미쁘주(@mipp.ju) 진행 목록에 도라에몽 초코콘 12/16~12/23 일정이 그대로 올라 있어 확인했습니다.',
 'DXKgaqGiHoE': '진행자 계정은 인포크링크(link.inpock.co.kr/hiyan)와 할인요정의 하이얀(@iam.hayan) 공구 목록에 또또맘 간식 모음전 일정이 함께 올라 있어 확인했습니다.',
 'DX8EGM6EAYG': '진행자 계정은 82market 인플루언서 페이지(아동복공구 육아용품공구 아동복핫딜 유아복 l 노아모아 @_noa.moa)와 위시버니 판매자 표기(@_noa.moa)가 09now 진행자명과 같아 확인했습니다.',
}

def dates(period):
    m = re.match(r'(\d+)/(\d+)', period)
    start = datetime.date(2026, int(m.group(1)), int(m.group(2)))
    e = re.search(r'~\s*(\d+)/(\d+)', period)
    end = datetime.date(2026, int(e.group(1)), int(e.group(2))) if e else start
    return start, end

def image_path(code, poster):
    return 'https://hit.09now.com/instagram/%s/%s' % (code, poster)

old = {g['code']: g for g in json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))['gonggu']}
new_seq = 0

items = []
for (rank, code, dealId, deadline, period, cat, pslug, poster, title, hostName, price, orig, disc) in ROWS:
    start, end = dates(period)
    if start > TODAY:
        status = '오픈예정'; dday = '오픈 D-%d' % (start - TODAY).days
    elif end == TODAY:
        status = '오늘마감'; dday = 'D-DAY'
    else:
        status = '진행중'; dday = 'D-%d' % (end - TODAY).days
    base = image_path(code, poster).replace('_thumbnail.webp', '')
    if code in old:
        item_id = old[code]['id']
    else:
        new_seq += 1
        item_id = 'gg-new-20261217-%d' % new_seq
    item = {
        'id': item_id,
        'title': title,
        'host': HOSTS.get(code, ''),
        'hostName': hostName,
        'category': cat,
        'parentCategory': parent_map.get(cat, cat),
        'price': price,
        'priceText': '{:,}원'.format(price),
        'originalPrice': orig,
        'discount': disc,
        'period': period,
        'status': status,
        'startDate': start.isoformat(),
        'endDate': end.isoformat(),
        'image': base + '_high.webp',
        'buyUrl': 'https://www.09now.com/go/%s' % code,
        'refUrl': 'https://www.09now.com/dp/%s' % code,
        'linkType': None,
        'url': None,
        'checked': NOW,
        'rank': rank,
        'code': code,
        'dealId': dealId,
        'sourceRank': '인기순' if rank <= 39 else '식품 인기순',
        'deadline': deadline.rstrip('!'),
        'dDay': dday,
    }
    kind = {'진행중': '진행 중인', '오늘마감': '오늘 마감인', '오픈예정': '오픈 예정인'}[status]
    if code in old and old[code].get('linkType') == 'instagram_post' and old[code].get('url'):
        item['linkType'] = 'instagram_post'
        item['url'] = old[code]['url']
        item['note'] = '%s %s 공구입니다. 공구 오픈을 알리는 진행자 인스타그램 게시물로 연결했습니다.' % (period, kind)
    elif item['host']:
        item['linkType'] = 'instagram_profile'
        item['url'] = 'https://www.instagram.com/%s/' % item['host'].lstrip('@')
        note = '%s %s 공구입니다. 게시물을 특정하지 못해 진행자 인스타그램 프로필로 연결했습니다.' % (period, kind)
        if code in NEW_EVIDENCE:
            note += ' ' + NEW_EVIDENCE[code]
        else:
            note += ' 진행자 계정은 같은 이름으로 이전 회차에서 확인한 계정을 그대로 이어받았습니다.'
    else:
        item['linkType'] = '09now'
        item['url'] = 'https://www.09now.com/dp/%s' % code
        note = '%s %s 공구입니다. 진행자 인스타그램 계정을 확인하지 못해 09now 상세 페이지로 연결했습니다.' % (period, kind)
    dp = []
    if orig and disc:
        dp.append('%d%% 할인 %s(정가 %s)' % (disc, item['priceText'], '{:,}원'.format(orig)))
    else:
        dp.append(item['priceText'])
    item['summary'] = '%s 공구, %s' % (title.replace('\n', ' '), ', '.join(dp))
    item['note'] = note
    items.append(item)

# 이미지 보정: _high.webp 404면 같은 이름 .jpg
import urllib.request
def ok(u):
    try:
        req = urllib.request.Request(u, method='HEAD', headers={'User-Agent': 'Mozilla/5.0'})
        return urllib.request.urlopen(req, timeout=20).status == 200
    except Exception:
        return False

checked = []
for it in items:
    if not ok(it['image']):
        alt = it['image'][:-len('_high.webp')] + '.jpg'
        if ok(alt):
            it['image'] = alt
            checked.append((it['code'], 'jpg'))
        else:
            thumb = it['image'][:-len('_high.webp')] + '_thumbnail.webp'
            if ok(thumb):
                it['image'] = thumb
                checked.append((it['code'], 'thumb'))
            else:
                checked.append((it['code'], 'FAIL'))

link_types = {}
for it in items:
    link_types[it['linkType']] = link_types.get(it['linkType'], 0) + 1
statuses = {}
for it in items:
    statuses[it['status']] = statuses.get(it['status'], 0) + 1

out = {
    'gongguUpdatedAt': NOW.replace(' ', 'T') + ':00+09:00',
    'gongguLinkCheckedAt': NOW.replace(' ', 'T') + ':00+09:00',
    'gongguNote': ('2026-12-17 07시 기준 09now(지금하는공구) 인기순 목록 39건과, 그 목록이 39위에서 '
                   '"더 많은 공구는 휴대폰 앱에서 확인하세요"로 끝나 겹치지 않는 식품 인기순 상위 11건을 이어 붙인 50건입니다. '
                   '이미 마감된 공구는 넣지 않았고 순서는 인기순 그대로입니다. 가격·기간은 09now 목록·상세 표기 기준이고, '
                   '진행자 인스타그램 계정이 확인된 45건은 인스타그램 프로필(1건은 오픈 게시물)로, 확인되지 않은 5건은 09now 상세 페이지로 연결했습니다. '
                   '09now가 비로그인 화면에서 내려주는 인스타그램 링크는 변조값이어서 쓰지 않았습니다.'),
    'gongguPrevCount': len(old),
    'gonggu': items,
    'summary': {
        'count': len(items),
        'mainPopular': 39,
        'foodPopular': 11,
        'linkTypes': link_types,
        'statuses': statuses,
        'imageFallback': checked,
        'newCodes': len([r for r in ROWS if r[1] not in old]),
        'droppedCodes': len([c for c in old if c not in {r[1] for r in ROWS}]),
    },
}
open('/workspace/subak-hotdeal/work/draft_gonggu.json', 'w', encoding='utf-8').write(
    json.dumps(out, ensure_ascii=False, indent=1))
print('count', len(items))
print('statuses', statuses)
print('links', link_types)
print('image fallback', checked)
print('first', items[0]['image'])
