import json
from collections import Counter

built = json.load(open('work/gg1210/_built.json'))['gonggu']
old = {g['code']: g for g in json.load(open('deals.json'))['gonggu']}
new_codes = [g for g in built if g['code'] not in old]
new_titles = [g['title'][:18] for g in new_codes]
st = Counter(g['status'] for g in built)
lt = Counter(g['linkType'] for g in built)

note = (
    "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 39건에, 인기순과 겹치지 않는 식품 인기순 8건·생활용품 인기순 3건을 이어 붙인, 2026-12-10 07:10 회차에 실제 브라우저로 확인한 50건입니다. "
    f"오늘(12/10) 기준 진행 중 {st['진행중']}건·오늘 마감 {st['오늘마감']}건(조지루시 가습기, 괌 5인 호텔, 키즈네임 네임스티커, 크리스마스선물 특가 모음전, 추피생활이야기 한글 179종, 마루별 아기병풍)·오픈 예정 {st['오픈예정']}건(실리콘 투약병·워셔블 온감 러그, 각 12/13 오픈)입니다. "
    "12/9에 끝난 3건(야물야물 다중지능 하루 회차, 엄마랑벽그림 병풍8단, 마이키즈 구매인증 이벤트)과 인기순에서 밀린 5건(르베르스핀 360, 크리스마스트리, 페이크 목폴라, 모달 이불&패드, 지난 회차 아기병풍)을 빼고, "
    f"새로 든 {len(new_codes)}건({', '.join(new_titles[:6])} 등)을 넣었습니다. "
    f"카드 링크는 공구 오픈을 알리는 인스타그램 게시물 {lt['instagram_post']}건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 {lt['instagram_profile']}건, 진행자 계정을 확인하지 못해 09now 상세로 보내는 {lt['09now']}건(뽀뽀곰 인형책·에디슨 골라담기)입니다. "
    "오늘 새로 확인한 게시물은 하유네(@haune_always)의 규조토 발매트(12/8 저녁, 1개 2,900원)와 모두의육수(12/9 저녁) 게시물로, 두 건 모두 게시물을 직접 열어 내용을 확인해 프로필에서 게시물 직링크로 승격했습니다. "
    "오늘 아침 인스타그램은 하유네·닌자초퍼(@olijini_4) 프로필까지만 열리고 유누유노맘·봄해쭈니맘·요기맘 등 다른 진행자 프로필은 로그인 화면으로 넘겨, 새 게시물 주소를 더 확인하지 못했습니다. "
    "12/9부터 12/16까지 새 회차로 이어진 16건은 기간·가격만 오늘 값으로 맞추고 링크는 직전 게시물·진행자 프로필을 그대로 두었습니다(각 항목 note에 표시). "
    "09now는 비로그인 화면에서 진행자 아이디를 변조해 내려주므로, 진행자 계정은 맘캘린더·공구팡팡·인공·인포크링크로 대조해 확인했습니다. "
    "가격·할인율·기간은 09now 표시값 그대로이며 옵션·수량에 따라 실제 결제가가 달라질 수 있습니다."
)

out = {
    'gonggu': built,
    'gongguNote': note,
    'gongguUpdatedAt': '2026-12-10T07:10:00+09:00',
    'gongguLinkCheckedAt': '2026-12-10 07:10',
    'summary': {
        'total': len(built),
        '진행중': st['진행중'], '오늘마감': st['오늘마감'], '오픈예정': st['오픈예정'],
        'links': {'instagramPost': lt['instagram_post'], 'instagramProfile': lt['instagram_profile'], 'nowDetail': lt['09now']},
        'ranking': '인기순 39건 + 식품 인기순 8건 + 생활용품 인기순 3건',
        'checkedAt': '2026-12-10 07:10',
        'source': 'https://www.09now.com/?sort=popular',
    },
}
import subprocess
thumb = {}
for line in open('work/gg1210/raw_main.txt').read().split('\n') + open('work/gg1210/raw_fill.txt').read().split('\n'):
    if line.strip():
        q = line.split('|')
        thumb[q[0]] = q[8]
for x in built:
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-r', '0-2000', x['image']], capture_output=True, text=True)
    if r.stdout.strip() == '404':
        x['image'] = thumb[x['code']]
json.dump(out, open('draft_gonggu.json', 'w'), ensure_ascii=False, indent=1)

d = json.load(open('draft_gonggu.json'))
g = d['gonggu']
print('total', len(g), 'ids unique', len({x['id'] for x in g}) == 50, 'codes unique', len({x['code'] for x in g}) == 50)
print('ranks ok', [x['rank'] for x in g] == list(range(1, 51)))
print(Counter(x['status'] for x in g), Counter(x['linkType'] for x in g))
need = set(old['DXNrHw7DfzY'].keys())
print('missing keys:', [(x['code'], need - set(x.keys())) for x in g if need - set(x.keys())][:5])
print('null image:', [x['code'] for x in g if not x.get('image','').startswith('https://')])
print('bad url:', [x['code'] for x in g if not x['url'].startswith('https://')])
print('new ids:', [(x['rank'], x['code'], x['id']) for x in g if x['id'].startswith('gg-new')])
print('updatedAt', d['gongguUpdatedAt'])
