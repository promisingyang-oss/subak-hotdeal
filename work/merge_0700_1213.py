#!/usr/bin/env python3
# 2026-12-13 07:00 전체 갱신 병합: draft_part1.json + draft_gonggu.json -> deals.json
# 파트1 초안의 예상 시각(07:25)을 실제 초안 기록 시각(07:10)과 통합 시각으로 정정하고 검증한다.
import json, datetime
from zoneinfo import ZoneInfo

NOW = datetime.datetime.now(ZoneInfo('Asia/Seoul'))
MERGE_ISO = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')
CHECK_HM = '2026-12-13 07:10'

p1 = json.load(open('work/draft_part1.json', encoding='utf-8'))
p2 = json.load(open('work/draft_gonggu.json', encoding='utf-8'))


def fix(o):
    if isinstance(o, str):
        return o.replace('2026-12-13 07:25', CHECK_HM).replace('12/13 07:25', '12/13 07:10')
    if isinstance(o, list):
        return [fix(x) for x in o]
    if isinstance(o, dict):
        return {k: fix(v) for k, v in o.items()}
    return o


out = {
    'updatedAt': MERGE_ISO,
    'note': p1['note'],
    'deals': fix(p1['deals']),
    'lives': fix(p1['lives']),
    'weekend': fix(p1['weekend']),
    'weekendNote': fix(p1['weekendNote']),
    'weekendUpdatedAt': MERGE_ISO,
    'gonggu': p2['gonggu'],
    'gongguNote': p2['gongguNote'],
    'gongguUpdatedAt': p2['gongguUpdatedAt'],
    'gongguLinkCheckedAt': p2['gongguLinkCheckedAt'],
}

errs = []


def ids_ok(name, lst):
    seen = set()
    for x in lst:
        if x['id'] in seen:
            errs.append('%s id 중복: %s' % (name, x['id']))
        seen.add(x['id'])


ids_ok('deals', out['deals']); ids_ok('lives', out['lives'])
ids_ok('weekend', out['weekend']); ids_ok('gonggu', out['gonggu'])
for x in out['deals']:
    for f in ('id', 'name', 'price', 'url', 'source', 'cat', 'image', 'checked'):
        if x.get(f) in (None, '', []):
            errs.append('deal %s 빈 필드 %s' % (x['id'], f))
for x in out['lives']:
    for f in ('id', 'date', 'time', 'platform', 'title', 'url'):
        if not x.get(f):
            errs.append('live %s 빈 필드 %s' % (x['id'], f))
    if x['date'] < '2026-12-13':
        errs.append('live %s 지난 날짜 %s' % (x['id'], x['date']))
for x in out['weekend']:
    for f in ('id', 'title', 'place', 'period', 'url', 'category'):
        if not x.get(f):
            errs.append('weekend %s 빈 필드 %s' % (x['id'], f))
for x in out['gonggu']:
    for f in ('id', 'title', 'url', 'price', 'endDate', 'status'):
        if x.get(f) in (None, '', []):
            errs.append('gonggu %s 빈 필드 %s' % (x['id'], f))
    if x['endDate'] < '2026-12-13':
        errs.append('gonggu %s 지난 마감 %s' % (x['id'], x['endDate']))

s = json.dumps(out, ensure_ascii=False)
if '07:25' in s:
    errs.append('미래 시각 흔적 07:25')

print('counts', len(out['deals']), len(out['lives']), len(out['weekend']), len(out['gonggu']))
print('errors:', errs if errs else 'none')
if errs:
    raise SystemExit(1)

json.dump(out, open('deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('deals.json written · updatedAt', out['updatedAt'])
