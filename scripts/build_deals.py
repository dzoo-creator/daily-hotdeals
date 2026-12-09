#!/usr/bin/env python3
"""hotdeal.wiki 수집 결과 + 직접 검증한 딜을 하나의 deals.json 으로 합친다.

    python3 scripts/build_deals.py            # deals.json 생성 + index.html fallback 갱신
    python3 scripts/build_deals.py --dry-run  # 결과 요약만 출력

원칙
  * 직접 검증한 딜(source 없음/curated)은 그대로 유지한다.
  * hotdeal.wiki 딜은 **30일 평균가보다 실제로 낮은 상품만** 넣는다(부풀린 정가 배제).
  * 반려동물·전처리 채소·도서·음반 등 가족 생활과 무관한 품목은 뺀다.
  * 링크는 쿠팡 정식 상품 URL 또는 토스쇼핑 상품 링크만 쓴다(검색·기획전 링크 금지).
"""
import argparse
import datetime as dt
import json
import os
import re
import time
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEALS = os.path.join(ROOT, "deals.json")
INDEX = os.path.join(ROOT, "index.html")
WIKI = os.path.join(ROOT, "scripts", "data", "wiki-deals.json")
BLOCK = os.path.join(ROOT, "scripts", "data", "deal-blocklist.json")
KST = dt.timezone(dt.timedelta(hours=9))

# 가족 생활과 무관해 걷어내는 품목
EXCLUDE_TITLE = [
    "고양이", "강아지", "애견", "반려", "캣타워", "사료", "모래", "윔지스", "펫", "배변패드",
    "세척무", "깐대파", "다듬은", "손질무",
    "담배", "주류", "와인", "맥주", "소주",
    "성인용", "콘돔",
]
# 카테고리 자체를 쓰지 않는 hotdeal.wiki 분류
EXCLUDE_CATEGORY = {"도서", "음반/DVD", "반려/애완용품"}

FOOD_WORDS = [
    "약과", "던킨", "두유", "김치", "떡국떡", "고춧가루", "김밥김", "견과", "장조림", "브로콜리",
    "고구마", "삼겹", "감귤", "사과", "알밤", "칼집밤", "오징어", "게장", "갈비탕", "치킨", "우동",
    "떡볶이", "쌀", "계란과자", "아메리카노", "애사비", "블루베리", "코코아", "드레싱", "식용유",
    "생강청", "유자차", "육수", "장어", "골뱅이", "가리비", "단감", "토마토", "양파", "땅콩",
    "콩튀", "호박", "연어", "근위", "진미채", "찰떡", "어묵", "리조또", "비빔밥", "국밥", "족발",
    "흑돼지", "목살", "다짐육", "불고기", "수육", "너겟", "만두", "라면", "밥", "빵", "과자",
    "음료", "커피", "생수", "사이다", "우유", "요거트", "요구르트", "샐러드", "나물", "버섯",
    "들깨탕", "콩나물", "두부", "계란", "달걀", "쌀떡", "치즈", "버터", "참기름", "간장", "된장",
    "고추장", "소금", "설탕", "밀가루", "오일", "쥬스", "주스", "탄산", "홍삼", "비타민",
    "겉절이", "그린라벨", "마이포켓넛츠", "사탕", "라만트",
]
KITCHEN_WORDS = ["냄비", "프라이팬", "밀폐용기", "수저", "커트러리", "티포트", "찜솥", "곰솥",
                 "중식도", "칼", "집게", "핀셋", "국보관", "식기", "접시", "컵", "텀블러", "도마",
                 "거치대", "행주", "수세미"]
BABY_WORDS = ["분유", "이유식", "유모차", "아기", "베이비", "유아", "기저귀", "젖병", "쪽쪽이", "베베쿡",
              "아동", "키즈", "장난감", "퍼즐", "블록"]
LIVING_WORDS = ["화장지", "휴지", "섬유유연제", "세제", "샴푸", "치약", "칫솔", "건전지", "핫팩",
                "빨래건조대", "멀티탭", "마스크", "세정제", "수납", "방석", "담요", "이불", "토퍼",
                "커튼", "디퓨저", "양초", "캔들", "행거", "티슈", "물티슈", "면도", "칫솔살균",
                "발각질", "동전패치", "마사지", "보조배터리", "충전기", "케이블"]

