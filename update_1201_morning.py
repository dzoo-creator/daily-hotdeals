#!/usr/bin/env python3
"""2026-12-01 아침 실행: 만료된 직접 검증 딜 정리 + 신규 카카오 톡딜 2건 추가."""
import json
import datetime as dt

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0)
ISO = NOW.isoformat()

path = "deals.json"
with open(path, encoding="utf-8") as fh:
    data = json.load(fh)

by_id = {d["id"]: d for d in data["deals"]}

removals = [
    ("food-megadose-c-100-kakao",
     "12/01 07:47 재확인: 정가 35,000원으로 복귀(어제 톡딜 21,300원) · 버튼 '구매불가' — 11/30 16:59 톡딜 종료"),
    ("food-ottogibap-210-36-kakao",
     "12/01 07:50 재확인: 정가 50,900원으로 복귀(어제 톡딜 30,970원) · 버튼 '구매불가' — 11/30 16:59 톡딜 종료"),
    ("food-drink-narangsoda-345x24-kakao",
     "12/01 07:53 재확인: '톡딜할인이 종료되었어요' 안내 · 345ml 24입 정가 16,500원(어제 톡딜 11,160원) — 톡딜 종료"),
    ("food-mealkit-daegun-gukbap-630x6-kakao",
     "12/01 07:56 재확인: '톡딜할인이 종료되었어요' · 6팩 정가 66,000원(오늘까지 2,000원 쿠폰 → 64,000원, 어제 톡딜 24,650원) — 톡딜 종료"),
    ("food-rice-saechengmu-10kg-kakao",
     "12/01 08:01 재확인: 톡딜가 30,900원 · 최대혜택가 30,800원(상품쿠폰 100원만) — 어제 28,650원(초톡딜 7% 쿠폰 포함)보다 2,150원(7.5%) 인상. 초톡딜 쿠폰 종료로 가격 인상 딜 제외 규칙 적용"),
    ("food-drink-cocacola-900x6",
     "12/01 06:52 특가 마감(어제 등록한 12/1 06:52 종료 딜) — 마감 시각 경과로 제외"),
    ("baby-komemom-wipes-100x10",
     "12/01 06:52 특가 마감(어제 등록한 12/1 06:52 종료 딜) — 마감 시각 경과로 제외"),
]

removed_rows = []
for did, reason in removals:
    deal = by_id.pop(did, None)
    if not deal:
        continue
    removed_rows.append({
        "id": did,
        "title": deal.get("title"),
        "mall": deal.get("mall"),
        "listedPrice": deal.get("price"),
        "currentPrice": None,
        "reason": reason,
        "url": deal.get("url"),
        "checkedAt": ISO,
    })

