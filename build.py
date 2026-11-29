#!/usr/bin/env python3
"""deals.json -> index.html 내장 폴백 갱신.

사이트는 열릴 때마다 ./deals.json 을 읽어 화면을 새로 그립니다. index.html 안의
EMBEDDED 블록은 deals.json 을 못 읽는 환경(오프라인·파일 직접 열기)에서 쓰는
폴백이므로, deals.json 을 갱신한 뒤 이 스크립트를 한 번 돌려 두면 둘이 같아집니다.

    cd subak-hotdeal && python3 build.py

deals.json 의 형식(새 스키마):
{
  "updatedAt": "2026-11-29T09:10:00+09:00",
  "note": "가격 확인 기준 안내 문구",
  "deals": [ { id, name, brand, price, was, disc, unitLabel, unitValue, unitBase,
               unitWord, badges[], condition, source, sourceNote, checked, url,
               refUrl, note, ages[], cat, emoji, image, addedAt }, ... ],
  "lives": [ { id, date, time, platform, title, tag, note, url }, ... ]
}
"""
import json
import re
import sys

START = "/* EMBEDDED-DATA-START */"
END = "/* EMBEDDED-DATA-END */"


def main():
    with open("deals.json", encoding="utf-8") as f:
        payload = json.load(f)
    deals = payload.get("deals") if isinstance(payload, dict) else None
    if not isinstance(deals, list):
        sys.exit("deals.json: 'deals' 배열이 없습니다. 새 스키마(객체)로 작성하세요.")

    with open("index.html", encoding="utf-8") as f:
        html = f.read()

    block = (
        START
        + "\nconst EMBEDDED = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
        + END
    )
    new, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda m: block, html, count=1, flags=re.S)
    if n != 1:
        sys.exit("index.html 에서 EMBEDDED 블록을 찾지 못했습니다.")

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(new)
    print("index.html 내장 폴백 갱신 완료 · 딜 %d건 · 확인 %s"
          % (len(deals), payload.get("updatedAt", "")))


if __name__ == "__main__":
    main()
