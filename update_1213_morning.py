#!/usr/bin/env python3
"""12/13 아침: 카카오 톡딜 종료·인상 6건 제외 + 신규 3건 추가 + mallChecks 갱신."""
import datetime as dt
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
TODAY = "2026-12-13"

# 12/13 07:44~07:51 상품 상세·옵션·쿠폰 API 재확인 결과: 톡딜 종료(AFTER_SALE)로 판매가가 되돌아간 6건
REMOVE = {
    "living-jalpoolriji-toilet-paper-60roll-kakao": (28700, 49900,
        "12/13 07:44 재확인: 톡딜 종료(AFTER_SALE) — 12/9 17:00~12/12 23:59 기간 만료, 현재 49,900원(카드가 28,700원)"),
    "living-jbetters-micro-toothbrush-16-kakao": (8900, 13900,
        "12/13 07:44 재확인: 톡딜 종료(진행 중인 톡딜 없음) — 현재 13,900원(카드가 8,900원)"),
    "food-frozen-bibigo-dumpling-10-kakao": (28900, 61900,
        "12/13 07:44 재확인: 톡딜 종료(AFTER_SALE) — 12/9 17:00~12/12 23:59 기간 만료, 현재 61,900원(카드가 28,900원)"),
    "food-fresh-beef-la-galbi-1kg-kakao": (24400, 59900,
        "12/13 07:44 재확인: 톡딜 종료(AFTER_SALE) — 12/12 23:59 기간 만료, 현재 59,900원(카드가 24,400원)"),
    "food-canned-yukjeupang-frank-70x20-kakao": (15900, 25900,
        "12/13 07:44 재확인: 톡딜 종료(AFTER_SALE) — 12/12 23:59 기간 만료, 현재 25,900원(카드가 15,900원)"),
    "food-canned-baekmyeongran-paji-400-kakao": (8900, 20500,
        "12/13 07:44 재확인: 톡딜 종료(AFTER_SALE) — 12/12 23:59 기간 만료, 현재 20,500원(카드가 8,900원)"),
}

