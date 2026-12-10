#!/usr/bin/env python3
"""12/10 점심: 카카오 톡딜 신규 검증 3건 추가 + mallChecks 갱신."""
import datetime as dt
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
TODAY = "2026-12-10"

NEW = [
    {
        "id": "food-mealkit-jangsoonfeel-yukgaejang-8-kakao",
        "category": "food",
        "subCategory": "mealkit",
        "mall": "카카오 톡딜",
        "tag": "가마솥 육개장 600g×8봉 22,900원 · 봉당 2,863원 · 무료배송 · 12/14 16:59 마감",
        "title": "장순필 가마솥 육개장(육개탕) 600g 8봉 (순대탕·부대찌개 등 모음전)",
        "price": 22900,
        "priceText": "22,900원",
        "unit": "600g×8봉 = 4.8kg (봉당 2,863원 · 100g당 477원)",
        "was": "정가 30,900원 → 톡딜가 22,900원(26% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/14 16:59 · 옵션 '가마솥 600g 육개장 8봉' 22,900원(재고 17,755) · 무료배송(제주 3,000원) · 평균 2일 · 리뷰 26,137건·만족도 98%",
            "같은 페이지 다른 옵션: 순대탕 700g 2봉 9,900원 · 부대찌개 500g 2봉+라면 2봉 17,900원 · 추어탕 2봉+육개장 3봉 17,900원 · 떡갈비 2봉 12,900원",
            "에누리 12/10 동일 상품 시세: 장순필 가마솥 육개장 600g 5개 최저 18,440원(65몰·100g당 615원) → 봉당 3,688원, 8봉 환산 29,504원. 톡딜 8봉 22,900원은 6,604원(22.4%) 저렴(봉당 2,863원)",
            "톡딜위크 5% 장바구니 쿠폰(5만원 이상·최대 5,000원) 적용 시 21,750원",
        ],
        "saving": "에누리 동일 상품 8봉 환산 29,504원(봉당 3,688원)보다 6,604원(22.4%) 저렴",
        "shipping": "무료배송 · 평균 2일 · 톡딜 12/9 17:00 ~ 12/14 16:59 · 제주 3,000원 추가",
        "note": "가마솥 육개장 600g 8봉 · 국내산 소고기·채소 · 실온 보관",
        "how_to": "옵션 '가마솥 600g 육개장 8봉' 선택 → 22,900원 무료배송. 5만원 이상 함께 담으면 톡딜위크 5% 쿠폰(최대 5,000원)까지 적용돼 21,750원 (12/14 16:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/soonfeel/products/75744620",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "육개장 600g×8봉 22,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(장순필 가마솥 육개장 600g 5개)", "price": 29504,
             "condition": "8봉 환산(봉당 3,688원) · 배송비 포함", "checkedOn": TODAY},
            {"mall": "에누리(장순필 가마솥 육개탕 5봉)", "price": 24090,
             "condition": "봉당 4,818원 · 5봉 구성", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T16:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260804153411_4445ebb040434ee784341af6a40fdc0d.png",
        "checkedOn": TODAY,
    },
    {
        "id": "food-frozen-bibigo-dumpling-10-kakao",
        "category": "food",
        "subCategory": "frozen",
        "mall": "카카오 톡딜",
        "tag": "비비고 만두 10봉 기획 29,900원 → 쿠폰 28,900원 · 봉당 2,890원 · 무료배송 · 12/12 23:59 마감",
        "title": "비비고 만두 10봉 기획세트 (왕교자 315g·김치왕교자·찐만두 등 8종 중 택1)",
        "price": 28900,
        "priceText": "28,900원",
        "unit": "315g×10봉 = 3.15kg (봉당 2,890원 · 100g당 917원)",
        "was": "정가 61,900원 → 톡딜가 29,900원, CJ 톡채널친구 1,000원 쿠폰 적용 시 28,900원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 1~3·5~8 모두 29,900원(재고 3,460~3,994) · 무료배송(제주 6,000원) · 평균 3일 · 리뷰 3,664건·만족도 99%",
            "옵션 구성: ①왕교자·김치왕교자+찐만두 3종 각 2봉(총 10봉) ②왕교자 3+김치왕교자 3+청양고기 2+진한김치 2 ③왕교자·닭가슴살 10봉 ④찐만두 6종 12개 28,900원 ⑤왕교자 315g 5+김치왕교자 315g 5 34,900원",
            "쿠폰 12/10 12:2x 기준: CJ제일제당 톡채널친구 쿠폰 1,000원(2만원 이상) → 28,900원 · 톡딜위크 5% 장바구니 쿠폰(5만원 이상)까지 겹치면 카카오 표시 최대혜택가 25,528원",
            "에누리 12/10 동일 규격 시세: 비비고 왕교자 315g 10개 최저 34,490원(49몰·봉당 3,449원) → 톡딜 10봉 28,900원은 5,590원(16.2%) 저렴(봉당 2,890원)",
        ],
        "saving": "에누리 동일 규격 10봉 34,490원(봉당 3,449원)보다 5,590원(16.2%) 저렴",
        "shipping": "무료배송 · 평균 3일 · 톡딜 12/9 17:00 ~ 12/12 23:59 · 제주 6,000원 추가",
        "note": "왕교자 315g 기준 10봉 · 냉동 · 8가지 구성 중 택1",
        "how_to": "원하는 구성(예: ①왕교자·김치+찐만두 각 2봉) 선택 → 29,900원, 'CJ제일제당 톡채널친구 쿠폰' 1,000원 받아 적용 시 28,900원 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/cheiljedang/products/218641145",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "315g 10봉 28,900원 (1,000원 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(비비고 왕교자 315g 10개)", "price": 34490,
             "condition": "봉당 3,449원 · 배송비 포함", "checkedOn": TODAY},
            {"mall": "에누리(비비고 김치왕교자 315g 10개)", "price": 35910,
             "condition": "봉당 3,591원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261030165245_ddf5212d9dc54165a37d3412afd01c84.png",
        "checkedOn": TODAY,
    },
    {
        "id": "food-fresh-beef-la-galbi-1kg-kakao",
        "category": "food",
        "subCategory": "fresh",
        "mall": "카카오 톡딜",
        "tag": "양념 소 LA갈비 1kg(500g×2팩) 24,400원(쿠폰) · 100g당 2,440원 · 무료배송 · 12/12 23:59 마감",
        "title": "청귤육가 청귤숙성 양념 LA갈비 500g×2팩 (1kg, 6·7·8번 꽃갈비 12mm)",
        "price": 24400,
        "priceText": "24,400원",
        "unit": "500g×2팩 = 1kg (100g당 2,440원 · 톡딜가 24,900원은 100g당 2,490원)",
        "was": "정가 59,900원 → 톡딜가 24,900원, 500원 쿠폰 적용 시 24,400원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 '양념LA갈비 500g 2팩(1kg)' 24,900원(재고 16,574) · 무료배송(제주 5,000원) · 평균 2일 · 리뷰 5,475건·만족도 92%",
            "같은 페이지 다른 옵션: 500g 3팩 37,900원 · 4팩 49,900원 · 6팩 70,900원",
            "쿠폰 12/10 12:2x 기준: 1209 라갈비 500원 쿠폰(12/12 23:59까지) 적용 시 24,400원 · 상시 200원·100원 쿠폰 중복 시 카카오 표시 최대혜택가 23,180원",
            "에누리 12/10 소 양념 LA갈비 1kg 시세: 참하누리 LA양념갈비 1kg 최저 33,750원(2몰) · 이티엘비 채선당 블랙앵거스 양념LA갈비 1kg 38,690원(10몰) → 톡딜 24,400원은 참하누리 대비 9,350원(27.7%) 저렴",
        ],
        "saving": "동일 규격 소 양념 LA갈비 1kg 시세 33,750원(참하누리)보다 9,350원(27.7%) 저렴",
        "shipping": "무료배송 · 평균 2일 · 톡딜 12/9 17:00 ~ 12/12 23:59 · 제주 5,000원 추가",
        "note": "냉동 양념육 · 12mm 두께 · 6·7·8번 꽃갈비 사용 · 500g 2팩",
        "how_to": "옵션 '양념LA갈비 500g 2팩(1kg)' 선택 → 24,900원, '1209 라갈비 500' 쿠폰 받아 적용 시 24,400원 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/bongyi/products/197841960",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "500g×2팩 1kg 24,400원 (500원 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(참하누리 LA양념갈비 1kg)", "price": 33750,
             "condition": "소 양념 LA갈비 1kg · 배송비 포함", "checkedOn": TODAY},
            {"mall": "에누리(채선당 블랙앵거스 양념LA갈비 1kg)", "price": 38690,
             "condition": "꽃갈비 1kg · 10몰 최저", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260403134456_37edfd0cdd6e489799f7ca373d827b01.jpg",
        "checkedOn": TODAY,
    },
]

