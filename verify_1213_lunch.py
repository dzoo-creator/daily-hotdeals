#!/usr/bin/env python3
"""12/13 아침: 카카오 톡딜 기존 딜 전수 재확인 (상품 상세·옵션 재고·쿠폰·최대할인 API)."""
import json
import os
import re
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json",
                                               "Accept-Language": "ko-KR,ko;q=0.9"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def product_path(url):
    m = re.match(r"https://store\.kakao\.com/([^/]+)/products/(\d+)", url)
    return (m.group(1), m.group(2)) if m else (None, None)


def options_of(base):
    try:
        opts = get(base + "/options/instant")["data"].get("options", [])
        return [{"name": o.get("name"), "stock": o.get("quantity"), "soldOut": o.get("soldOut"),
                 "addPrice": o.get("addPrice")} for o in opts]
    except Exception:  # noqa: BLE001
        pass
    try:
        data = get(base + "/options")["data"]
        return [{"name": (o.get("value") or o.get("name")), "stock": o.get("stock"),
                 "soldOut": o.get("soldOut"), "addPrice": o.get("addPrice")}
                for o in data.get("options", [])]
    except Exception as exc:  # noqa: BLE001
        return [{"error": str(exc)}]


def main():
    with open(DEALS, encoding="utf-8") as fh:
        data = json.load(fh)
    targets = [d for d in data["deals"] if d.get("mall") == "카카오 톡딜"]
    out = []
    for deal in targets:
        store, pid = product_path(deal.get("url", ""))
        base = "https://store.kakao.com/a/f-m/%s/products/%s" % (store, pid)
        row = {"id": deal["id"], "title": deal["title"], "listed": deal["price"],
               "unit": deal.get("unit"), "url": deal["url"], "store": store, "pid": pid}
        try:
            det = get(base + "/detail")["data"]
            price = det.get("price") or {}
            td = det.get("talkDeal") or {}
            dl = det.get("delivery") or {}
            rv = det.get("review") or {}
            row.update({
                "status": det.get("status"),
                "standard": price.get("standardPrice"),
                "discounted": price.get("discountedPrice"),
                "minDiscounted": price.get("minDiscountedPrice"),
                "maxDiscounted": price.get("maxDiscountedPrice"),
                "talkStatus": td.get("status"),
                "talkFrom": (td.get("period") or {}).get("from"),
                "talkTo": (td.get("period") or {}).get("to"),
                "talkDiscount": td.get("discountPrice"),
                "shipFee": dl.get("deliveryFee"), "jeju": dl.get("jejuAreaAdditionalFee"),
                "reviewCount": rv.get("reviewCount"), "rating": rv.get("averageRating"),
                "positive": rv.get("productPositivePercentage"),
                "image": ((det.get("image") or {}).get("images") or [None])[0],
                "name": det.get("name"),
            })
        except Exception as exc:  # noqa: BLE001
            row["error"] = str(exc)
        time.sleep(0.3)
        row["options"] = options_of(base)
        time.sleep(0.3)
        try:
            cps = get("https://store.kakao.com/a/f-s/products/%s/coupons?size=100" % pid)["data"]
            row["coupons"] = [{"name": c.get("name"), "discount": c.get("discountPrice"),
                               "expiredAt": c.get("expiredAt")} for c in cps.get("coupons", [])
                              if str(c.get("expiredAt") or "") >= "20261213000000"]
        except Exception as exc:  # noqa: BLE001
            row["couponsError"] = str(exc)
        time.sleep(0.3)
        try:
            md = get(base + "/max-discount-info")["data"]
            row["maxTotal"] = md.get("totalDiscountedPrice")
            row["maxInfoKeys"] = list(md.keys())
            row["maxCoupon"] = ((md.get("couponDiscountInfo") or {}).get("bestCoupon") or {}).get("couponTitle")
            row["maxAdminCart"] = ((md.get("couponDiscountInfo") or {}).get("bestAdminCartCoupon") or {}).get("couponTitle")
        except Exception as exc:  # noqa: BLE001
            row["maxDiscountError"] = str(exc)
        out.append(row)
        time.sleep(0.3)
        print("%-44s %-10s %-10s base %6s disc %6s talk %6s tot %6s opts %d" % (
            row["id"][:44], row.get("status"), row.get("talkStatus"), row.get("standard"),
            row.get("discounted"), row.get("talkDiscount"), row.get("maxTotal"), len(row.get("options") or [])),
            flush=True)
    with open(os.path.join(ROOT, "scripts", "data", "kakao-recheck-1213-lunch.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("저장 %d건" % len(out))


if __name__ == "__main__":
    main()
