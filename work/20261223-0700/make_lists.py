# -*- coding: utf-8 -*-
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))

# 2026-12-23 07시 09now 인기순 DOM: [code, poster_path, innerText, period, deadline, category]
G_RAW = [
("DWg2TR5EVn_","DWg2TR5EVn_/poster/0iej0h47sy","오늘마감!|8,900원|22%|6,900원","12/20(일) 오전 2시 ~ 12/23(수) 까지","오늘마감!","신선식품"),
("DX6xvSGjRfJ","DX6xvSGjRfJ/poster/1bi","오늘마감!|198,000원|70%|59,000원","12/16(수) ~ 12/23(수) 까지","오늘마감!","유아동"),
("DWgpCYYJBxc","DWgpCYYJBxc/carousel/0w9","마감 2일전|345,000원|84%|55,000원","12/18(금) ~ 12/25(금) 까지","마감 2일전","패션/잡화"),
("DXb765qj4py","DXb765qj4py/poster/97wl2p872j","마감 4일전|14,500원|25%|10,900원","12/22(화) 오전 10시 ~ 12/27(일) 까지","마감 4일전","베이비패션"),
("DW2eLY6Dej9","DW2eLY6Dej9/carousel/0fc","오늘마감!|217,800원|67%|71,100원","12/16(수) ~ 12/23(수) 까지","오늘마감!","신발"),
("DWQBhPTEQgc","DWQBhPTEQgc/poster/06fmjug6qu","마감 3일전|8,500원|21%|6,700원","12/22(화) 오전 10시 ~ 12/26(토) 까지","마감 3일전","완구/교구"),
("DXInZMyE2kh","DXInZMyE2kh/carousel/06z","마감 1일전|44,000원|48%|22,705원","12/22(화) 오전 10시 ~ 12/24(목) 까지","마감 1일전","식품"),
("DXBWYQvEhO2","DXBWYQvEhO2/carousel/0gk","오늘마감!|108,000원|54%|49,800원","12/17(목) 오전 11시 ~ 12/23(수) 까지","오늘마감!","완구/교구"),
("DXGIPFek_At","DXGIPFek_At/poster/0tyhfaumgx","마감 2일전|300,000원|34%|198,000원","12/21(월) ~ 12/25(금) 까지","마감 2일전","유아동"),
("DX2ilZPheA-","DX2ilZPheA-/poster/1tn","오늘마감!|11,250원","12/21(월) ~ 12/23(수) 까지","오늘마감!","유아동"),
("DWBKRrlCuXX","DWBKRrlCuXX/poster/14e","마감 5일전|9,900원|30%|6,900원","12/21(월) ~ 12/28(월) 까지","마감 5일전","홈인테리어"),
("DWTwcfkktxt","DWTwcfkktxt/poster/0wcm1x5hrb","마감 4일전|90,200원","12/20(일) ~ 12/27(일) 까지","마감 4일전","신발"),
("DXpa_eZP4aB","DXpa_eZP4aB/poster/180","마감 5일전|21,800원|50%|10,900원","12/21(월) ~ 12/28(월) 까지","마감 5일전","주방용품"),
("DX3UjTcEh5N","DX3UjTcEh5N/poster/1pu","오픈 9일전|1,700원|82%|300원","1/1(금) ~ 1/8(금) 까지","오픈 9일전","유아동"),
("DXvPWWmkTQM","DXvPWWmkTQM/carousel/4nc","마감 1일전|300,000원|57%|128,000원","12/21(월) 오전 10시 ~ 12/24(목) 까지","마감 1일전","유아동"),
("DWEz6n7k3Wp","DWEz6n7k3Wp/poster/1do","마감 5일전|11,900원|42%|6,900원","12/21(월) ~ 12/28(월) 오전 10시 까지","마감 5일전","주방용품"),
("DWaLXmTjxjm","DWaLXmTjxjm/carousel/0vb","마감 5일전|49,000원|76%|11,700원","12/21(월) ~ 12/28(월) 까지","마감 5일전","베이비패션"),
("DWV7-xAkSZY","DWV7-xAkSZY/carousel/0my","마감 5일전|129,000원|62%|49,000원","12/21(월) ~ 12/28(월) 까지","마감 5일전","완구/교구"),
("DXED3RljsmL","DXED3RljsmL/poster/0uansc16p9","마감 1일전|3,010,000원|93%|196,000원","12/22(화) ~ 12/24(목) 까지","마감 1일전","유아용품"),
("DXQPBCASuzo","DXQPBCASuzo/carousel/0si","오픈 19일전|98,000원|9%|89,000원","1/11(월) ~ 1/14(목) 까지","오픈 19일전","유아용품"),
("DXYw1Ixk9BV","DXYw1Ixk9BV/poster/0q29lf4fxh","마감 2일전|90,000원|70%|26,900원","12/22(화) ~ 12/25(금) 까지","마감 2일전","유아동"),
("DXYSffOEzZG","DXYSffOEzZG/carousel/061","마감 1일전|12,900원|25%|9,700원","12/21(월) ~ 12/24(목) 까지","마감 1일전","유아동"),
("DWnekfBvkSE","DWnekfBvkSE/carousel/0qn","마감 2일전|78,000원|21%|61,900원","12/21(월) ~ 12/25(금) 까지","마감 2일전","유아용품"),
("DWmELAfB0Ym","DWmELAfB0Ym/carousel/05f","오늘마감!|57,000원|51%|27,800원","12/21(월) ~ 12/23(수) 까지","오늘마감!","유아동"),
("DWLOhG3jQji","DWLOhG3jQji/poster/0l7a4m5sky","마감 4일전|98,000원|49%|49,800원","12/20(일) ~ 12/27(일) 까지","마감 4일전","생활가전"),
("DXnJXqgD44W","DXnJXqgD44W/carousel/0qy","마감 1일전|148,750원","12/21(월) ~ 12/24(목) 까지","마감 1일전","유아도서"),
("DXNC_EMkdqz","DXNC_EMkdqz/carousel/011","마감 4일전|9,900원","12/22(화) 오전 11시 ~ 12/27(일) 까지","마감 4일전","유아동"),
("DXDvmZ3DX79","DXDvmZ3DX79/poster/0imcit9rpn","마감 2일전|88,000원|66%|29,800원","12/18(금) 오후 5시 ~ 12/25(금) 까지","마감 2일전","완구/교구"),
("DXROYJqD2Cw","DXROYJqD2Cw/carousel/0f4","마감 5일전|32,500원|88%|3,800원","12/21(월) ~ 12/28(월) 까지","마감 5일전","유아용품"),
("DXGGIGTgTDZ","DXGGIGTgTDZ/poster/1is","마감 5일전|15,900원|44%|8,900원","12/21(월) ~ 12/28(월) 까지","마감 5일전","생활용품"),
("DXdzfSMEBUw","DXdzfSMEBUw/carousel/0w6","마감 2일전|100,000원|12%|88,200원","12/18(금) 오전 1시 ~ 12/25(금) 까지","마감 2일전","유아도서"),
("DXFJY5wE3ld","DXFJY5wE3ld/carousel/1y8","오픈 15일전|115,000원|23%|89,000원","1/7(목) ~ 1/10(일) 까지","오픈 15일전","유아용품"),
("DWaP_OcgbDw","DWaP_OcgbDw/carousel/0u7","마감 1일전|328,000원|42%|189,000원","12/21(월) 오전 9시 ~ 12/24(목) 까지","마감 1일전","생활가전"),
("DWIYzu5Ddjr","DWIYzu5Ddjr/poster/00b7hfauin","오늘마감!|28,000원|36%|17,900원","12/19(토) 오전 10시 ~ 12/23(수) 까지","오늘마감!","패브릭"),
("DXxenuwD2-7","DXxenuwD2-7/carousel/0ty","마감 1일전|16,500원|78%|3,600원","12/21(월) 오후 5시 ~ 12/24(목) 밤 11시 까지","마감 1일전","생활용품"),
("DWPO-SIADUW","DWPO-SIADUW/carousel/0gb","오늘마감!|59,800원","12/16(수) 오전 10시 ~ 12/23(수) 까지","오늘마감!","완구/교구"),
("DXAP1GbEjS8","DXAP1GbEjS8/poster/1tx","마감 5일전|88,000원|66%|29,800원","12/21(월) ~ 12/28(월) 까지","마감 5일전","유아동"),
("DWqZDupDxR5","DWqZDupDxR5/carousel/07h","마감 4일전|12,900원|23%|9,900원","12/20(일) ~ 12/27(일) 까지","마감 4일전","생활잡화"),
("DWyUOHsE7Dh","DWyUOHsE7Dh/poster/0lmkm1w5vl","마감 1일전|28,900원","12/22(화) 오전 10시 ~ 12/24(목) 까지","마감 1일전","유아용품"),
("DXTZdOoE9JQ","DXTZdOoE9JQ/carousel/1h3","마감 3일전|89,000원|21%|69,900원","12/21(월) ~ 12/26(토) 까지","마감 3일전","유아용품"),
]

