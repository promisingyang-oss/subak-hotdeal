"""2026-12-15 07시 전체 갱신 — draft_part1(핫딜·라이브·주말) + draft_gonggu(오늘공구) 병합.

- deals.json 최상위 `note`(안내 문구)는 기존 값을 그대로 보존한다.
- 미래 시각 정정: draft 의 updatedAt/weekendUpdatedAt 은 실제 병합 시각(KST)으로,
  deals `checked` 의 '2026-12-15 07:19'(아직 오지 않은 시각)는 이번 회차에 실제로
  페이지를 받아 확인한 시각(work/20261215-0700/pages/*.html 의 mtime)으로 되돌린다.
"""
import json, os, time

ROOT = '/workspace/subak-hotdeal'
NOW = time.localtime()
TS_MIN = time.strftime('%Y-%m-%d %H:%M', NOW)          # 예: 2026-12-15 07:24
TS_ISO = time.strftime('%Y-%m-%dT%H:%M:00+09:00', NOW)

part1 = json.load(open(f'{ROOT}/work/draft_part1.json', encoding='utf-8'))
gonggu = json.load(open(f'{ROOT}/work/draft_gonggu.json', encoding='utf-8'))
cur = json.load(open(f'{ROOT}/deals.json', encoding='utf-8'))

# ---------- 1) deals checked 미래 시각 -> 실제 확인 시각 ----------
fixed = []
for x in part1['deals']:
    if x.get('checked') != '2026-12-15 07:19':
        continue
    page = f"{ROOT}/work/20261215-0700/pages/{x['id']}.html"
    if os.path.exists(page):
        real = time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(page)))
    else:                        # 브라우저로 확인한 2건(G마켓·카카오톡딜)
        real = '2026-12-15 07:06'
    assert real <= TS_MIN, (x['id'], real)
    note = x['sourceNote']
    assert note.count('12/15 07:19 재확인') == 1, x['id']
    hhmm = real[11:]
    x['sourceNote'] = note.replace('12/15 07:19 재확인', f'12/15 {hhmm} 재확인')
    x['checked'] = real
    fixed.append((x['id'], real))

# ---------- 2) 최상위 시각 ----------
part1['updatedAt'] = TS_ISO
part1['weekendUpdatedAt'] = TS_ISO
part1['weekendNote'] = part1['weekendNote'].replace('2026-12-15 07:20 기준', f'{TS_MIN} 기준', 1)
assert '2026-12-15 07:20 기준' not in part1['weekendNote']

# ---------- 3) 병합 (키 순서는 기존 deals.json 그대로) ----------
out = {
    'updatedAt': TS_ISO,
    'note': cur['note'],
    'deals': part1['deals'],
    'lives': part1['lives'],
    'weekend': part1['weekend'],
    'weekendNote': part1['weekendNote'],
    'weekendUpdatedAt': part1['weekendUpdatedAt'],
    'gonggu': gonggu['gonggu'],
    'gongguNote': gonggu['gongguNote'],
    'gongguUpdatedAt': gonggu['gongguUpdatedAt'],
    'gongguLinkCheckedAt': gonggu['gongguLinkCheckedAt'],
}
assert list(out) == list(cur), (list(out), list(cur))

json.dump(out, open(f'{ROOT}/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('merged ->', TS_ISO)
print('checked fixed:', len(fixed), sorted({t for _, t in fixed}))
print('counts: deals %d · lives %d · weekend %d · gonggu %d'
      % (len(out['deals']), len(out['lives']), len(out['weekend']), len(out['gonggu'])))
