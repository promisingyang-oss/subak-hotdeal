#!/usr/bin/env python3
# draft 검증 + 겹겹이찹쌀떡 새 게시물 반영 + gongguNote 작성
import json, collections

P = '../../draft_gonggu.json'
d = json.load(open(P))
gonggu = d['gonggu']
by = {g['id']: g for g in gonggu}

# 오늘 09now 카드에서 확인한 가격(코드 -> (price, originalPrice))
today = {
 "DXNrHw7DfzY": (36000, 200000), "DWEz6n7k3Wp": (6900, 11900), "DXMe71Egd3a": (36500, 81600),
 "DWTwcfkktxt": (90200, None), "DWe8gSUEVak": (32650, 73520), "DWV7-xAkSZY": (49000, 129000),
 "DX3UjTcEh5N": (300, 1700), "DX7ry5bkj2a": (98000, 168000), "DWBKRrlCuXX": (6900, 9900),
 "DWLOhG3jQji": (49800, 98000), "DWWrvmBDa0M": (13900, 39000), "DX8MVo0y6sA": (35000, 45000),
 "DWaLXmTjxjm": (11700, 49000), "DXe3mbVGTbJ": (1290000, 1760000), "DW-i-JcEGzC": (7000, 10000),
 "DXA4RWFi6Fh": (569000, 880000), "DWEYn07k1vh": (15900, 42000), "DXDcBhjjgLp": (32000, 69000),
 "DXYRSQQE2Ia": (77000, 110000), "DXYdRk5E6fP": (17900, 23900), "DWD9hTli3M1": (71100, 217800),
 "DXboSc4Fa0t": (23500, None), "DXdijL3kOpE": (287300, 620000), "DXW8XjoA14i": (7900, 32500),
 "DWLmdpFjdPF": (83000, 400000), "DWJ1zNcSZi_": (21900, 59900), "DXpa_eZP4aB": (10900, 21800),
 "DWdFwthjWX4": (65000, 84000), "DXTUM2IAKVw": (8900, 13900), "DXGUL0oj8qU": (55000, 90000),
 "DXVm2vCilRW": (14800, 25000), "DX5TNtzkTNs": (23500, 47000), "DW3KitBk1rJ": (17900, 27500),
 "DWJX5qPj2Cf": (6300, 42000), "DXWekgLA9Ct": (27900, 34900), "DWYp-DjjkhQ": (200000, 239000),
 "DWNoaHGDa6N": (4800, 31700), "DXdmCjlHfHp": (178500, None), "DX5Sb5FBCx-": (14900, 90000),
 "DX0iqhwE5re": (11900, None), "DXEkfoMEWPB": (6900, 9900), "DWfRWEOk4-G": (13000, 15000),
 "DXwMlhLEX4Y": (16900, 24000), "DWqS2f6JpO2": (53900, None), "DXI3wu_jmVi": (38400, 48000),
 "DXWooqUDkCy": (7900, 9900), "DXiuLESkA9k": (28900, 32900), "DWdXhY-xfhp": (9900, 13900),
 "DXElpgii22S": (5900, 8900), "DX7-1XPkI_w": (18900, 22900),
}
bad = []
for g in gonggu:
    exp = today.get(g['code'])
    if exp is None:
        bad.append((g['id'], 'code not in table', g['code']))
    elif (g['price'], g.get('originalPrice')) != exp:
        bad.append((g['id'], g['code'], (g['price'], g.get('originalPrice')), exp))
print("가격 불일치:", bad if bad else "없음")

# 겹겹이찹쌀떡: 새 게시물(코드 변경)로 제목·이미지 갱신
g = by['gg-new-20261206-7']
g['title'] = "주문폭주💥겹겹이찹쌀떡 초코 말차 왁뿌 제대로 디저트!!"
g['code'] = "DX5Sb5FBCx-"
g['buyUrl'] = "https://www.09now.com/go/DX5Sb5FBCx-"
g['refUrl'] = "https://www.09now.com/dp/DX5Sb5FBCx-"
g['image'] = "https://hit.09now.com/instagram/DX5Sb5FBCx-/poster/3ub.jpg"
g['summary'] = "겹겹이찹쌀떡(초코·말차·왁뿌) 공구, 83% 할인 14,900원(정가 90,000원)"

st = collections.Counter(x['status'] for x in gonggu)
lt = collections.Counter(x['linkType'] for x in gonggu)
posts = [x['title'][:20] for x in gonggu if x['linkType'] == 'instagram_post']
n09 = [x['title'][:20] for x in gonggu if x['linkType'] == '09now']

note = (
 "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 39건에, 인기순과 겹치지 않는 식품 인기순 8건·생활용품 2건·주방용품 1건을 이어 붙인, "
 "2026-12-08 07:25 회차에 실제 브라우저로 확인한 50건입니다. "
 "오늘(12/8) 기준 진행 중 40건·오늘 마감 7건(아넬라 퓨레, 파파허그 마스크, 포포라보, 야물야물 다중지능, 호주 어그 신상 마켓, 부산 롯데월드 숙소, 웰케이 우리아이채수)"
 "·오픈 예정 3건(오키나와 여행 오늘 오전 11시, 실리콘 투약병 12/13, 워셔블 온감 러그 12/13)입니다. "
 "12/7에 끝난 3건(낫또 어린이집 네임스티커·네오플램 베큐씰·헬로디노 러닝타워 9차)을 빼고, 새로 인기순에 든 4건(바다가 움직이는 유아피아노·야물야물 다중지능 하루 특가·1만 원대 커플 파자마 4종·추피생활이야기 한글 179종 5차)을 넣었습니다. "
 "어제 있던 명란김(12/7~12/14)은 식품 인기순 15위로 밀려 50건 안에 들지 못해 이번 회차에서 빠졌습니다. "
 "카드 링크는 공구 오픈을 알리는 인스타그램 게시물 11건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 37건, 진행자 계정을 확인하지 못해 09now 상세로 보내는 2건(마이키즈 구매인증·롤키친)입니다. "
 "새 회차로 다시 열린 10건(가위·실리콘 투약병·올핏·미니 실링기·아델파인트리·생딸기 모찌·모두의푸드 육수·웜 스마일 핫팩·롤키친 지퍼백·겹겹이찹쌀떡)은 상품·가격·기간을 오늘 값으로 바꾸고, 새 게시물을 특정하지 못한 경우에는 기존 진행자 프로필 링크를 그대로 두었습니다. "
 "09now는 비로그인 화면에서 진행자 아이디와 '인스타에서 보기' 링크를 변조해 내려주므로(오늘도 09now 표시 계정이 olijini_4→@ocijini_4, jun_s2_56→@jun_s4_96처럼 바뀌어 보임) 진행자 계정은 모아드·맘캘린더·모아공구로 대조해 확인했습니다. "
 "오늘은 인스타그램이 로그인 화면으로 넘겨 새 게시물 주소를 직접 열어 확인하지 못해, 새 항목은 확인된 진행자 프로필로만 연결했습니다. "
 "가격·할인율·기간은 09now 표시값 그대로이며 옵션·수량에 따라 실제 결제가가 달라질 수 있습니다."
)
d['gongguNote'] = note

json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print("상태:", dict(st), "링크:", dict(lt))
print("게시물:", posts)
print("09now:", n09)
print("건수:", len(gonggu), "업데이트:", d['gongguUpdatedAt'])