NEW = [
    {
        "id": "food-frozen-chamdoggaebi-kkochi-eomuk-3-kakao",
        "category": "food",
        "subCategory": "frozen",
        "mall": "카카오 톡딜",
        "tag": "부산 꼬치어묵 30개+장국 6봉 11,900원 · 개당 397원 · 무료배송 · 12/15 23:59 마감",
        "title": "어묵장인 연육 78% 박경도 부산 꼬치어묵 10개입×3봉 + 장국 6봉 (포차 추억의 어묵)",
        "price": 11900,
        "priceText": "11,900원",
        "unit": "10개입×3봉 = 꼬치어묵 30개 + 장국 6봉 (개당 397원)",
        "was": "정가 16,900원 → 톡딜가 11,900원(30% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/13 07:47 확인: 판매중(ON_SALE) · 톡딜 12/12 17:00~12/15 23:59 · 옵션 '꼬치어묵10개입X3봉+장국6봉' 11,900원(재고 9,741) · 무료배송 · 리뷰 19,840건·만족도 98%",
            "쿠폰 12/13 07:47 기준: 톡채널 친구 전용 1,000원 쿠폰은 최소 구매 조건 미충족으로 결제가는 11,900원",
            "에누리 12/13 동일 구성(박경도 부산 꼬치어묵 10개입 3봉+장국 6봉) 최저 15,900원(부산해정식품 외) → 톡딜 11,900원이 4,000원(25.2%) 저렴",
            "같은 페이지 4봉+장국 8봉 구성은 14,900원(봉당 3,725원)",
        ],
        "saving": "에누리 동일 구성 최저 15,900원보다 4,000원(25.2%) 저렴",
        "shipping": "무료배송 · 톡딜 12/12 17:00 ~ 12/15 23:59",
        "note": "어육 함량 78% 부산 꼬치어묵 30개 + 장국 6봉 · 냉동 보관",
        "how_to": "옵션 '꼬치어묵 10개입×3봉+장국6봉' 선택 → 11,900원 무료배송 (12/15 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/chamdoggaebi/products/59337712",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "10개입×3봉+장국6봉 11,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(박경도 부산 꼬치어묵 10개입 3봉+장국 6봉)", "price": 15900,
             "condition": "부산해정식품 외 · 배송비 포함 · 동일 구성", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-15T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20220211153238_c963071d04c54f89a71bf72541eda2bd.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-mealkit-jjukkumi-bullasseu-300x4-kakao",
        "category": "food",
        "subCategory": "mealkit",
        "mall": "카카오 톡딜",
        "tag": "쭈꾸미 불라쓰 300g×4팩 21,800원 · 팩당 5,450원 · 무료배송 · 12/15 23:59 마감",
        "title": "쭈꾸미 불라쓰 300g 4팩 (총 1.2kg, 매콤 쭈꾸미 볶음 밀키트)",
        "price": 21800,
        "priceText": "21,800원",
        "unit": "300g×4팩 = 1.2kg (팩당 5,450원 · 100g당 1,817원)",
        "was": "정가 35,900원 → 톡딜가 21,900원, 플러스친구 100원 쿠폰 적용 시 21,800원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/13 07:47 확인: 판매중(ON_SALE) · 톡딜 12/12 17:00~12/15 23:59 · 옵션 '쭈꾸미 불라쓰 X 4팩' 21,900원(재고 9,382) · 무료배송",
            "쿠폰 12/13 07:47 기준: 스토어 플러스친구 추가할인 쿠폰 100원 적용 시 21,800원",
            "에누리 12/13 동일 규격(쭈꾸미 불라쓰 300g×4팩=1.2kg) 최저 26,300원 → 톡딜 21,800원이 4,500원(17.1%) 저렴",
            "같은 페이지 5팩 26,900원·6팩 31,900원 옵션도 있음",
            "주의: 리뷰 3건(만족도 100%)으로 적은 신상품",
        ],
        "saving": "에누리 동일 300g×4팩 최저 26,300원보다 4,500원(17.1%) 저렴",
        "shipping": "무료배송 · 톡딜 12/12 17:00 ~ 12/15 23:59",
        "note": "매콤 쭈꾸미 볶음 300g×4팩 · 냉동 보관 · 리뷰 3건으로 적음",
        "how_to": "옵션 '쭈꾸미 불라쓰 X 4팩' 선택 → 21,900원, 플러스친구 추가할인 쿠폰 받으면 21,800원 (12/15 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/yoloburo/products/823201034",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "300g×4팩 21,800원 (쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(쭈꾸미 불라쓰 300g×4팩)", "price": 26300,
             "condition": "1.2kg 구성 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-15T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261201160018_87a9b2abef7c416a9fc9c196153c30a2.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-fresh-buyeo-chestnut-2-5kg-kakao",
        "category": "food",
        "subCategory": "fresh",
        "mall": "카카오 톡딜",
        "tag": "부여 햇밤 특 2.5kg 12,800원 · 100g당 512원 · 무료배송 · 12/25 23:59 마감",
        "title": "농협 선별 부여 햇밤 특 2.5kg (무칼집)",
        "price": 12800,
        "priceText": "12,800원",
        "unit": "2.5kg (100g당 512원)",
        "was": "정가 16,900원 → 톡딜가 12,900원, 톡채널 친구 100원 쿠폰 적용 시 12,800원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/13 07:47 확인: 판매중(ON_SALE) · 톡딜 12/12 17:00~12/25 23:59 · 2.5kg 특 12,900원 · 무료배송 · 리뷰 741건·만족도 95%",
            "쿠폰 12/13 07:47 기준: 톡채널 친구 100원 할인 쿠폰 적용 시 12,800원",
            "에누리 12/13 부여 햇밤 (대) 2.5kg 최저 20,830원(신세계푸드)~22,600원 → 톡딜 12,800원이 8,030원(38.6%) 저렴",
            "발송일 지정 옵션(준비 후 순차 발송 / 12월 14~18일 발송) 중 선택",
        ],
        "saving": "에누리 동일 산지 2.5kg 최저 20,830원보다 8,030원(38.6%) 저렴",
        "shipping": "무료배송 · 톡딜 12/12 17:00 ~ 12/25 23:59",
        "note": "농협 선별 부여 햇밤 특(대과) 2.5kg · 무칼집",
        "how_to": "2.5kg 옵션과 발송일 선택 → 12,900원, 톡채널 친구 100원 쿠폰 적용 시 12,800원 (12/25 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/eatpisode/products/685415928",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "2.5kg 12,800원 (쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(부여 햇밤 대 2.5kg)", "price": 20830,
             "condition": "신세계푸드 · 배송비 포함 · 2.5kg", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-25T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261001152456_336b063b61704e3482052ce07b09ac65.png",
        "checkedOn": TODAY,
    },
]

