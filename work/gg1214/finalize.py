import json, datetime

items = json.load(open('work/gg1214/_items.json'))
now = datetime.datetime.now()
checked = now.strftime('%Y-%m-%d %H:%M')
stamp = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

for it in items:
    it['checked'] = checked

note = (
    "지금하는공구(09now.com) '지금 뜨는 공구' 인기순 39건(2026-12-14 07:10 기준 웹 인기순 목록이 39위에서 끝나 "
    "'더 많은 공구는 휴대폰 앱에서 확인하세요'로 안내됩니다)에, 인기순과 겹치지 않는 식품 인기순 11건을 이어 붙여 "
    "오늘 실제 브라우저로 확인한 50건입니다. 오늘(12/14 월) 기준 진행중 45건·오늘 마감 1건·오픈 예정 4건입니다. "
    "12/13 목록에서 끝났거나 인기순에서 밀린 18건을 빼고, 새로 든 10건을 넣었습니다. "
    "카드 링크는 인스타그램 게시물 8건, 게시물을 특정하지 못해 진행자 인스타그램 프로필로 보내는 40건, "
    "진행자 계정을 확인하지 못해 09now 상세로 보내는 2건(에디슨 골라담기·배라맛 뉴치트 쉐이크)입니다. "
    "오늘 07시 인스타그램은 비로그인 접속을 로그인 화면으로 넘겨 오픈 게시물 직링크를 새로 확인하지 못했고, "
    "새로 든 10건의 진행자 계정은 맘캘린더·모아드·공구팡팡·흥플의 기록과 09now 진행자명을 대조해 확인했습니다. "
    "같은 상품이라도 옵션·수량에 따라 실제 결제가가 달라질 수 있으며, 가격·할인율·기간은 09now 표시값 그대로입니다."
)

draft = {
    'gongguUpdatedAt': stamp,
    'gongguLinkCheckedAt': stamp,
    'gongguNote': note,
    'gonggu': items,
}
json.dump(draft, open('work/draft_gonggu.json', 'w'), ensure_ascii=False, indent=1)
print('wrote', len(items), 'items at', stamp)
