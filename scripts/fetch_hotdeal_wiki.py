#!/usr/bin/env python3
"""hotdeal.wiki '오늘하루 특가' 수집 스크립트.

사용법:
    python3 scripts/fetch_hotdeal_wiki.py                # 목록 + 상세(관련 카테고리만)
    python3 scripts/fetch_hotdeal_wiki.py --with-details # 목록 전체 상세 수집
    python3 scripts/fetch_hotdeal_wiki.py --list-only    # 목록만

수집 결과: scripts/data/wiki-deals.json
  { "fetchedAt": "...", "source": "https://hotdeal.wiki/", "total": N, "items": [...] }

상세 페이지에서 얻는 값:
  category      - hotdeal.wiki 카테고리 (식품/생활용품/주방용품/출산·유아동 ...)
  brand         - JSON-LD brand
  priceHistory  - 최근 30일 가격 기록 {days, lowest, average, highest, diffPct, changes}
  checkedAt     - hotdeal.wiki 가격 확인 시각
  buyUrl        - 쿠팡 정식 상품 URL 또는 토스쇼핑 링크(제휴 파라미터 제거)
  shipping      - 상세페이지 배송 안내 문장
  detailUrl     - hotdeal.wiki 상품 상세 페이지

외부 의존성 없음(표준 라이브러리만 사용). 매일 아침/점심 루틴에서 그대로 재사용한다.
"""
import argparse
import datetime as dt
import html as html_mod
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://hotdeal.wiki"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts", "data", "wiki-deals.json")
CACHE = os.path.join(ROOT, "scripts", "data", "cache")

# 가족 생활과 무관한 카테고리(수집은 하되 build 단계에서 걸러진다)
CATEGORIES = ["생활용품", "식품", "패션의류잡화", "뷰티", "가전/디지털", "가구/홈데코",
              "주방용품", "도서", "스포츠/레저", "자동차용품", "문구/오피스",
              "출산/유아동", "완구/취미", "반려/애완용품", "여행/취미", "음반/DVD", "해외투어"]


def fetch(url, retries=3, timeout=30):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": UA,
                              "Accept-Language": "ko-KR,ko;q=0.9",
                              "Accept": "text/html,application/xhtml+xml"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", "replace")
        except Exception as exc:  # noqa: BLE001 - 네트워크 예외 전부 재시도
            last = exc
            time.sleep(1.2 * (attempt + 1))
    raise RuntimeError("fetch failed: %s (%s)" % (url, last))


def cached_fetch(url, name, refresh=False):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not refresh and os.path.exists(path) and os.path.getsize(path) > 2000:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    body = fetch(url)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body)
    return body


def clean(text):
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = html_mod.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def won(text):
    digits = re.sub(r"[^0-9]", "", text or "")
    return int(digits) if digits else None


def parse_cards(page):
    """오늘하루 특가 목록의 카드들을 파싱한다."""
    items = []
    for block in re.findall(r'<article class="catalog-card api-catalog-card".*?</article>', page, re.S):
        deal_id = re.search(r'data-deal-id="(\d+)"', block)
        href = re.search(r'<a class="catalog-image" href="(/product/(\d+)/[^"]*)"', block)
        if not deal_id or not href:
            continue
        img = re.search(r'<img src="([^"]+)"', block)
        discount = re.search(r'discount-badge">([\d.]+)%', block)
        end_at = re.search(r'data-end-at="(\d+)"', block)
        server_now = re.search(r'data-server-now="(\d+)"', block)
        mall = re.search(r'source-badge source-badge--([a-z]+)">([^<]+)<', block)
        rating = re.search(r'signal-rating">.*?</i>\s*([\d.]+)\s*<small>\(([\d,]+)\)', block, re.S)
        title = re.search(r'<h2><a href="[^"]+">(.*?)</a></h2>', block, re.S)
        price = re.search(r'<div class="catalog-price">\s*<strong>([\d.]+)%</strong>\s*<b>([\d,]+)원</b>', block, re.S)
        original = re.search(r'<del>([\d,]+)원</del>', block)
        if not title or not price:
            continue
        mall_name = mall.group(2).strip() if mall else ""
        items.append({
            "dealId": deal_id.group(1),
            "productId": href.group(2),
            "detailUrl": BASE + href.group(1),
            "image": img.group(1) if img else "",
            "mall": mall_name,
            "discountRate": float(discount.group(1)) if discount else None,
            "endsAtEpoch": int(end_at.group(1)) if end_at else None,
            "serverNowEpoch": int(server_now.group(1)) if server_now else None,
            "rating": float(rating.group(1)) if rating else None,
            "reviewCount": int(rating.group(2).replace(",", "")) if rating else None,
            "title": clean(title.group(1)),
            "price": won(price.group(2)),
            "originalPrice": won(original.group(1)) if original else None,
        })
    return items