KAKAO_NOTE = (
    "12/10 12:2x 상품 상세·옵션·쿠폰 API로 전수 재확인. "
    "① 기존 6건 모두 판매중·가격 변동 없음: 제이베럴즈 칫솔 16개 8,900원(재고 196) · 잘풀리는집 60롤 28,700원(2,038) · "
    "도드람 칼집 삼겹살 1kg 쿠폰가 17,780원(1,874) · 상하목장 치즈 80매 28,500원(481~1,037) · 글라스윗 8P 28,900원(3,636, ~12/14 16:59) · "
    "순샘 주방세제 1.6L×4 11,900원(~12/11 23:59). "
    "② 종료·품절·인상으로 뺄 항목 없음(removedDeals 추가 0건). "
    "③ 신규 3건 추가: 장순필 가마솥 육개장 600g×8봉 22,900원(에누리 8봉 환산 29,504원 대비 22.4% 저렴) · "
    "비비고 만두 315g 10봉 28,900원(에누리 10개 34,490원 대비 16.2% 저렴) · 청귤육가 양념 LA갈비 1kg 24,400원(에누리 소 양념갈비 1kg 33,750원 대비 27.7% 저렴). "
    "④ 시세 대조 탈락: 유정란 40구 20,900원(에누리 난각1번 방사 유정란 40구 20,260원보다 640원 비쌈) · "
    "수비드 통족발 1.2kg 13,900원(에누리 1.2kg 14,310원 대비 2.9% 차이) · 베베숲 위드그린 70매 20팩 29,990원(에누리 동일 29,990원과 동일·구성 대조 불확실) · "
    "베키아에누보 치아바타 샌드위치 9개입 27,900원(에누리 20개 39,660원과 구성 대조 불가) · 다우니 섬유유연제 1L×5 28,700원(에누리 1L×5 28,360~30,000원과 비슷) · "
    "스파클 생수 100병·CJ 햇반·크리넥스 24롤 2팩(아침 탈락 유지)."
)

