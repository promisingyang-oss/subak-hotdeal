#!/usr/bin/env python3
# 2026-12-12 23:00 회차: 21:06 확인분 26건 재확인(전부 가격 유지) + 무신사 표기 2건 정정 + 카카오 라이브 1건 보충
import json, shutil

SRC = 'deals.json'
shutil.copyfile(SRC, 'work/deals.before.1212_2300.json')
d = json.load(open(SRC, encoding='utf-8'))

CHECKED = '2026-12-12 23:05'
NOW = '2026-12-12T23:05:00+09:00'

targets = {x['id'] for x in d['deals'] if x.get('checked', '').startswith('2026-12-12 21:06')}
assert len(targets) == 26, len(targets)

changed_checked = 0
for x in d['deals']:
    if x['id'] in targets:
        x['checked'] = CHECKED
        changed_checked += 1

# 무신사 표기 정정 (가격 변동 없음, 상품 페이지 도착 예정 표기가 바뀜)
by_id = {x['id']: x for x in d['deals']}
by_id['new-20261203-05']['condition'] = '무료배송 · 히커리(K2733002SD-K) · 후기 5(5.0) · 12/16(수) 도착 예정 99%'
by_id['new-20261207-03']['condition'] = '무료배송(무신사 회원) · 공용 터틀넥 · 후기 4(5.0) · 12/16(수) 74% · 12/17(목) 99%'

# 라이브 보충: 베르블랑 12/16 11:30 (카카오 공식 캘린더 키즈 탭, 미등록분)
new_live = {
    "id": "lv-20261216-18",
    "date": "2026-12-16",
    "time": "11:30",
    "platform": "카카오 쇼핑라이브",
    "title": "베르블랑 12월 라이브! 세제/섬유유연제 쟁이기 특가",
    "tag": "카카오페이 7% 할인 + 주방세제 본품 증정",
    "note": "베르블랑 · 아기 세제/섬유유연제/캡슐세제/건조기시트 1+1 외 모음전 99,000원~ · 혜택가 공개 예정",
    "url": "https://shoppinglive.kakao.com/live/62772",
    "image": "https://t1.kakaocdn.net/shoppinglive/live_page/content/image/20261209150435_e0ff358823a146ec9dbc6c99b22a1cc7.jpg?type=thumb&opt=R1080x1080",
}
assert all(x['id'] != new_live['id'] for x in d['lives'])
d['lives'].append(new_live)
d['lives'].sort(key=lambda z: (z['date'], z['time']))

d['updatedAt'] = NOW

json.dump(d, open(SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('checked updated:', changed_checked, '| deals', len(d['deals']), '| lives', len(d['lives']))