def parse_detail(page, base_item):
    """상품 상세 페이지에서 카테고리·가격 기록·구매 링크를 뽑는다."""
    out = dict(base_item)
    # JSON-LD
    for raw in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        graph = data.get("@graph") if isinstance(data, dict) else None
        nodes = graph if isinstance(graph, list) else [data]
        for node in nodes:
            if isinstance(node, dict) and node.get("@type") == "Product":
                out["category"] = node.get("category") or out.get("category")
                brand = node.get("brand")
                if isinstance(brand, dict):
                    out["brand"] = brand.get("name")
                elif isinstance(brand, str):
                    out["brand"] = brand
                imgs = node.get("image")
                if isinstance(imgs, list) and imgs and not out.get("imgLarge"):
                    out["imgLarge"] = imgs[0]
                sku = node.get("sku")
                if isinstance(sku, str) and ":" in sku:
                    out["sku"] = sku
    # 카테고리(브레드크럼)
    if not out.get("category"):
        m = re.search(r'<nav class="breadcrumb".*?</nav>', page, re.S)
        if m:
            crumbs = [clean(c) for c in re.findall(r'<span>(.*?)</span>', m.group(0), re.S)]
            crumbs = [c for c in crumbs if c]
            if crumbs:
                out["category"] = crumbs[0]
    # 최근 가격 기록
    strip = re.search(r'price-insight-strip".*?</div>\s*</div>|price-insight-strip".*?(?=<div class="price-history-summary|</div>\s*</div>)', page, re.S)
    text = clean(strip.group(0)) if strip else clean(page)
    hist = {}
    for key, label in (("days", "가격 기록"), ("lowest", "최근 최저가"),
                       ("average", "최근 평균가"), ("highest", "최근 최고가")):
        m = re.search(label + r"\s*([0-9,.]+원|[0-9]+일)", text)
        if not m:
            continue
        if key == "days":
            hist["days"] = int(re.sub(r"[^0-9]", "", m.group(1)) or 0)
        else:
            hist[key] = won(m.group(1))
    m = re.search(r"평균보다\s*([0-9.]+)%\s*저렴", text)
    if m:
        hist["diffPct"] = float(m.group(1))
    m = re.search(r"가격 변동\s*([0-9]+)회", text)
    if m:
        hist["changes"] = int(m.group(1))
    if hist:
        out["priceHistory"] = hist
    # 가격 확인 시각
    m = re.search(r'price-checked-at"[^>]*>.*?가격 확인\s*([0-9]{1,2}\.[0-9]{1,2}\s*[0-9]{1,2}:[0-9]{2})', page, re.S)
    if m:
        out["checkedAt"] = re.sub(r"\s+", " ", m.group(1)).strip()
    # 구매 링크: 공유 URL(제휴 파라미터)에서 정식 상품 URL을 만든다.
    share = re.search(r'data-share-url="([^"]+)"', page)
    if share:
        share_url = html_mod.unescape(share.group(1))
        out["shareUrl"] = share_url
        out["buyUrl"] = canonical_buy_url(share_url)
    if not out.get("buyUrl"):
        go = re.search(r'<a class="buy-button" href="(/go\.php\?id=\d+)"', page)
        out["buyUrl"] = BASE + go.group(1) if go else out.get("detailUrl")
    # 배송 안내
    ship = None
    m = re.search(r"<dt>배송방법</dt><dd>(.*?)</dd>", page, re.S)
    if m:
        ship = clean(m.group(1))
    else:
        m = re.search(r"배송비\s*(무료배송[^<]{0,80}|[0-9,]+원[^<]{0,60})", page)
        if m:
            ship = clean(m.group(0))
    if ship:
        ship = re.sub(r"\s*-\s*", " · ", ship)
        out["shipping"] = ship[:160]
    # 원산지/제조국
    m = re.search(r"<dt>제조국\(원산지\)</dt><dd>(.*?)</dd>", page, re.S)
    if m:
        out["origin"] = clean(m.group(1))[:120]
    return out