CATEGORY_MAP = {
    "식품": "food",
    "생활용품": "living",
    "주방용품": "kitchen",
    "출산/유아동": "baby",
    "가전/디지털": "digital",
    "뷰티": "style",
    "패션의류잡화": "style",
    "가구/홈데코": "living",
    "여행/취미": "travel",
    "해외투어": "travel",
    "스포츠/레저": "style",
    "자동차용품": "living",
    "문구/오피스": "living",
    "완구/취미": "baby",
}


# Public rules describe shapes, never real names or family-specific terms.
PRIVATE_GUARD_FILE = os.path.join(os.path.dirname(ROOT), ".private", "hotdeal-blocklist.txt")
PERSONAL_BLOCK_PATTERNS = (
    r"(?<![\d-])01[016789][ .-]?\d{3,4}[ .-]?\d{4}(?!\d)",
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    r"\d{1,3}\s*(?:개월|살)\s*인\s+[가-힣]{2,12}(?:에게|이는|은|는)(?=\s|[,.!?·]|$)",
    r"(?:우리\s*(?:아이|아기|딸|아들)|(?:아이|아기|딸|아들)(?:의)?\s*(?:이름|별명|월령))"
    r"\s*(?::|은|는|이|가)\s*[가-힣0-9]{2,12}",
    r"(?:생년월일|출생일|생일)\s*[:：]\s*\d{2,4}\s*[./년-]\s*\d{1,2}\s*[./월-]\s*\d{1,2}",
)


def assert_no_personal_info(payload):
    """Reject unsafe public output without logging the matched value."""
    patterns = list(PERSONAL_BLOCK_PATTERNS)
    try:
        with open(PRIVATE_GUARD_FILE, encoding="utf-8") as fh:
            patterns.extend(line.strip() for line in fh if line.strip() and not line.lstrip().startswith("#"))
    except FileNotFoundError:
        pass
    except (OSError, UnicodeError):
        raise SystemExit("[BLOCKED] Cannot read private filter configuration.") from None
    try:
        compiled = [re.compile(pattern) for pattern in patterns]
    except re.error:
        raise SystemExit("[BLOCKED] Invalid private filter configuration.") from None

    def strings(value):
        if isinstance(value, str):
            yield unicodedata.normalize("NFKC", value)
        elif isinstance(value, dict):
            for item in value.values():
                yield from strings(item)
        elif isinstance(value, list):
            for item in value:
                yield from strings(item)

    for value in strings(payload):
        if any(pattern.search(value) for pattern in compiled):
            raise SystemExit("[BLOCKED] 공개 데이터에 개인정보로 보이는 문구가 있어 저장하지 않았습니다.")


def has(text, words):
    return any(w in text for w in words)


def food_sub(title):
    t = title
    if has(t, ["냉동", "만두", "너겟", "아이스크림", "떡볶이", "구워먹는"]):
        return "frozen"
    if has(t, ["국밥", "갈비탕", "즉석", "우동", "비빔밥", "리조또", "밀키트", "들깨탕"]):
        return "mealkit"
    if has(t, ["두유", "우유", "음료", "아메리카노", "커피", "생수", "사이다", "유자차", "코코아",
               "애사비", "탄산", "주스", "쥬스", "홍삼", "라만트"]):
        return "drink"
    if has(t, ["김치", "겉절이", "김밥김", "견과", "그린라벨", "마이포켓넛츠", "과자", "약과",
               "사탕", "초콜릿", "던킨", "떡국떡", "쌀", "장조림", "고춧가루", "식용유",
               "드레싱", "육수", "진미채", "오징어", "어묵", "콩튀", "계란과자"]):
        return "canned"
    return "fresh"


SUPPLEMENT_WORDS = ["영양제", "유산균", "프로바이오틱스", "비타민", "오메가", "콘드로이친", "MSM",
                    "루테인", "이노시톨", "바나바", "매스틱", "알파CD", "대마종자유", "맥스컷",
                    "홍삼", "당케어"]
