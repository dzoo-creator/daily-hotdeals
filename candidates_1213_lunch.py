#!/usr/bin/env python3
"""12/13 점심: 카카오 톡딜 신규 후보 상품 상세·옵션·쿠폰·최대할인 확인."""
import json
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

CANDIDATES = [
    ("greenbean", "186624979"),     # 전라도식 포기김치 8kg
    ("edaymall", "42836082"),       # 베지밀 고단백 두유 190ml 48팩
    ("mmfarm", "125856987"),        # 국내산 햇 서리태 1kg
    ("frankliin", "801171260"),     # 프랭클린 주방세제 2개+리필 1개
    ("nuldam", "63422823"),         # 널담 뚱카롱 2박스
    ("weple", "80054947"),          # 산지직송 통영 생굴 1kg
    ("pngshop", "530809278"),       # 헤드앤숄더 두피샴푸 850ml 3개+80ml 2개
    ("nutsholic", "16289210"),      # 하루견과 20봉 선물세트 1+1
    ("hanchon1982", "243465904"),   # 한촌 설렁탕 500g 8팩
    ("leonardi", "398142823"),      # 레오나르디 화이트 발사믹 콘디멘토 250ml
    ("thebodyshop", "13479396"),    # 더바디샵 샤워젤 1+1
    ("wagensteiger", "780396135"),  # 바겐슈타이거 톱니 나이프 S+L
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
        row["error"] = str(exc)
        out.append(row)
        print("ERR %-14s %-10s %s" % (store, pid, exc), flush=True)
        continue
    price = det.get("price") or {}
    td = det.get("talkDeal") or {}
    dl = det.get("delivery") or {}
    rv = det.get("review") or {}
    row.update({"name": det.get("name"), "status": det.get("status"),
                "standard": price.get("standardPrice"), "discounted": price.get("discountedPrice"),
                "minDiscounted": price.get("minDiscountedPrice"), "maxDiscounted": price.get("maxDiscountedPrice"),
                "talkStatus": td.get("status"), "talkFrom": (td.get("period") or {}).get("from"),
                "talkTo": (td.get("period") or {}).get("to"), "talkDiscount": td.get("discountPrice"),
                "ship": dl.get("deliveryFee"), "jeju": dl.get("jejuAreaAdditionalFee"),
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
                           "min": c.get("minOrderPrice"), "expiredAt": c.get("expiredAt"),
                           "status": c.get("status")} for c in cps.get("coupons", [])
                          if str(c.get("expiredAt") or "") >= "20261213000000"]
    except Exception as exc:  # noqa: BLE001
        row["couponsError"] = str(exc)
    time.sleep(0.3)
    try:
        md = get(base + "/max-discount-info")["data"]
        row["maxTotal"] = md.get("totalDiscountedPrice")
        row["maxCoupon"] = ((md.get("couponDiscountInfo") or {}).get("bestCoupon") or {}).get("couponTitle")
        row["maxAdminCart"] = ((md.get("couponDiscountInfo") or {}).get("bestAdminCartCoupon") or {}).get("couponTitle")
        row["maxPay"] = ((md.get("payDiscountInfo") or {}).get("bestPayDiscount") or {}).get("title")
    except Exception as exc:  # noqa: BLE001
        row["maxDiscountError"] = str(exc)
    out.append(row)
    print("%-14s %-10s %-9s std %7s talk %6s max %7s ship %5s | %s" % (
        store, pid, row.get("talkStatus"), row.get("standard"), row.get("talkDiscount"),
        row.get("maxTotal"), row.get("ship"), (row.get("name") or "")[:36]), flush=True)
    time.sleep(0.3)

with open("scripts/data/kakao-new-candidates-1213-lunch.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("저장 %d건" % len(out))