# 식품 인기순 (food rank 3~12; rank1,2 는 일반 인기순과 겹침)
F_RAW = [
("DXb6S9GCdiK","DXb6S9GCdiK/poster/1tw","마감 2일전|49,900원|70%|14,900원","12/20(일) ~ 12/25(금) 까지","마감 2일전","식품"),
("DWOOeFvE5s2","DWOOeFvE5s2/poster/1lz","마감 5일전|9,900원|30%|6,900원","12/21(월) ~ 12/28(월) 까지","마감 5일전","식품"),
("DXWooqUDkCy","DXWooqUDkCy/carousel/0it","마감 5일전|9,900원|20%|7,900원","12/21(월) ~ 12/28(월) 까지","마감 5일전","식품"),
("DXU-mSgE5L-","DXU-mSgE5L-/carousel/02s","오픈 6일전|39,980원|12%|35,000원","12/29(화) ~ 1/1(금) 까지","오픈 6일전","식품"),
("DXEkfoMEWPB","DXEkfoMEWPB/carousel/1lg","마감 4일전|9,900원|30%|6,900원","12/20(일) ~ 12/27(일) 까지","마감 4일전","가공식품"),
("DXboSc4Fa0t","DXboSc4Fa0t/poster/0ijhmcd4ah","마감 4일전|23,500원","12/20(일) ~ 12/27(일) 까지","마감 4일전","신선식품"),
("DXiuLESkA9k","DXiuLESkA9k/carousel/0za","마감 4일전|32,900원|12%|28,900원","12/20(일) ~ 12/27(일) 까지","마감 4일전","과자/간식"),
("DWDALZ2kpLz","DWDALZ2kpLz/poster/1rv","마감 6일전|98,000원|67%|31,900원","12/22(화) 오전 9시 ~ 12/29(화) 까지","마감 6일전","식품"),
("DX0iqhwE5re","DX0iqhwE5re/carousel/097","마감 4일전|11,900원","12/20(일) ~ 12/27(일) 까지","마감 4일전","과자/간식"),
("DWqS2f6JpO2","DWqS2f6JpO2/poster/03mrz02gpk","마감 4일전|53,900원","12/20(일) ~ 12/27(일) 까지","마감 4일전","가공식품"),
]

