#!/usr/bin/env python3
"""12/14 아침: 카카오 톡딜 신규 후보 상품 상세·옵션·쿠폰 확인."""
import json
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

CANDIDATES = [
    ("ggeebbbii", "116738329"),      # 제주 조생감귤 4.5kg
    ("themishik", "158972009"),      # 더미식 백미밥 24개
    ("jeollayouth", "667972878"),    # 우리쌀 떡국떡 1kg 3봉
    ("greesim", "172997154"),        # 서울우유 검은콩 두유 20팩
    ("ham00", "816436880"),          # 참기름 350ml 2병
    ("clakorea", "380446999"),       # 캡슐세제 100개입
    ("huggly", "543545385"),         # KF94 마스크 100매
    ("kwangdongmall", "78647926"),   # 광동 삼다수 2L 24입
    ("samlip", "71186262"),          # 삼립 호빵네빵
    ("seaman9036", "105815235"),     # 연어?
    ("hunhunsusan", "11006026"),     # 깐새우장 300g 3통
    ("wonjukumsung", "800659966"),   # 한돈 돼지갈비찜 750g
    ("thesingsing", "219911677"),    # ?
    ("mrdangol", "707857243"),       # ?
    ("myhnb", "89003354"),           # ?
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def options_of(base):
    try:
        return [{"name": o.get("name"), "stock": o.get("quantity"), "addPrice": o.get("addPrice"),
                 "soldOut": o.get("soldOut")} for o in get(base + "/options/instant")["data"]["options"]]
    except Exception:  # noqa: BLE001
        pass
    d = get(base + "/options")["data"]
    return [{"name": (o.get("value") or o.get("name")), "stock": o.get("stock"),
             "addPrice": o.get("addPrice")} for o in d.get("options", [])]


out = []
for store, pid in CANDIDATES:
    base = "https://store.kakao.com/a/f-m/%s/products/%s" % (store, pid)
    row = {"store": store, "pid": pid, "url": "https://store.kakao.com/%s/products/%s" % (store, pid)}
    try:
        det = get(base + "/detail")["data"]
    except Exception as exc:  # noqa: BLE001
        print("%-14s %-10s ERROR %s" % (store, pid, exc), flush=True)
        continue
    price = det.get("price") or {}
    td = det.get("talkDeal") or {}
    dl = det.get("delivery") or {}
    rv = det.get("review") or {}
    row.update({"name": det.get("name"), "status": det.get("status"),
                "standard": price.get("standardPrice"), "discounted": price.get("discountedPrice"),
                "talkStatus": td.get("status"), "talkFrom": (td.get("period") or {}).get("from"),
                "talkTo": (td.get("period") or {}).get("to"),
                "talkDiscount": td.get("discountPrice"), "ship": dl.get("deliveryFee"),
                "jeju": dl.get("jejuAreaAdditionalFee"),
                "review": rv.get("reviewCount"), "rating": rv.get("averageRating"),
                "positive": rv.get("productPositivePercentage"),
                "image": ((det.get("image") or {}).get("images") or [None])[0]})
    time.sleep(0.3)
    try:
        row["options"] = options_of(base)
    except Exception as exc:  # noqa: BLE001
        row["optionsError"] = str(exc)
    time.sleep(0.3)
    try:
        cps = get("https://store.kakao.com/a/f-s/products/%s/coupons?size=100" % pid)["data"]
        row["coupons"] = [{"name": c.get("name"), "discount": c.get("discountPrice"),
                           "min": c.get("minOrderPrice"), "expiredAt": c.get("expiredAt")}
                          for c in cps.get("coupons", [])
                          if str(c.get("expiredAt") or "") >= "20261214000000"]
    except Exception as exc:  # noqa: BLE001
        row["couponsError"] = str(exc)
    time.sleep(0.3)
    try:
        md = get(base + "/max-discount-info")["data"]
        row["maxTotal"] = md.get("totalDiscountedPrice")
    except Exception as exc:  # noqa: BLE001
        row["maxTotalError"] = str(exc)
    out.append(row)
    print("%-14s %-10s %-9s %-9s std %7s disc %7s talk %6s max %7s | %s" % (
        store, pid, row.get("status"), row.get("talkStatus"), row.get("standard"),
        row.get("discounted"), row.get("talkDiscount"), row.get("maxTotal"),
        (row.get("name") or "")[:40]), flush=True)
    time.sleep(0.3)

json.dump(out, open("scripts/data/kakao-new-candidates-1214.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for r in out:
    print("=" * 100)
    print(r.get("name"), "|", r["url"])
    print(" ship", r.get("ship"), "jeju", r.get("jeju"), "| review", r.get("review"), r.get("rating"),
          r.get("positive"), "| talk", r.get("talkFrom"), "~", r.get("talkTo"))
    for o in (r.get("options") or [])[:6]:
        print("   -", (o.get("name") or "")[:70], "| stock", o.get("stock"), "| add", o.get("addPrice"))
    print("  coupons:", r.get("coupons"))
