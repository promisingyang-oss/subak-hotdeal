import json

PATH = 'deals.json'
CHECKED = '2026-12-10 09:05'
UPDATED = '2026-12-10T09:05:00+09:00'

ids = [
    'new-20261208-6', 'new-20261206-01', 'new-20261205-04', 'new-20261203-01',
    'new-20261202-08', 'new-20261207-1', 'new-20261130-11', 'new-20261130-12',
    'new-20261208-5', 'new-20261204-02', 'new-20261129-37', 'new-20261129-32',
    'new-20261129-30', 'new-20261129-29', 'new-20261201-10', 'new-20261129-19',
    'new-20261129-18', 'new-20261201-19', 'new-20261129-02', 'new-20261201-20',
    'new-20261201-14', 'ohou-new-03', 'ohou-new-02', 'new-20261208-4',
    'gmarket-new-01', 'cm29-10', 'cm29-07', 'cm29-06', 'cm29-02',
    'meokkaebi-02', 'meokkaebi-01', 'new-20261201-01', 'new-20261207-03',
    'new-20261203-05', 'new-20261205-01', 'new-20261205-03',
]

d = json.load(open(PATH))
by_id = {x['id']: x for x in d['deals']}
missing = [i for i in ids if i not in by_id]
assert not missing, missing

for i in ids:
    by_id[i]['checked'] = CHECKED

# 이미 시작한 라이브(08:30) 제거
before = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] != 'lv-20261210-083']
assert len(d['lives']) == before - 1

d['updatedAt'] = UPDATED

json.dump(d, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('updated', len(ids), 'deals; lives', len(d['lives']))
