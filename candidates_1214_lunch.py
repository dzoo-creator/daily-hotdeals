#!/usr/bin/env python3
"""12/14 점심: 카카오 톡딜 신규 후보 상품 상세·옵션·쿠폰·최대할인 확인."""
import json
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

CANDIDATES = [
    ("yogurtvillage", "224050046"),   # 수제 그릭요거트 1kg
    ("ourhomecommerce", "519928852"), # 아워홈 온더고 도시락 12팩
    ("yoloburo", "807363141"),        # ?
    ("dongashop", "815016421"),       # 나랑드사이더?
    ("essaleda", "339004900"),        # 삼광쌀 10kg?
    ("weiple", "795168170"),          # ?
    ("weople", "795168170"),
    ("weple", "795168170"),           # 한우 육회?
    ("dongashop", "599581708"),       # 라인바싸?
    ("myhnb", "89003354"),            # 부광 칫솔?
    ("namyangi", "774027408"),        # 아이엠마더 분유?
    ("mrdangol", "707857243"),        # 부사사과?
    ("babybrezza", "254408903"),      # 분유제조기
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
    try:
        d = get(base + "/options")["data"]
        return [{"name": (o.get("value") or o.get("name")), "stock": o.get("stock"),
                 "addPrice": o.get("addPrice")} for o in d.get("options", [])]
    except Exception as exc:  # noqa: BLE001
        return [{"error": str(exc)}]


out = []
for store, pid in CANDIDATES:
    base = "https://store.kakao.com/a/f-m/%s/products/%s" % (store, pid)
    row = {"store": store, "pid": pid, "url": "https://store.kakao.com/%s/products/%s" % (store, pid)}
    try:
        det = get(base + "/detail")["data"]
    except Exception as exc:  # noqa: BLE001
        print("%-16s %-10s ERROR %s" % (store, pid, exc), flush=True)
        continue
    price = det.get("price") or {}
    td = det.get("talkDeal") or {}
    dl = det.get("delivery") or {}
    rv = det.get("review") or {}
    row.update({"name": det.get("name"), "status": det.get("status"),
                "standard": price.get("standardPrice"), "discounted": price.get("discountedPrice"),
                "minDisc": price.get("minDiscountedPrice"), "maxDisc": price.get("maxDiscountedPrice"),
                "talkStatus": td.get("status"), "talkFrom": (td.get("period") or {}).get("from"),
                "talkTo": (td.get("period") or {}).get("to"), "talkDiscount": td.get("discountPrice"),
                "shipFee": dl.get("deliveryFee"), "reviewCount": rv.get("reviewCount"),
                "positive": rv.get("productPositivePercentage"),
                "image": ((det.get("image") or {}).get("images") or [None])[0],
                "categoryNames": [c.get("name") for c in (det.get("categories") or [])]})
    time.sleep(0.25)
    try:
        md = get(base + "/max-discount-info")["data"]
        row["maxTotal"] = md.get("totalDiscountedPrice")
        row["bestCoupon"] = ((md.get("couponDiscountInfo") or {}).get("bestCoupon") or {}).get("couponTitle")
        row["bestCart"] = ((md.get("couponDiscountInfo") or {}).get("bestAdminCartCoupon") or {}).get("couponTitle")
    except Exception as exc:  # noqa: BLE001
        row["maxError"] = str(exc)
    time.sleep(0.25)
    try:
        cps = get("https://store.kakao.com/a/f-s/products/%s/coupons?size=100" % pid)["data"]
        row["coupons"] = [{"name": c.get("name"), "discount": c.get("discountPrice"),
                           "expiredAt": c.get("expiredAt")} for c in cps.get("coupons", [])
                          if str(c.get("expiredAt") or "") >= "20261214000000"]
    except Exception as exc:  # noqa: BLE001
        row["couponsError"] = str(exc)
    time.sleep(0.25)
    row["options"] = options_of(base)
    out.append(row)
    print("%-16s %-10s %-8s std %7s disc %7s talk %7s max %7s | %s" % (
        store, pid, row.get("status"), row.get("standard"), row.get("discounted"),
        row.get("talkDiscount"), row.get("maxTotal"), (row.get("name") or "")[:40]), flush=True)

with open("scripts/data/kakao-candidates-1214-lunch.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("저장 %d건" % len(out))