WIKI_NOTE = (
    "12.10 12:12 업데이트분 193건(쿠팡·토스쇼핑)을 --refresh --with-details로 전수 재수집해 30일 가격 기록까지 반영. "
    "30일 평균가보다 싼 항목만 채택(평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려). 반려동물·전처리 채소·도서·음반·여행은 제외."
)


def main():
    with open(DEALS, encoding="utf-8") as fh:
        data = json.load(fh)
    ids = {d["id"] for d in data["deals"]}
    added = 0
    for deal in NEW:
        if deal["id"] in ids:
            continue
        data["deals"].append(deal)
        added += 1
    print("신규 추가 %d건" % added)

    for check in data["mallChecks"]:
        if check["mall"] == "카카오 톡딜":
            check["status"] = "특가 발견"
            check["checkedAt"] = NOW
            check["note"] = KAKAO_NOTE.replace("12:2x", NOW[11:16])
        elif check["mall"] == "hotdeal.wiki":
            check["status"] = "특가 발견"
            check["checkedAt"] = NOW
            check["note"] = WIKI_NOTE

    text = json.dumps(data, ensure_ascii=False, indent=1).replace("12:2x", NOW[11:16])
    with open(DEALS, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("deals.json 갱신:", len(data["deals"]), "건")


if __name__ == "__main__":
    main()