BEAUTY_WORDS = ["크림", "토너", "클렌저", "클렌징", "트리트먼트", "앰플", "에센스", "팩트",
                "향수", "미스트", "세럼", "로션", "마스크팩", "네일"]
FASHION_WORDS = ["양말", "조끼", "맨투맨", "슬랙스", "목도리", "패딩", "운동화", "발열내의",
                 "벨트", "스니커즈", "티셔츠", "자켓", "가디건", "원피스", "후드"]


def classify(title, site_category):
    t = title
    if has(t, ["사탕", "과자", "약과", "초콜릿"]):
        return "food"
    if has(t, BABY_WORDS):
        return "baby"
    if has(t, SUPPLEMENT_WORDS) or has(t, BEAUTY_WORDS) or has(t, FASHION_WORDS):
        return "style"
    if has(t, FOOD_WORDS):
        return "food"
    if has(t, KITCHEN_WORDS) and site_category in ("생활용품", "가구/홈데코"):
        return "kitchen"
    if has(t, LIVING_WORDS) and site_category in ("뷰티", "패션의류잡화"):
        return "living"
    return CATEGORY_MAP.get(site_category, "living")


def norm(text):
    text = unicodedata.normalize("NFKC", text or "").lower()
    text = re.sub(r"[^0-9a-z가-힣]+", "", text)
    return text


def title_tokens(text):
    text = unicodedata.normalize("NFKC", text or "").lower()
    text = re.sub(r"[\[\]()/,·+~]", " ", text)
    return {tok for tok in re.split(r"\s+", text) if len(tok) >= 2}


def similar(a, b):
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return False
    overlap = len(ta & tb) / min(len(ta), len(tb))
    return overlap >= 0.7


def diff_pct(price, average):
    if not price or not average or average <= price:
        return 0.0
    return round((average - price) / average * 100, 1)


def price_history(item):
    hist = item.get("priceHistory") or {}
    average = hist.get("average")
    lowest = hist.get("lowest")
    highest = hist.get("highest")
    price = item.get("price")
    pct = hist.get("diffPct")
    if pct is None:
        pct = diff_pct(price, average)
    return {
        "averagePrice": average,
        "lowestPrice": lowest,
        "highestPrice": highest,
        "days": hist.get("days"),
        "changes": hist.get("changes"),
        "period": "30일",
        "source": "hotdeal.wiki",
        "diffPct": pct,
    }


def abs_image(url):
    if not url:
        return url
    if url.startswith("/"):
        return "https://hotdeal.wiki" + url
    return url


def wiki_to_deal(item, today):
    price = item["price"]
    original = item.get("originalPrice")
    hist = price_history(item)
    average = hist["averagePrice"]
    category = classify(item["title"], item.get("category"))
    deal = {
        "id": "wiki-%s-%s" % (item.get("mall", "").replace(" ", "") and
                              ("coupang" if item["mall"] == "쿠팡" else "toss"), item["productId"]),
        "category": category,
        "mall": item["mall"],
        "title": item["title"],
        "price": price,
        "priceText": "{:,}원".format(price),
        "priceHistory": hist,
        "source": "hotdeal.wiki",
        "checkedAt": item.get("checkedAt"),
        "url": item.get("buyUrl") or item.get("url"),
        "linkLabel": ("쿠팡에서 구매" if item["mall"] == "쿠팡" else "토스쇼핑에서 구매"),
        "linkType": "product",
        "rating": item.get("rating"),
        "reviewCount": item.get("reviewCount"),
        # 판매처 원본 이미지를 우선 쓰고, 없을 때만 hotdeal.wiki 미러 경로를 절대 URL로 바꾼다.
        "image": item.get("imgLarge") or abs_image(item.get("image")),
        "detailUrl": item.get("detailUrl"),
    }
    if category == "food":
        deal["subCategory"] = food_sub(item["title"])
    if original and original > price:
        deal["originalPrice"] = original
        deal["discountRate"] = round((original - price) / original * 100, 1)
        deal["was"] = "정가 {:,}원 → 특가 {:,}원".format(original, price)
    if hist["diffPct"]:
        deal["saving"] = "30일 평균 {:,}원보다 {:,}원({:.1f}%) 저렴".format(
            average, average - price, hist["diffPct"])
    ends = item.get("endsAtEpoch")
    if ends:
        deal["endsAt"] = dt.datetime.fromtimestamp(ends, KST).isoformat()
    ship = item.get("shipping")
    if ship:
        ship = re.sub(r"^순차배송\s*", "", ship)
        deal["shipping"] = ship[:120]
    tags = []
    if hist["diffPct"] >= 20:
        tags.append("평균 대비 -%d%%" % round(hist["diffPct"]))
    elif item.get("discountRate") and item["discountRate"] >= 40:
        tags.append("정가 대비 -%d%%" % round(item["discountRate"]))
    if item.get("rating") and item["reviewCount"] and item["reviewCount"] >= 10000:
        tags.append("리뷰 {:,}".format(item["reviewCount"]))
    deal["tag"] = " · ".join(tags) if tags else None
    return deal


