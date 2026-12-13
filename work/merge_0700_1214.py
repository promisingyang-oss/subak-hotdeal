#!/usr/bin/env python3
# 2026-12-14 07:00 전체 갱신 병합: draft_part1.json + draft_gonggu.json -> deals.json
# - 파트1(핫딜·라이브·주말) + 오늘공구 초안을 조립하고 스키마·건수·시각을 검증한다.
# - gongguNote의 "12/13 목록에서 ... 18건을 빼고"는 실제 제거 10건(12/13 마감 9 + 인기순에서 밀린 1)과
#   맞지 않아 10건 기준 문장으로 바로잡는다(50 - 18 + 10 = 42 로 건수도 맞지 않던 문장).
import json, datetime, shutil, sys
from zoneinfo import ZoneInfo

NOW = datetime.datetime.now(ZoneInfo('Asia/Seoul'))
MERGE_ISO = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

p1 = json.load(open('work/draft_part1.json', encoding='utf-8'))
p2 = json.load(open('work/draft_gonggu.json', encoding='utf-8'))

# 주말 카테고리를 사이트 칩(WK_CATS: 전체·팝업·전시·체험·공원·자연·도서관·박물관)에 맞춘다.
# '전시'/'체험' 단독 값은 어느 칩에도 걸리지 않아 '전체'에서만 보이므로 '전시·체험'으로 통일.
for _w in p1['weekend']:
    if _w['category'] in ('전시', '체험'):
        _w['category'] = '전시·체험'

gonggu_note_old = '12/13 목록에서 끝났거나 인기순에서 밀린 18건을 빼고, 새로 든 10건을 넣었습니다.'
gonggu_note_new = ('12/13 목록에서 12/13에 끝난 9건과 인기순에서 밀린 1건을 빼고(10건), '
                   '새로 든 10건을 넣었습니다.')
assert gonggu_note_old in p2['gongguNote'], 'gongguNote 예상 문장 없음'
gonggu_note = p2['gongguNote'].replace(gonggu_note_old, gonggu_note_new)

out = {
    'updatedAt': MERGE_ISO,
    'note': p1['note'],
    'deals': p1['deals'],
    'lives': p1['lives'],
    'weekend': p1['weekend'],
    'weekendNote': p1['weekendNote'],
    'weekendUpdatedAt': p1['weekendUpdatedAt'],
    'gonggu': p2['gonggu'],
    'gongguNote': gonggu_note,
    'gongguUpdatedAt': p2['gongguUpdatedAt'],
    'gongguLinkCheckedAt': p2['gongguLinkCheckedAt'],
}

errs = []

# 예상 건수
expect = {'deals': 100, 'lives': 134, 'weekend': 35, 'gonggu': 50}
for k, n in expect.items():
    if len(out[k]) != n:
        errs.append('%s 건수 %d (기대 %d)' % (k, len(out[k]), n))


def ids_ok(name, lst):
    seen = set()
    for x in lst:
        if x['id'] in seen:
            errs.append('%s id 중복: %s' % (name, x['id']))
        seen.add(x['id'])


ids_ok('deals', out['deals']); ids_ok('lives', out['lives'])
ids_ok('weekend', out['weekend']); ids_ok('gonggu', out['gonggu'])

# 스키마: 직전 deals.json과 같은 필드 집합인지
prev = json.load(open('deals.json', encoding='utf-8'))
for k in ('deals', 'lives', 'weekend', 'gonggu'):
    prev_keys = {tuple(sorted(x.keys())) for x in prev[k]}
    new_keys = {tuple(sorted(x.keys())) for x in out[k]}
    if new_keys != prev_keys:
        errs.append('%s 스키마 불일치: %s' % (k, new_keys ^ prev_keys))

req = {
    'deals': ('id', 'name', 'price', 'url', 'source', 'cat', 'image', 'checked', 'sourceNote'),
    'lives': ('id', 'date', 'time', 'platform', 'title', 'url'),
    'weekend': ('id', 'title', 'place', 'period', 'url', 'category'),
    'gonggu': ('id', 'title', 'url', 'price', 'endDate', 'status'),
}
for k, fields in req.items():
    for x in out[k]:
        for f in fields:
            if x.get(f) in (None, '', []):
                errs.append('%s %s 빈 필드 %s' % (k, x['id'], f))
for x in out['lives']:
    if x['date'] < '2026-12-14':
        errs.append('live %s 지난 날짜 %s' % (x['id'], x['date']))
for x in out['gonggu']:
    if x['endDate'] < '2026-12-14':
        errs.append('gonggu %s 지난 마감 %s' % (x['id'], x['endDate']))
for x in out['deals']:
    if x['checked'] > NOW.strftime('%Y-%m-%d %H:%M'):
        errs.append('deal %s 미래 checked %s' % (x['id'], x['checked']))

# sourceNote 정리본 유지(회차 누적 없이 1건당 1줄)
sn_total = sum(len(x['sourceNote']) for x in out['deals'])
if sn_total > 40000:
    errs.append('sourceNote 누적 의심: %d자' % sn_total)

s = json.dumps(out, ensure_ascii=False)
if '07:25' in s:
    errs.append('미래 시각 흔적 07:25')
print('counts', {k: len(out[k]) for k in ('deals', 'lives', 'weekend', 'gonggu')})
print('sourceNote 합계 %d자(최대 %d자)' % (sn_total, max(len(x['sourceNote']) for x in out['deals'])))
print('updatedAt', MERGE_ISO, '/ weekendUpdatedAt', out['weekendUpdatedAt'], '/ gongguUpdatedAt', out['gongguUpdatedAt'])
print('errors:', errs if errs else 'none')
if errs:
    sys.exit(1)

# 직전 상태 백업은 파일로 따로 만들지 않는다(직전 배포본은 git HEAD 750c7e0 · work/deals.before.1214_0000.json).
json.dump(out, open('deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals.json written · updatedAt', out['updatedAt'])
