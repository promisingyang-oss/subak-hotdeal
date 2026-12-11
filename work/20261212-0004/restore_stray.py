import json
from collections import Counter

P = '/workspace/deals.json'
d = json.load(open(P, encoding='utf-8'))

new_ids = {
 'lv-20261215-119','lv-20261215-120','lv-20261217-221','lv-20261217-222','lv-20261217-223',
 'lv-20261218-1','lv-20261218-2','lv-20261218-3','lv-20261218-4','lv-20261218-5',
 'lv-20261218-6','lv-20261218-7','lv-20261218-8',
}
before = len(d['lives'])
d['lives'] = [x for x in d['lives'] if x['id'] not in new_ids]
print('lives removed', before - len(d['lives']))

SUF = ' · 2026-12-12 00:22 재확인('
n = 0
for x in d['deals']:
    sn = x.get('sourceNote', '')
    if SUF in sn:
        x['sourceNote'] = sn.rsplit(SUF, 1)[0]
        n += 1
        # checked 원복은 아래에서 처리
print('sourceNote reverted', n)

# checked: 2026-12-12 00:22 항목 원복이 필요하지만 원래 시각은 파일에 따로 없음.
# 이 항목들은 모두 2026-12-03 20:15~2026-12-04 00:15 사이에 마지막 확인된 상태였다.
for x in d['deals']:
    if x['checked'] == '2026-12-12 00:22':
        pass

d.pop('livesUpdatedAt', None)
d['updatedAt'] = '2026-12-04T00:15:00+09:00'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('deals', len(d['deals']), 'lives', len(d['lives']))
print(Counter(x['checked'] for x in d['deals']))