new_deals = [
    {
        "id": "food-coffee-maxim-190t-kakao",
        "category": "food",
        "subCategory": "drink",
        "mall": "카카오 톡딜",
        "tag": "쎈딜 쿠폰+페이할인 · 스틱당 130원",
        "title": "맥심 커피믹스 190T 골라담기 (모카골드·화이트골드)",
        "price": 24719,
        "priceText": "24,719원",
        "unit": "스틱당 130원 (190T)",
        "was": "정가 32,200원 → 톡딜가 30,200원 → 할인쿠폰 3,620원 + 카카오페이 머니 즉시할인 1,861원 = 24,719원",
        "refs": [
            "카카오 스토어 상품페이지 12/01 08:16 확인: 정가 32,200원 · 톡딜가 모카골드 30,200원/화이트골드 30,000원 · 최대혜택가 24,719원(할인쿠폰 -3,620원 D-3 + 카카오페이 머니 즉시할인 -1,861원 선착순) · 무료배송(제주 3,000원·도서산간 6,000원) · 톡딜 기간 11/30 17:00~12/3 23:59 · 리뷰 18건 · 주문중 3,747건 · 식품 랭킹 1위",
            "에누리 가격비교 12/01 갱신: 동서식품 맥심 모카골드 마일드 커피믹스 스틱 190개입 최저가 24,590원(개입당 129원) + 배송비 3,900원 별도 · 배송비 포함 최저 27,160원(무료배송 몰)",
            "다나와 12/01 조회: 맥심 모카골드 마일드 커피믹스 스틱 190개입 최저 24,590원(584몰) · G마켓 쿠폰가 26,700원(무료배송)",
        ],
        "saving": "배송비 포함 시세 최저 27,160원(에누리 12/01)보다 2,441원(9%) 저렴 · 쿠폰만 적용해도 26,580원",
        "shipping": "무료배송(제주 3,000원·도서산간 6,000원 추가) · 평균 2일 이내 · 톡딜 11/30 17:00 ~ 12/3 23:59",
        "note": "모카골드/화이트골드 190T 중 선택 · 동서식품 쎈딜(카카오쇼핑페스타) 상품",
        "how_to": "상품페이지 '쿠폰 받기'로 할인쿠폰 3,620원(D-3)을 받아 26,580원, 카카오페이 머니로 결제하면 선착순 즉시할인 1,861원이 더 붙어 24,719원.",
        "coupon_links": [],
        "url": "https://store.kakao.com/dongsuhmall/products/523115802",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "톡딜 + 할인쿠폰 3,620원 + 카카오페이 머니 즉시할인",
        "priceOffers": [
            {"mall": "에누리 최저(배송비 포함)", "price": 27160, "condition": "맥심 모카골드 190개입, 배송비 포함 최저가", "checkedOn": "2026-12-01"},
            {"mall": "다나와", "price": 24590, "condition": "190개입 최저가(배송비 3,900원 별도)", "checkedOn": "2026-12-01"},
            {"mall": "G마켓", "price": 26700, "condition": "쿠폰가·무료배송", "checkedOn": "2026-12-01"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-03T23:59:00+09:00",
    },
    {
        "id": "food-porkbelly-handong-1kg-kakao",
        "category": "food",
        "subCategory": "fresh",
        "mall": "카카오 톡딜",
        "tag": "농축산물 지원 2중 -24% · 100g당 1,733원",
        "title": "한돈 냉장 삼겹살 1kg (구이용·수육용)",
        "price": 17330,
        "priceText": "17,330원",
        "unit": "100g당 1,733원 (1kg)",
        "was": "정가 46,000원 → 톡딜가 22,900원 → 상품쿠폰 100원 + 농축산물 5%(1,140원) + 농축산물 할인지원 20%(4,330원) = 17,330원",
        "refs": [
            "카카오 스토어 상품페이지 12/01 08:20 확인: 원산지 국내산 · 정가 46,000원 · 톡딜가 22,900원 · 최대혜택가 17,330원(상품 할인쿠폰 -100원 + 농축산물 카카오쿠폰 5% -1,140원 + 농축산물 할인지원 20% -4,330원, 모두 잔액형) · 무료배송(제주 5,000원) · 톡딜 11/30 17:00~12/3 23:59 · 주문중 400건 · 리뷰 8건",
            "같은 상품 다른 부위: 목살 1kg 19,900원 · 앞다리살 1kg 17,900원(각각 같은 쿠폰 적용)",
            "로우차트(쿠팡 가격 추적) 11/21 기준: 한돈 삼겹살 구이용(냉장) 1kg 현재 18,600원 · 최근 3주 평균 20,695원 · 역대 최저 13,350원 · 역대 최고 27,900원",
            "다나와 12/01 조회: 도드람한돈 냉장 삼겹살 구이용 500g 최저 10,520원(42몰, 1kg 환산 21,040원) · 으뜸한돈 500g 13,210원 · 딜바고 기록 11번가 한돈 냉장 삼겹살 1kg 14,370원(최근 3개월 주별 최저 수준)",
        ],
        "saving": "쿠팡 3주 평균 20,695원(로우차트 11/21)보다 3,365원(16%) 저렴 · 다나와 도드람 1kg 환산 21,040원보다 3,710원 저렴. 11번가 1kg 14,370원 핫딜 기록보다는 비쌈",
        "shipping": "무료배송(제주 5,000원·도서산간 5,000원 추가) · 평균 2일 이내 · 톡딜 11/30 17:00 ~ 12/3 23:59",
        "note": "국내산 한돈 냉장 삼겹살 1kg · 구이용/수육용 선택 · 농림축산식품부 농축산물 할인지원(20%) 적용 상품",
        "how_to": "상품페이지 '쿠폰 받기' → 상품 할인쿠폰 100원 + 농축산물 카카오쿠폰 5%(1,140원) + 농축산물 할인지원 20%(4,330원)까지 적용되면 17,330원. 할인지원은 선착순 잔액 소진 시 끝나며, 소진되면 21,660원.",
        "coupon_links": [],
        "url": "https://store.kakao.com/1004food/products/752026478",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "톡딜 + 상품쿠폰 + 농축산물 5% + 농축산물 할인지원 20%",
        "priceOffers": [
            {"mall": "쿠팡", "price": 18600, "condition": "한돈 삼겹살 구이용 냉장 1kg (로우차트 11/21, 3주 평균 20,695원)", "checkedOn": "2026-11-21"},
            {"mall": "다나와(도드람 500g×2)", "price": 21040, "condition": "도드람한돈 냉장 삼겹살 500g 10,520원 1kg 환산", "checkedOn": "2026-12-01"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-03T23:59:00+09:00",
    },
]

existing_ids = set(by_id)
for deal in new_deals:
    if deal["id"] not in existing_ids:
        by_id[deal["id"]] = deal

# 기존 딜 순서 유지 + 신규는 앞쪽에
ordered = [d for d in data["deals"] if d["id"] in by_id]
ordered = new_deals + ordered
data["deals"] = ordered

data["removedDeals"] = removed_rows + data.get("removedDeals", [])
data["updatedAt"] = ISO

wiki = json.load(open("scripts/data/wiki-deals.json", encoding="utf-8"))
data["wikiUpdatedAt"] = wiki.get("wikiUpdatedAt")

checks = {c["mall"]: c for c in data["mallChecks"]}
checks["hotdeal.wiki"] = {
    "mall": "hotdeal.wiki",
    "status": "특가 발견",
    "checkedAt": ISO,
    "note": ("12.01 07:13 업데이트분 220건을 --refresh로 새로 받아 상세(30일 가격 기록)까지 수집. "
             "30일 평균가보다 싼 113건을 웹앱에 반영하고 107건은 제외(평균가보다 비쌈·특가 종료·품목 제외). "
             "07:40 첫 수집은 전날 캐시(today.html)를 읽어 202건이 모두 '특가 종료'로 탈락했으므로 캐시를 무시하고 다시 받았다."),
}
checks["카카오 톡딜"] = {
    "mall": "카카오 톡딜",
    "status": "특가 발견",
    "checkedAt": ISO,
    "note": ("상품페이지 직접 확인 — 11/30 16:59 마감 예정이던 4건(메가도스C·오뚜기밥·나랑드사이다·대건명가 국밥)은 모두 톡딜 종료(정가 복귀·구매불가 안내)로 제외, "
             "해남 새청무 10kg은 초톡딜 쿠폰 종료로 28,650→30,800원 인상돼 제외. 으뜸한돈 목살 1kg 16,010원은 그대로 판매 중(12/2 23:59까지). "
             "신규 2건 추가: 맥심 커피믹스 190T 24,719원(배송비 포함 시세 최저 27,160원 대비 -9%), 한돈 냉장 삼겹살 1kg 17,330원(쿠팡 3주 평균 20,695원 대비 -16%). "
             "카누 네스프레소 50캡슐 19,902원(398원/캡슐)은 역대 핫딜 369원/캡슐보다 비싸 보류, 도브 바디워시 1L×3 16,920원은 G마켓 16,210원·에누리 배송비 포함 17,260원과 비슷해 제외."),
}
checks["쿠팡"] = {
    "mall": "쿠팡",
    "status": "특가 발견",
    "checkedAt": ISO,
    "note": ("골드박스 주소가 프로모션 페이지(pages.coupang.com/p/121237)로 넘어가 상품 목록이 이미지 슬라이드로만 렌더링돼 직접 목록 확인은 불가. "
             "오늘 쿠팡 특가는 hotdeal.wiki 수집분(쿠팡 57건, 30일 가격 기록 포함)으로 확인·반영. "
             "어제 등록한 코카콜라 900ml×6·코멧 아기물티슈 100매×10은 12/1 06:52 마감으로 제외."),
}
data["mallChecks"] = list(checks.values())
data["checkedAt"] = ISO

with open(path, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

print("직접 검증 딜:", len(data["deals"]), "· 제외:", len(removed_rows), "· removedDeals 누적:", len(data["removedDeals"]))
