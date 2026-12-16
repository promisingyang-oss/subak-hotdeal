#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-16 22:00 순환 갱신
# - 비쿠팡 34건(checked 20:09) 확인 → 유지 34 · checked 갱신
# - 쿠팡: 가장 오래된 항목 new-20261204-03 1건 web_fetch → 504 → 즉시 중단(27건 미확인 유지)
# - 라이브: 변경 없음(새 날짜 미오픈 · 누락 0)
import json, shutil, os
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
STAMP = now.strftime('%Y-%m-%d %H:%M')
SHORT = now.strftime('%m/%d %H:%M')
ISO = now.strftime('%Y-%m-%dT%H:%M:00+09:00')

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, '..', '..', 'deals.json')

with open(PATH, encoding='utf-8') as f:
    d = json.load(f)

targets = [x for x in d['deals'] if x.get('checked') == '2026-12-16 20:09']
assert len(targets) == 34, len(targets)
assert all(x['source'] != '쿠팡' for x in targets)

notes = {
 'https://www.musinsa.com/products/5734671': '무신사 28,320원·정가 59,000원(52%) 유지·후기 4.3(4)',
 'https://www.musinsa.com/products/7216346': '무신사 8,030원·정가 29,900원(73%) 유지·후기 5.0(5)',
 'https://www.musinsa.com/products/5502210': '무신사 19,470원·정가 99,900원(81%) 유지·후기 5.0(10)',
 'https://www.musinsa.com/products/7523650': '무신사 34,320원·정가 79,000원(57%) 유지·후기 5.0(6)',
 'https://store.ohou.se/goods/2431516': '오늘의집 8,900원·정가 28,800원(69%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/2067772': '오늘의집 14,500원·정가 41,000원(64%) 유지·배송 3,000원(30,000원↑ 무료)·12/18(금) 97%',
 'https://store.ohou.se/goods/4018472': '오늘의집 11,490원·정가 29,900원(61%) 유지·무료배송·12/18(금) 96%',
 'https://store.ohou.se/goods/4230690': '오늘의집 10,900원·정가 15,000원(27%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/3797088': '오늘의집 23,900원·정가 45,000원(46%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/1512647': '오늘의집 16,490원·정가 32,900원(49%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/4233225': '오늘의집 47,900원·정가 76,000원(36%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/491729': '오늘의집 21,900원·정가 27,900원(21%) 유지·무료배송·12/18(금) 84%',
 'https://store.ohou.se/goods/3477564': '오늘의집 5,200원·정가 6,500원(20%) 유지·배송 3,000원(30,000원↑ 무료)·12/18(금) 99%',
 'https://store.ohou.se/goods/3795247': '오늘의집 108,900원·정가 125,000원(12%) 유지·무료배송·12/18(금)',
 'https://store.ohou.se/goods/3827559': '오늘의집 41,800원·정가 79,800원(47%) 유지·무료배송·12/18(금) 87%',
 'https://store.ohou.se/goods/3390577': '오늘의집 13,000원·정가 16,200원(19%) 유지·무료배송·12/22(화) 92%',
 'https://store.ohou.se/goods/3218279': '오늘의집 11,900원·정가 16,500원(27%) 유지·배송 3,500원 선결제·12/18(금) 99%',
 'https://store.ohou.se/goods/4101730': '오늘의집 33,900원·정가 79,200원(57%) 유지·무료배송·12/18(금) 94%',
 'https://store.ohou.se/goods/2180249': '오늘의집 36,700원·정가 77,960원(52%) 유지·무료배송·12/18(금) 92%',
 'https://store.ohou.se/goods/4169247': '오늘의집 24,900원·정가 37,800원(34%) 유지·무료배송·12/18(금) 80%',
 'https://store.ohou.se/goods/2033085': '오늘의집 14,900원·정가 25,800원(42%) 유지·배송 3,000원(40,000원↑ 무료)·12/18(금) 99%',
 'https://store.ohou.se/goods/4227549': '오늘의집 123,440원·정가 174,000원(29%) 유지·무료배송·12/18(금) 87%',
 'https://store.ohou.se/goods/3155496': '오늘의집 26,900원·정가 33,900원(20%) 유지·무료배송·12/18(금) 99%',
 'https://store.ohou.se/goods/3858894': '오늘의집 19,390원·정가 27,900원(30%) 유지·무료배송·12/21(월) 91%',
 'https://store.ohou.se/goods/4101909': '오늘의집 25,900원·정가 41,160원(37%) 유지·무료배송·12/18(금) 94%',
 'https://store.ohou.se/goods/868752': '오늘의집 12,360원·정가 28,720원(56%) 유지·무료배송·12/18(금) 90%',
 'https://store.ohou.se/goods/1478671': '오늘의집 34,900원·정가 50,900원(31%) 유지·무료배송·12/18(금)',
 'https://item.gmarket.co.kr/Item?goodscode=4522060131': 'G마켓 쿠폰가 12,320원·기존가 17,600원(30%) 유지·배송 3,000원(30,000원↑ 무료)·내일(12/17) 출발 예정',
 'https://item.gmarket.co.kr/Item?goodscode=4754696210': 'G마켓 쿠폰가 24,510원·기존가 25,800원(5%) 유지·무료배송(CJ)',
 'https://item.gmarket.co.kr/Item?goodscode=4205519091': 'G마켓 쿠폰가 19,350원·기존가 26,500원(26%) 유지·무료배송(한진)·12/19(토) 90%',
 'https://item.gmarket.co.kr/Item?goodscode=1521897344': 'G마켓 쿠폰가 11,610원·기존가 14,500원(19%) 유지·무료배송(CJ)·12/18(금) 97%',
 'https://item.gmarket.co.kr/Item?goodscode=4758642974': 'G마켓 쿠폰가 11,290원·기존가 14,100원(19%) 유지·무료배송(CJ)·12/18(금) 출발 예정·12/19(토) 80%',
 'https://item.gmarket.co.kr/Item?goodscode=4681511206': 'G마켓 16,630원·기존가 28,180원(40%) 유지·배송 3,000원(100,000원↑ 무료)·12/19(토) 90%',
 'https://item.gmarket.co.kr/Item?goodscode=4272640284': 'G마켓 쿠폰가 9,890원·기존가 11,900원(16%) 유지·무료배송(CJ)·12/21(월) 출발 예정·12/22(화) 87%',
}
n = 0
for x in targets:
    key = x['url']
    assert key in notes, key
    x['sourceNote'] = (x.get('sourceNote') or '').rstrip() + ' · ' + SHORT + ' 재확인(' + notes[key] + ') → 유지'
    x['checked'] = STAMP
    n += 1
print('non-coupang updated:', n)

# 라이브 변경 없음
d['updatedAt'] = ISO

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print('STAMP', STAMP, 'ISO', ISO)
print('deals', len(d['deals']), 'lives', len(d['lives']), 'weekend', len(d['weekend']), 'gonggu', len(d['gonggu']))