def enrich_curated(deal):
    """직접 검증한 딜에 새 UI가 쓰는 필드를 채워 넣는다(원본 문자열은 그대로 둔다)."""
    out = dict(deal)
    out.pop("source", None) if out.get("source") == "curated" else None
    if out.get("category") == "fashion":
        out["category"] = "style"
    if out.get("category") == "living" and has(deal.get("title", ""), ["클렌징", "클렌저", "폼 2", "토너", "에센스", "앰플", "세럼"]):
        out["category"] = "style"
    hist = deal.get("priceHistory") or {}
    average = hist.get("averagePrice")
    price = deal.get("price")
    if average and price:
        pct = diff_pct(price, average)
        if pct:
            out["priceHistory"] = dict(hist, diffPct=pct)
    text = " ".join(str(deal.get(k, "")) for k in ("shipping", "was", "note", "saving"))
    m = re.search(r"(\d{1,2})/(\d{1,2})\s*(?:\([월화수목금토일]\))?\s*(?:\d{1,2}:\d{2}\s*)?~\s*(\d{1,2})/(\d{1,2})\s*(?:\([월화수목금토일]\))?\s*(\d{1,2}):(\d{2})", text)
    if m:
        year = int(str(deal.get("checkedOn") or "")[:4] or dt.datetime.now(KST).year)
        try:
            end = dt.datetime(year, int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6)), tzinfo=KST)
            out["endsAt"] = end.isoformat()
        except ValueError:
            pass
    else:
        m = re.search(r"(\d{2})/(\d{2})\s*(\d{1,2}):(\d{2})\s*(?:마감|종료)", text)
        if m:
            try:
                end = dt.datetime(dt.datetime.now(KST).year, int(m.group(1)), int(m.group(2)),
                                  int(m.group(3)), int(m.group(4)), tzinfo=KST)
                out["endsAt"] = end.isoformat()
            except ValueError:
                pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    with open(DEALS, encoding="utf-8") as fh:
        current = json.load(fh)
    curated = [enrich_curated(d) for d in current["deals"] if d.get("source") != "hotdeal.wiki"]
    print("직접 검증 딜 %d건 유지" % len(curated))

    with open(WIKI, encoding="utf-8") as fh:
        wiki = json.load(fh)

    today = dt.datetime.now(KST).date().isoformat()

    # 직전 실행 대비 가격이 올라 뺀 딜(until 까지 다시 넣지 않는다).
    blocked = {}
    if os.path.exists(BLOCK):
        try:
            with open(BLOCK, encoding="utf-8") as fh:
                for row in json.load(fh).get("items", []):
                    if not row.get("until") or row["until"] >= today:
                        blocked[row["id"]] = row.get("reason") or "가격 인상 제외"
        except (ValueError, KeyError):
            blocked = {}

    keep, dropped = [], []
    for item in wiki["items"]:
        title = item.get("title") or ""
        reason = None
        blocked_id = "wiki-%s-%s" % ("coupang" if item.get("mall") == "쿠팡" else "toss", item.get("productId"))
        ends = item.get("endsAtEpoch")
        if blocked_id in blocked:
            reason = blocked[blocked_id]
        elif ends and ends < time.time():
            reason = "특가 종료(%s)" % dt.datetime.fromtimestamp(ends, KST).strftime("%m/%d %H:%M")
        elif not (item.get("buyUrl") or item.get("url")):
            reason = "구매 링크 없음"
        elif item.get("category") in EXCLUDE_CATEGORY:
            reason = "카테고리 제외(%s)" % item.get("category")
        elif has(title, EXCLUDE_TITLE):
            reason = "품목 제외"
        else:
            hist = price_history(item)
            if not hist["averagePrice"]:
                reason = "가격 기록 없음"
            elif hist["diffPct"] <= 0:
                reason = "30일 평균가보다 비쌈(평균 {:,}원)".format(hist["averagePrice"])
            elif item.get("rating") is not None and item.get("rating") < 4.0:
                reason = "평점 낮음(%.1f)" % item["rating"]
        if reason:
            dropped.append({"title": title, "reason": reason})
        else:
            keep.append(item)

    # 직접 검증한 딜과 같은 상품은 hotdeal.wiki 쪽을 버린다.
    fresh = []
    for item in keep:
        if any(similar(item["title"], d["title"]) for d in curated):
            dropped.append({"title": item["title"], "reason": "직접 검증 딜과 중복"})
            continue
        fresh.append(item)

    deals = curated + [wiki_to_deal(item, today) for item in fresh]
    # 같은 id가 두 번 들어가지 않게
    seen, unique = set(), []
    for d in deals:
        if d["id"] in seen:
            continue
        seen.add(d["id"])
        unique.append(d)

    malls = []
    for d in unique:
        for name in [d.get("mall")] + [o.get("mall") for o in d.get("priceOffers", [])]:
            if name and name not in malls:
                malls.append(name)

    payload = {
        "schemaVersion": 5,
        "date": today,
        "updatedAt": dt.datetime.now(KST).replace(microsecond=0).isoformat(),
        "malls": malls,
        "sources": ["직접 검증", "hotdeal.wiki"],
        "wikiUpdatedAt": wiki.get("wikiUpdatedAt"),
        "deals": unique,
        "mallChecks": current.get("mallChecks", []),
        "checkedAt": current.get("checkedAt"),
        "removedDeals": current.get("removedDeals", []),
    }

    stats = {}
    for d in unique:
        stats[d["category"]] = stats.get(d["category"], 0) + 1
    print("합계 %d건 (hotdeal.wiki %d건 추가, 제외 %d건)" % (len(unique), len(fresh), len(dropped)))
    print("카테고리:", ", ".join("%s %d" % (k, v) for k, v in sorted(stats.items(), key=lambda x: -x[1])))
    by_mall = {}
    for d in unique:
        by_mall[d["mall"]] = by_mall.get(d["mall"], 0) + 1
    print("몰:", ", ".join("%s %d" % (k, v) for k, v in sorted(by_mall.items(), key=lambda x: -x[1])))

    if args.dry_run:
        assert_no_personal_info(payload)
        for row in dropped[:40]:
            print("  제외:", row["reason"], "|", row["title"][:50])
        return

    assert_no_personal_info(payload)

    with open(DEALS, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "scripts", "data", "excluded.json"), "w", encoding="utf-8") as fh:
        json.dump(dropped, fh, ensure_ascii=False, indent=1)
    print("저장:", DEALS)

    # index.html 내장 사본(fallback)도 같은 내용으로 맞춘다.
    html = open(INDEX, encoding="utf-8").read()
    pattern = re.compile(r'(<script id="fallback-deals" type="application/json">)(.*?)(</script>)', re.S)
    compact = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    if not pattern.search(html):
        print("! fallback-deals 블록을 찾지 못했습니다.")
        return
    html = pattern.sub(lambda m: m.group(1) + compact + m.group(3), html)
    open(INDEX, "w", encoding="utf-8").write(html)
    print("index.html fallback 갱신 (%.1f KB)" % (len(compact) / 1024))


if __name__ == "__main__":
    main()
