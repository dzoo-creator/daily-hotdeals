#!/usr/bin/env python3
"""12/13 아침: 카카오 톡딜 신규 후보 상품 상세·옵션 확인."""
import json
import sys
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

CANDIDATES = [
    ("pigeon", "10704710"),
    ("hanchon1982", "243465904"),
    ("chamdoggaebi", "59337712"),
    ("jycu", "245548941"),
    ("shinsegaefood", "254886992"),
    ("mssfood2", "425479250"),
    ("yoloburo", "823201034"),
    ("kleannara", "96171906"),
    ("weple", "395608463"),
    ("eatpisode", "685415928"),
    ("livmom", "50983630"),
    ("yoloburo", "796739973"),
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
    det = get(base + "/detail")["data"]
    price = det.get("price") or {}
    td = det.get("talkDeal") or {}
    dl = det.get("delivery") or {}
    rv = det.get("review") or {}
    row.update({"name": det.get("name"), "status": det.get("status"),
                "standard": price.get("standardPrice"), "discounted": price.get("discountedPrice"),
                "talkStatus": td.get("status"), "talkTo": (td.get("period") or {}).get("to"),
                "talkDiscount": td.get("discountPrice"), "ship": dl.get("deliveryFee"),
                "jeju": dl.get("jejuAreaAdditionalFee"),
                "review": rv.get("reviewCount"), "rating": rv.get("averageRating"),
                "positive": rv.get("productPositivePercentage"),
                "image": ((det.get("image") or {}).get("images") or [None])[0]})
    time.sleep(0.3)
    row["options"] = options_of(base)
    time.sleep(0.3)
    try:
        md = get(base + "/max-discount-info")["data"]
        row["maxTotal"] = md.get("totalDiscountedPrice")
    except Exception as exc:  # noqa: BLE001
        row["maxTotalError"] = str(exc)
    out.append(row)
    print("%-14s %-9s %-9s std %7s disc %7s talk %6s max %7s | %s" % (
        store, pid, row["talkStatus"], row["standard"], row["discounted"], row["talkDiscount"],
        row.get("maxTotal"), (row["name"] or "")[:38]), flush=True)
    time.sleep(0.3)

json.dump(out, open("scripts/data/kakao-new-candidates-1213.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for r in out:
    print("=" * 100)
    print(r["name"], "|", r["url"])
    print(" ship", r.get("ship"), "jeju", r.get("jeju"), "| review", r.get("review"), r.get("rating"), r.get("positive"),
          "| talk", r.get("talkTo"))
    for o in (r.get("options") or [])[:8]:
        print("   -", (o.get("name") or "")[:60], "| stock", o.get("stock"), "| add", o.get("addPrice"))
