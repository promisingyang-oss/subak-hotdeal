import json, datetime, subprocess, re, sys
from collections import Counter

KST = datetime.timezone(datetime.timedelta(hours=9))
W = '/workspace/subak-hotdeal/work/20261222-0900'
NOW = datetime.datetime.now(KST)
CHECKED = NOW.strftime('%Y-%m-%d %H:%M')
STAMP = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

d = json.load(open('/workspace/subak-hotdeal/deals.json', encoding='utf-8'))
backup = json.load(open(W + '/deals.backup.0900_1222.json', encoding='utf-8'))
ver = json.load(open(W + '/verify_ohou.json', encoding='utf-8'))
targets = set(json.load(open(W + '/targets.json')))

# 1) verify all 27 targets OK before applying
ok = []
for x in d['deals']:
    if x['id'] in targets:
        v = ver.get(x['id'])
        assert v and v['status'] == 200, (x['id'], v)
        assert str(v['price']) == str(x['price']), (x['id'], v['price'], x['price'])
        assert str(v['reg']) == str(x['was']), (x['id'], v['reg'], x['was'])
        assert v['sold'] == 'false' and v['buy'] == 'true' and not v['sold_word'], (x['id'], v)
        ok.append(x['id'])
assert len(ok) == len(targets) == 27, (len(ok), len(targets))

# 2) apply checked only to verified 27
for x in d['deals']:
    if x['id'] in targets:
        x['checked'] = CHECKED
d['updatedAt'] = STAMP

# 3) lives: remove started broadcasts (date+time <= now)
past = [l for l in d['lives'] if l['date'] + ' ' + l['time'] <= CHECKED]
print('past lives:', [(l['id'], l['date'], l['time'], l['title'][:40]) for l in past])
past_ids = {p['id'] for p in past}
if past:
    d['lives'] = [l for l in d['lives'] if l['id'] not in past_ids]

# 4) preservation checks
assert d['weekend'] == backup['weekend']
assert d['gonggu'] == backup['gonggu']
for k in ['note', 'weekendNote', 'weekendUpdatedAt', 'gongguNote', 'gongguUpdatedAt', 'gongguLinkCheckedAt']:
    assert d.get(k) == backup.get(k), k
assert len(d['deals']) == 100
assert len(d['lives']) == len(backup['lives']) - len(past)
assert [x['id'] for x in d['deals']] == [x['id'] for x in backup['deals']]
assert all(x['checked'] <= CHECKED for x in d['deals'])
assert all(l['date'] + ' ' + l['time'] > CHECKED for l in d['lives'])

json.dump(d, open('/workspace/subak-hotdeal/deals.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied checked', CHECKED, 'updatedAt', STAMP, 'lives', len(d['lives']), 'past removed', len(past))
print(Counter(x['checked'] for x in d['deals']))

# 5) build and verify EMBEDDED
r = subprocess.run([sys.executable, 'build.py'], cwd='/workspace/subak-hotdeal', capture_output=True, text=True)
print('build rc', r.returncode, r.stdout.strip()[-300:], r.stderr.strip()[-300:])
html = open('/workspace/subak-hotdeal/index.html', encoding='utf-8').read()
m = re.search(r'const EMBEDDED\s*=\s*(\{.*?\});\s*\n', html, re.S)
if not m:
    m = re.search(r'EMBEDDED\s*=\s*(\{.*\})', html)
assert m, 'EMBEDDED not found'
emb = json.loads(m.group(1))
assert emb == d, 'EMBEDDED mismatch'
print('EMBEDDED matches deals.json:', len(emb['deals']), len(emb['lives']), len(emb['weekend']), len(emb['gonggu']), emb['updatedAt'])
