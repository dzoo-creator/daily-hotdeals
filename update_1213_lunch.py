#!/usr/bin/env python3
"""12/13 점심: 카카오 톡딜 기존 18건 재확인 기록 + 신규 4건 추가 + mallChecks 갱신."""
import datetime as dt
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
RECHECK = os.path.join(ROOT, "scripts", "data", "kakao-recheck-1213-lunch.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
TODAY = "2026-12-13"

NEW = [
    {
        "id": "living-body-shop-white-musk-shower-gel-400-2-kakao",
        "category": "living",
        "mall": "카카오 톡딜",
        "tag": "화이트 머스크 샤워젤 400ml 1+1 31,000원 · 개당 15,500원 · 무료배송 · 12/14 16:59 마감",
        "title": "더바디샵 화이트 머스크 샤워젤 400ml 1+1 (샤워볼 증정)",
        "price": 31000,
        "priceText": "31,000원",
        "unit": "400ml×2개 (개당 15,500원 · 100ml당 3,875원)",
        "was": "정가 62,000원 → 톡딜가 31,000원(50% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/13 12:19 확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/14 16:59 · 옵션 '[1+1]화이트머스크샤워젤400ML(+샤워볼)' 31,000원(재고 243) · 무료배송 · 리뷰 422건·긍정 98%",
            "에누리 12/13 동일 규격(화이트 머스크 샤워젤 400ml 2개) 카탈로그 49,600원 → 1+1 31,000원이 18,600원(37.5%) 저렴",
            "에누리 12/13 400ml 1개 카탈로그 29,440~31,000원(백화점 3개 기획 58,900원=개당 19,633원) 기준으로도 개당 15,500원이 가장 낮음",
        ],
        "saving": "에누리 화이트 머스크 샤워젤 400ml 2개 49,600원보다 18,600원(37.5%) 저렴",
        "shipping": "무료배송 · 톡딜 12/10 17:00 ~ 12/14 16:59",
        "note": "400ml 2개 + 샤워볼 증정 · 옵션별 재고 40~290개로 적은 편",
        "how_to": "옵션 '[1+1]화이트머스크샤워젤400ML(+샤워볼)' 선택 → 31,000원 무료배송 (12/14 16:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/thebodyshop/products/13479396",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "400ml×2개 31,000원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 카탈로그(더바디샵 화이트 머스크 샤워젤 400ml 2개)", "price": 49600,
             "condition": "동일 규격 2개 · 배송비 포함", "checkedOn": TODAY},
            {"mall": "에누리 카탈로그(더바디샵 화이트 머스크 샤워젤 400ml 1개)", "price": 29440,
             "condition": "1개 기준 · 2개 환산 58,880원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T16:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261201171324_17efd3643a9d4b0cab845de4693fcccc.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "living-franklin-kitchen-detergent-2plus1-kakao",
        "category": "living",
        "mall": "카카오 톡딜",
        "tag": "프랭클린 주방세제 2+1 18,900원 · 500ml×2+리필 450ml · 100ml당 1,303원 · 12/13 23:59 마감",
        "title": "프랭클린 주방세제 500ml 2개 + 리필 450ml (무향 비건 주방세제)",
        "price": 18900,
        "priceText": "18,900원",
        "unit": "500ml×2병 + 450ml 리필 1개 = 1,450ml (100ml당 1,303원)",
        "was": "정가 30,000원 → 톡딜가 18,900원(37% 할인) · 낱개 옵션 500ml 1개 9,500원",
        "refs": [
            "카카오 상품 상세·옵션 API 12/13 12:19 확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 · 옵션 '[2+1]주방세제 2개+리필 1개' 18,900원(재고 7,960) · 옵션 '주방세제 1개'(500ml) 9,500원(재고 9,851) · 무료배송(제주 3,000원) · 리뷰 21건·긍정 100%",
            "에누리 12/13 프랭클린 주방세제 500ml 카탈로그 14,280원 · 리필 450ml 3개 19,100원(개당 6,367원) → 2병+리필 환산 34,927원 대비 16,027원(45.9%) 저렴",
            "에누리 12/13 500ml 1개 기준으로도 낱개 옵션 9,500원이 14,280원보다 4,780원(33.5%) 저렴",
        ],
        "saving": "에누리 동일 용량 환산 34,927원보다 16,027원(45.9%) 저렴",
        "shipping": "무료배송 · 톡딜 12/10 17:00 ~ 12/13 23:59 (오늘 마감)",
        "note": "무향 비건 주방세제 · 500ml 2병 + 450ml 리필 · 리뷰 21건으로 적음",
        "how_to": "옵션 '[2+1]주방세제 2개+리필 1개' 선택 → 18,900원 무료배송, 500ml 1개만 필요하면 '주방세제 1개' 9,500원 (12/13 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/frankliin/products/801171260",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "500ml×2 + 리필 450ml 18,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 카탈로그(프랭클린 주방세제 500ml 1개)", "price": 14280,
             "condition": "1개 기준 · 2병+리필 환산 34,927원", "checkedOn": TODAY},
            {"mall": "에누리(프랭클린 주방세제 리필 450ml 3개)", "price": 19100,
             "condition": "3개 구성 · 개당 6,367원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-13T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261103174355_e9cf348685f14850b991644972c29f4b.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-mealkit-hanchon-seolleongtang-8-kakao",
        "category": "food",
        "subCategory": "mealkit",
        "mall": "카카오 톡딜",
        "tag": "한촌 설렁탕 500g 8팩 22,900원 · 팩당 2,862원 · 무료배송 · 12/15 23:59 마감",
        "title": "한촌 설렁탕집 설렁탕 500g 8팩 (상온 보관 국·탕)",
        "price": 22900,
        "priceText": "22,900원",
        "unit": "500g×8팩 = 4kg (팩당 2,862원)",
        "was": "정가 54,900원 → 톡딜가 22,900원(58% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/13 12:19 확인: 판매중(ON_SALE) · 톡딜 12/12 17:00~12/15 23:59 · 옵션 '설렁탕 8팩' 22,900원(재고 9,534) · 무료배송(제주 4,000원) · 리뷰 1,276건·긍정 97%",
            "에누리 12/13 한촌 설렁탕 500g 8팩 최저 53,100원(개별몰) → 22,900원이 30,200원(56.9%) 저렴",
            "에누리 12/13 요리하다(이마트) 한촌 진한 설렁탕 500g 20개 69,870원(개당 3,494원) → 한촌 상온 500g 동종 최저 유통가보다 팩당 632원(18.1%) 저렴",
            "쿠폰 12/13 12:19 기준: 스토어 톡채널 플러스친구 쿠폰 + 톡딜위크 5% 장바구니 쿠폰 적용 시 최대혜택가 21,660원(팩당 2,708원)",
        ],
        "saving": "에누리 동일 8팩 최저 53,100원보다 30,200원(56.9%) 저렴",
        "shipping": "무료배송(제주 4,000원) · 톡딜 12/12 17:00 ~ 12/15 23:59",
        "note": "500g 8팩 상온 보관 · 설렁탕 외 곰탕·육개장 등 혼합 8팩 옵션도 있음",
        "how_to": "옵션 '설렁탕 8팩' 선택 → 22,900원, 플친쿠폰+5% 장바구니 쿠폰 적용 시 21,660원 (12/15 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/hanchon1982/products/243465904",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "500g×8팩 22,900원 (무료배송 · 쿠폰 적용 시 21,660원)",
        "priceOffers": [
            {"mall": "에누리(한촌 설렁탕 500g 8팩)", "price": 53100,
             "condition": "동일 8팩 구성 · 배송비 포함", "checkedOn": TODAY},
            {"mall": "에누리(요리하다 한촌 진한 설렁탕 500g 20개)", "price": 69870,
             "condition": "20팩 구성 · 개당 3,494원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-15T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261127175449_534aee8508ac4163b788705ec5db0ebb.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-canned-nuldam-ddongcarong-16-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "널담 뚱카롱 16구 19,380원(15% 쿠폰) · 구당 1,211원 · 무료배송 · 12/13 23:59 마감",
        "title": "널담 4.5cm 고식이섬유 뚱카롱 사랑 8구 + 감동 8구 (총 16구)",
        "price": 19380,
        "priceText": "19,380원",
        "unit": "8구×2박스 = 16구 (구당 1,211원)",
        "was": "정가 39,800원 → 톡딜가 22,800원, 카쇼라 15% 장바구니 쿠폰 3,420원 적용 시 19,380원",
        "refs": [
            "카카오 상품 상세·옵션 API 12/13 12:19 확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 · 옵션 '뚱카롱 사랑 8구+감동 8구 SET' 22,800원(재고 9,363) · 무료배송(제주 4,000원) · 리뷰 9,294건·긍정 94%",
            "쿠폰 12/13 12:19 기준: '카쇼라 15% 장바구니 쿠폰' 3,420원(12/13 23:59까지) → 19,380원",
            "에누리 12/13 동일 구성(뚱카롱 8종 16구 사랑+감동) 카탈로그 21,150원 → 쿠폰 적용가 19,380원이 1,770원(8.4%) 저렴",
            "에누리 12/13 개별몰 동일 세트 24,900원(조인앤조인) 기준으로는 5,520원(22.2%) 저렴",
        ],
        "saving": "에누리 카탈로그 동일 16구 21,150원보다 쿠폰 적용가 19,380원이 1,770원(8.4%) 저렴",
        "shipping": "무료배송(제주 4,000원) · 톡딜 12/10 17:00 ~ 12/13 23:59 (오늘 마감)",
        "note": "4.5cm 고식이섬유 마카롱 · 사랑 8구 + 감동 8구 · 쿠폰 없이 사면 22,800원",
        "how_to": "옵션 '뚱카롱 사랑 8구+감동 8구 SET' 선택 → 22,800원, 카쇼라 15% 장바구니 쿠폰 받아 적용하면 19,380원 (12/13 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/nuldam/products/63422823",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "16구 19,380원 (카쇼라 15% 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 카탈로그(널담 뚱카롱 16구 사랑+감동)", "price": 21150,
             "condition": "동일 구성 16구 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-13T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261207115838_48198370e8634e198334302e97207101.png",
        "checkedOn": TODAY,
    },
]

with open(DEALS, encoding="utf-8") as fh:
    data = json.load(fh)

# 1) 기존 카카오 톡딜 딜 재확인 기록 추가
with open(RECHECK, encoding="utf-8") as fh:
    recheck = {r["id"]: r for r in json.load(fh)}
patched = 0
for deal in data["deals"]:
    r = recheck.get(deal["id"])
    if not r or r.get("status") != "ON_SALE":
        continue
    to = str(r.get("talkTo") or "")
    end = "12/%d %s:%s" % (int(to[4:6]), to[6:8], to[8:10]) if len(to) >= 10 else "-"
    line = "12/13 12:2x 재확인: 판매중(ON_SALE) · 톡딜 %s까지 유효 · 톡딜가 %s · 최대혜택가 %s" % (
        end, "{:,}".format(r.get("talkDiscount") or 0), "{:,}".format(r.get("maxTotal") or 0))
    refs = deal.setdefault("refs", [])
    if not any(x.startswith("12/13 12:2x 재확인") for x in refs):
        refs.append(line)
        patched += 1

# 2) 신규 딜 추가
existing = {d["id"] for d in data["deals"]}
added = 0
for deal in NEW:
    if deal["id"] not in existing:
        data["deals"].append(deal)
        added += 1

# 3) mallChecks 갱신
checks = [c for c in data.get("mallChecks", []) if c.get("mall") not in ("hotdeal.wiki", "카카오 톡딜")]
checks.insert(0, {
    "mall": "hotdeal.wiki",
    "status": "특가 발견",
    "checkedAt": NOW,
    "note": "12.13 12:13 업데이트분 201건(쿠팡·토스쇼핑)을 --refresh 로 전수 재수집해 30일 가격 기록까지 반영. 30일 평균가보다 싼 상품만 채택하고 평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려(반려동물·전처리 채소·도서·음반·여행 제외).",
})
checks.insert(1, {
    "mall": "카카오 톡딜",
    "status": "특가 발견",
    "checkedAt": NOW,
    "note": ("12/13 12:17~12:19 상품 상세·옵션 재고·쿠폰·최대할인 API로 기존 18건 전수 재확인 — 전건 판매중(ON_SALE)으로 가격 인상·품절·톡딜 종료 0건(오늘 23:59 마감 6건도 유효). "
             "신규 4건: 더바디샵 화이트머스크 샤워젤 400ml 1+1 31,000(에누리 49,600 대비 37.5% 저렴) · 프랭클린 주방세제 2+1 18,900(에누리 환산 34,927 대비 45.9%) · "
             "한촌 설렁탕 500g 8팩 22,900(에누리 8팩 53,100 대비 56.9%) · 널담 뚱카롱 16구 19,380(카쇼라 15% 쿠폰, 에누리 21,150 대비 8.4%). "
             "시세 대조 탈락: 미담채 포기김치 8kg 24,900(에누리 미담채 10kg 26,910=100g당 269원, 8kg은 100g당 311원으로 15.6% 비쌈) · 베지밀 고단백 두유 48팩 33,900(에누리 플레인 48팩 25,830보다 31% 비쌈) · "
             "국산 서리태 1kg 7,900(에누리 최저 5,980) · 통영 생굴 1kg 14,800(에누리 1kg 11,610) · 헤드앤숄더 850ml 3개 38,900(에누리 25,410, 쿠폰 다 써도 26,412로 더 비쌈) · "
             "레오나르디 화이트 발사믹 250ml 22,400(에누리 17,910) · 바겐슈타이거 나이프 9,900·하루견과 20입 1+1 22,900(동일 규격 시세 확인 불가). "
             "톡딜위크 5%·7% 장바구니 쿠폰은 오늘 12/13 16:59 종료."),
})

data["mallChecks"] = checks
data["updatedAt"] = NOW
data["checkedAt"] = NOW

with open(DEALS, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

print("기존 딜 재확인 기록 추가 %d건 · 신규 딜 %d건 추가 · 총 %d건" % (patched, added, len(data["deals"])))