RECHECK = {
    "food-fresh-dodram-samgyeop-1kg-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/16 23:59 유지 · '01. 1등급 생 칼집 삼겹살 구이용 1kg' 23,400원(재고 2,872) · 농축산물 쿠폰 적용 17,780원 유지",
    "baby-sanghamokjang-organic-cheese-80-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 4종 17g 80매 28,500원(재고 117~412) · 플친 100원 쿠폰 28,400원",
    "kitchen-glasswit-meal-prep-8p-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지 유지 · '01.8P 풀세트' 28,900원(재고 3,622) · 장바구니 5% 할인 27,360원",
    "food-mealkit-jangsoonfeel-yukgaejang-8-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지 유지 · 600g 8봉 22,900원(재고 15,763) · 5% 쿠폰 21,750원",
    "food-canned-sesame-oil-350x2-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 350g×2병 13,900원(재고 98,937) · 플친 100원 쿠폰 13,800원",
    "baby-brown-wipes-khaki-70x20-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 70매 10+10팩 39,800원(재고 9,092) · 톡딜위크 5% 쿠폰 37,810원",
    "food-mealkit-samihun-galbitang-7-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 700g 7팩 51,000원(재고 8,712) · 5% 쿠폰 48,350원",
    "food-mealkit-chuncheon-dakgalbi-4-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 750g 4팩 22,900원(재고 97,855) · 5% 쿠폰 21,660원",
    "food-mealkit-raymondkim-doganitang-8-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 500g 8팩 18,900원(재고 2,003) · 플친 500원 쿠폰 18,400원",
    "food-frozen-oban-hotdog-30-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 크런치15+찰15 26,900원(재고 6,134) · 쿠폰 적용 22,878~24,600원",
    "food-mealkit-tteokbokki-factory-5-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/13 23:59 마감(오늘까지) · 420g 5팩 12,900원(재고 54,261) · 600원 쿠폰 12,300원",
    "baby-bluna-wipes-70x10-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지 유지 · 70매 10팩 10,800원(재고 4,734) · 100원 쿠폰 10,700원",
    "food-mealkit-hadong-jaecheopguk-5-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지 유지 · 320g 5팩 16,900원(재고 97,005) · 쿠폰 없음",
    "food-drink-starbucks-dolce-capsule-5box-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지 유지 · 12P 3+2박스 39,900원(재고 1,051~1,479) · 5% 쿠폰 37,900원",
    "baby-lamaze-washable-caterpillar-kakao":
        "12/13 07:44 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지 유지 · 노랑(재고 8,076)·핑크(재고 275) 27,900원 · 5% 쿠폰 26,500원",
}