# (title, host) from browser DOM extraction
G_INFO = {r[1]: (r[3], r[4]) for r in json.load(open(os.path.join(HERE, "general_raw.json"), encoding="utf-8"))}
F_INFO = {
 "DXb6S9GCdiK": ("겹겹이 모찌", "우주맘 | 현실물가 비교•장단점"),
 "DWOOeFvE5s2": ("✨깜짝 이벤트 연장✨ 12월 공구 경자국밥은 진리❤️", "하유네 꺚 yumi Sim🍀"),
 "DXWooqUDkCy": ("요리꿀템 ! 모두의푸드 야채/사골/멸치육수 오픈했어요.", "하유네 꺚 yumi Sim🍀"),
 "DXU-mSgE5L-": ("라꽁비에뜨 버터 가염 무염", "젤리또리 l 지혜 l 유나유준맘"),
 "DXEkfoMEWPB": ("경자국밥 4+1 (순대국밥, 돼지국밥)", "닌자초퍼 꼬비도비 선풍기 냉감이불 공구중"),
 "DXboSc4Fa0t": ("명란톡톡 2.5 저염명란젓", "닌자초퍼 꼬비도비 선풍기 냉감이불 공구중"),
 "DXiuLESkA9k": ("마이키즈 공구", "닌자초퍼 꼬비도비 선풍기 냉감이불 공구중"),
 "DWDALZ2kpLz": ("무설탕 꿔바로우?.. 저당 고단백 통닭가슴살 핫딜", "윈윈픽 WINWINPICK 다이어트 이너뷰티 에스테틱화장품"),
 "DX0iqhwE5re": ("우리별피자 특별가 공구", "닌자초퍼 꼬비도비 선풍기 냉감이불 공구중"),
 "DWqS2f6JpO2": ("카니보어 트루푸드 비프칩", "닌자초퍼 꼬비도비 선풍기 냉감이불 공구중"),
}

def parse(raw, info):
    out = []
    posters = {}
    for i, (code, poster, txt, period, label, cat) in enumerate(raw, 1):
        parts = txt.split('|')
        lab = parts[0]
        nums = []
        disc = None
        for p in parts[1:]:
            m = re.fullmatch(r'([\d,]+)원', p)
            if m:
                nums.append(int(m.group(1).replace(',', '')))
            elif re.fullmatch(r'\d+%', p):
                disc = int(p[:-1])
        assert lab == label, (code, lab, label)
        title, host = info[code]
        out.append([i, code, label, title, host, nums, disc, period, cat])
        posters[code] = poster.split('/', 1)[1]
    return out, posters

G, pg = parse(G_RAW, G_INFO)
F, pf = parse(F_RAW, F_INFO)
assert len(G) == 40 and len(F) == 10
posters = {}
posters.update(pg); posters.update(pf)
json.dump({"general": G, "food": F}, open(os.path.join(HERE, "lists.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(posters, open(os.path.join(HERE, "posters.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for r in G[:2] + F[:2]:
    print(r[0], r[1], r[5], r[6], r[8], r[3][:24], '||', r[4])
print("ok", len(G), len(F))