def canonical_buy_url(share_url):
    """제휴 파라미터를 걷어낸 정식 상품 URL."""
    try:
        parsed = urllib.parse.urlsplit(share_url)
    except ValueError:
        return share_url
    qs = urllib.parse.parse_qs(parsed.query)
    if "link.coupang.com" in parsed.netloc or "coupang.com" in parsed.netloc:
        page_key = (qs.get("pageKey") or [""])[0]
        item_id = (qs.get("itemId") or [""])[0]
        vendor = (qs.get("vendorItemId") or [""])[0]
        if page_key:
            url = "https://www.coupang.com/vp/products/%s" % page_key
            params = {}
            if item_id:
                params["itemId"] = item_id
            if vendor:
                params["vendorItemId"] = vendor
            return url + ("?" + urllib.parse.urlencode(params) if params else "")
    if "toss.shopping" in parsed.netloc:
        # 제휴(referrer=affiliate) 표시만 제거하고 상품 식별자는 남긴다.
        return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))
    return share_url


def wants_detail(item, with_details, priority_categories):
    if with_details:
        return True
    cat = item.get("category")
    if cat is None:
        return True  # 아직 카테고리를 모르면 상세를 봐서 확인
    return cat in priority_categories


PRIORITY = {"식품", "생활용품", "주방용품", "출산/유아동", "가전/디지털", "뷰티", "가구/홈데코"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--with-details", action="store_true", help="목록 전체 상세 수집")
    ap.add_argument("--list-only", action="store_true", help="목록만 수집")
    ap.add_argument("--refresh", action="store_true", help="오늘 캐시를 무시하고 새로 받기")
    ap.add_argument("--delay", type=float, default=0.45)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    page = cached_fetch(BASE + "/", "today.html", refresh=args.refresh)
    items = parse_cards(page)
    if not items:
        sys.exit("카드 파싱 실패 - 페이지 구조가 바뀌었을 수 있습니다.")
    updated = re.search(r"(\d{1,2}\.\d{1,2}\s+\d{1,2}:\d{2})\s*업데이트", clean(page))
    print("목록 %d건 (hotdeal.wiki %s 업데이트)" % (len(items), updated.group(1) if updated else "?"))

    # 카테고리만 먼저 채운다(목록 페이지에는 카테고리 표기가 없어 상세 브레드크럼을 사용).
    if not args.list_only:
        from concurrent.futures import ThreadPoolExecutor
        done = {"n": 0}

        def load(item):
            name = "%s.html" % item["productId"]
            try:
                page = cached_fetch(item["detailUrl"], name, refresh=args.refresh)
                result = parse_detail(page, item)
            except Exception as exc:  # noqa: BLE001
                print("  ! 상세 실패 %s: %s" % (item["title"][:24], exc), file=sys.stderr)
                return item
            done["n"] += 1
            if done["n"] % 25 == 0:
                print("  상세 %d/%d" % (done["n"], len(items)))
            time.sleep(args.delay)
            return result

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            items = list(pool.map(load, items))

    payload = {
        "fetchedAt": dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).replace(microsecond=0).isoformat(),
        "source": BASE + "/",
        "wikiUpdatedAt": updated.group(1) if updated else None,
        "total": len(items),
        "items": items,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    with_hist = sum(1 for i in items if i.get("priceHistory"))
    with_cat = sum(1 for i in items if i.get("category"))
    print("저장: %s (%d건 · 카테고리 %d건 · 가격기록 %d건)" % (OUT, len(items), with_cat, with_hist))


if __name__ == "__main__":
    main()