KAKAO_NOTE = (
    "12/13 07:44~07:51 상품 상세·옵션 재고·쿠폰 API로 기존 21건 전수 재확인 — 유지 15건, 톡딜 종료(AFTER_SALE)·가격 복귀 6건 제외"
    "(잘풀리는집 화장지 49,900 · 제이베럴즈 칫솔 13,900 · 비비고 만두 61,900 · 청귤육가 LA갈비 59,900 · 사조오양 육즙팡 25,900 · 밥도둑 백명란젓 20,500). "
    "오늘 23:59 마감: 꼬소명가 참기름·브라운 물티슈·사미헌 갈비탕·춘천 닭갈비·레이먼킴 도가니탕·떡볶이공장(6건). "
    "신규 3건: 박경도 부산 꼬치어묵 10개입×3봉+장국6봉 11,900(에누리 동일 구성 15,900 대비 25.2% 저렴) · "
    "쭈꾸미 불라쓰 300g×4팩 21,800(에누리 26,300 대비 17.1%) · 부여 햇밤 특 2.5kg 12,800(에누리 20,830 대비 38.6%). "
    "시세 대조 탈락: 피죤 섬유유연제 3.1L×4 15,800(에누리 14,700보다 비쌈) · 자연채움 오색칠콩두유 40팩 14,900(에누리 15,120, 1.5% 차) · "
    "깨끗한나라 순수 30m 60롤 28,900(에누리 29,420, 1.8% 차) · 서문시장 감자칼국수 4봉 9,900(에누리 9,810~11,250 최저보다 비쌈) · "
    "한돈 목살 500g 12,000(에누리 11,310보다 비쌈) · 베키아에누보 스프 12개 20,320(구성 5종 혼합으로 동일 규격 대조 불가) · "
    "리브맘 웜매트 18,800(사이즈 옵션 미표기로 대조 불가) · 한촌 설렁탕 8팩 21,660(에누리 동일 구성 최저가 미확인)."
)

WIKI_NOTE = (
    "12.13 07:13 업데이트분 210건(쿠팡·토스쇼핑)을 --refresh 전수 재수집해 30일 가격 기록까지 반영. "
    "30일 평균가보다 싼 상품만 채택(평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려). 반려동물·전처리 채소·도서·음반·여행은 제외."
)

COUPANG_NOTE = (
    "12/13 07:4x 쿠팡 상품 페이지 직접 접속 403(Access Denied) — 직전 확인가 유지. "
    "쿠팡 딜은 hotdeal.wiki 수집분(30일 최저·평균·최고가 포함)으로만 반영했다."
)


def main():
    with open(DEALS, encoding="utf-8") as fh:
        data = json.load(fh)

    kept = []
    for deal in data["deals"]:
        if deal["id"] in REMOVE:
            listed, current, reason = REMOVE[deal["id"]]
            data["removedDeals"].append({
                "id": deal["id"], "title": deal["title"], "mall": deal["mall"],
                "listedPrice": listed, "currentPrice": current, "reason": reason,
                "url": deal.get("url"), "checkedAt": NOW,
            })
            continue
        kept.append(deal)
    removed = len(data["deals"]) - len(kept)
    data["deals"] = kept

    added = 0
    ids = {d["id"] for d in data["deals"]}
    for deal in NEW:
        if deal["id"] not in ids:
            data["deals"].append(deal)
            added += 1

    for deal in data["deals"]:
        note = RECHECK.get(deal["id"])
        if note:
            deal.setdefault("refs", []).append(note)
            deal["checkedOn"] = TODAY

    for check in data["mallChecks"]:
        mall = check["mall"]
        if mall == "카카오 톡딜":
            check.update(status="특가 발견", checkedAt=NOW, note=KAKAO_NOTE)
        elif mall == "hotdeal.wiki":
            check.update(status="특가 발견", checkedAt=NOW, note=WIKI_NOTE)
        elif mall == "에누리":
            check.update(status="특가 발견", checkedAt=NOW,
                         note="12/13 07:5x~08:1x 신규 후보 11건·기존 딜 3건의 동일 규격 최저가를 에누리 검색 결과로 대조했다.")
        elif mall in ("쿠팡",):
            check.update(status="확인 실패", checkedAt=NOW, note=COUPANG_NOTE)
        elif mall in ("지마켓", "오늘의집", "무신사"):
            check.update(status="확인 실패", checkedAt=NOW,
                         note="12/13 07:4x %s 상품 페이지 직접 접속 차단(curl 403·봇 차단) — 직전 확인가 유지." % mall)

    with open(DEALS, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("제외 %d건 · 신규 %d건 · deals.json %d건" % (removed, added, len(data["deals"])))


if __name__ == "__main__":
    main()
