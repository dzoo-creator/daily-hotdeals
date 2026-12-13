#!/usr/bin/env python3
"""에누리 검색 결과(JSON-LD)에서 상품명·가격·판매처 수를 뽑는다(개별 Offer 포함)."""
import json
import re
import sys
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def search(keyword, limit=14):
    url = "https://m.enuri.com/search.jsp?keyword=" + urllib.parse.quote(keyword)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        html = resp.read().decode("utf-8", "replace")
    items = []
    for m in re.finditer(r'"@type":"Product","name":"(.*?)".*?"offers":\{"@type":"(Aggregate)?Offer",'
                         r'"priceCurrency":"KRW","(?:low)?[Pp]rice":(\d+)', html):
        name = m.group(1).encode().decode("unicode_escape") if "\\u" in m.group(1) else m.group(1)
        items.append({"name": name, "price": int(m.group(3)), "agg": bool(m.group(2))})
    return items[:limit]


if __name__ == "__main__":
    for kw in sys.argv[1:]:
        print("### " + kw)
        for it in search(kw):
            print("  %-72s %8d원 %s" % (it["name"][:72], it["price"], "카탈로그" if it["agg"] else ""))
