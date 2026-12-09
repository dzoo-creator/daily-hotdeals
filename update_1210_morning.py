#!/usr/bin/env python3
"""12/10 아침 실행: 카카오 톡딜 재검증(2건 유지·6건 종료/판매중지 제외) + 신규 4건 추가 + mallChecks 갱신."""
import datetime as dt
import json

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
DEALS = "deals.json"

with open(DEALS, encoding="utf-8") as fh:
    data = json.load(fh)

# --- 1) 기존 카카오 톡딜 8건 재확인 결과(12/10 07:5x 상품 상세·옵션·쿠폰 API 직접 확인) ---
RECHECK = {
    "kitchen-glasswit-meal-prep-8p-kakao":
        "카카오 상품 상세·옵션·쿠폰 API 12/10 07:56 재확인: 판매중(ON_SALE) · 톡딜 12/7 17:00~12/14 16:59 유효 · 옵션 '01.8P 풀세트(400 6p+1L냄비+찜기)' 28,900원(재고 3,638) · 14P 세트 41,900원 · 무료배송(제주 4,000원) · 플친 10% 쿠폰 100원 + 톡딜위크 5% 장바구니 쿠폰 1,440원(오늘 16:59까지) 적용 시 27,360원 · 리뷰 186건·만족도 4.0/4",
    "living-soonsoap-dish-soap-1_6l-x4-kakao":
        "카카오 상품 상세·옵션 API 12/10 07:57 재확인: 판매중(ON_SALE) · 톡딜 12/8 17:00~12/11 23:59 유효 · 1.6L×4개 옵션(자몽/피톤치드/레몬/오렌지/자몽2+오렌지2) 모두 11,900원(옵션별 재고 9,800 이상) · 추가 쿠폰 없음 · 무료배송 · 본품 500ml 증정 유지",
}

for deal in data["deals"]:
    line = RECHECK.get(deal.get("id"))
    if not line:
        continue
    refs = deal.setdefault("refs", [])
    if line not in refs:
        refs.append(line)
    deal["checkedOn"] = "2026-12-10"

# --- 2) 톡딜 종료·판매중지 6건 제외 ---
REMOVE = {
    "kitchen-royalschmids-ih-pressure-cooker-7l-kakao": (198000, "톡딜 종료(AFTER_SALE) — 12/6 17:00~12/9 23:59 기간 만료, 현재 198,000원(정가)으로 복귀(12/9 톡딜 28,900원)"),
    "baby-milkmile-winter-sweatshirt-kakao": (68900, "상품 판매중지(CLOSE) — 12/9 23:59 톡딜 종료와 함께 해당 상품 판매가 닫힘. 스토어는 다른 구성(연말 아우터·플리스·기모상하복 모음)으로 교체돼 현재 구매 불가(12/9 톡딜 11,900원)"),
    "food-canned-sesame-oil-1plus1-350ml-kakao": (16900, "톡딜 종료(AFTER_SALE) — 12/6 17:00~12/9 23:59 기간 만료, 현재 16,900원으로 복귀(12/9 톡딜 12,900원)"),
    "living-izone-steam-eyemask-40-kakao": (14800, "톡딜 종료(AFTER_SALE) — 12/6 17:00~12/9 23:59 기간 만료, 현재 14,800원으로 복귀(12/9 톡딜 9,900원)"),
    "food-canned-gochugaru-jeollayouth-1kg-kakao": (30900, "톡딜 종료(AFTER_SALE) — 12/6 17:00~12/9 23:59 기간 만료, 현재 30,900원으로 복귀(12/9 톡딜 20,900원)"),
    "food-fresh-gouran-daeran-30x2-kakao": (26900, "톡딜 종료(AFTER_SALE) — 12/6 17:00~12/9 23:59 기간 만료, 현재 26,900원으로 복귀(12/9 톡딜 16,900원)"),
}

NEW_DEALS = [
    {
        "id": "living-jbetters-micro-toothbrush-16-kakao",
        "category": "living",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "미세모 칫솔 8+8(총 16개) 8,900원 · 무료배송 · 12/12 23:59 마감",
        "title": "제이베럴즈 미세모 칫솔 8+8 (총 16개) 모음전 (치약·혀클리너·핸드워시 옵션)",
        "price": 8900,
        "priceText": "8,900원",
        "unit": "칫솔 16개 = 1개당 556원 (100원 쿠폰 적용 시 8,800원 → 550원)",
        "was": "정가 23,900원 → 톡딜가 8,900원(63% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 07:58 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 '미세모 칫솔 8+8(총16개)' 8,900원(재고 493) · 무료배송(제주 5,000원) · 리뷰 2,194건·만족도 98%",
            "같은 페이지 다른 옵션: 아쿠아민트 치약 120g 2개 6,900원 · 치약 4개입 12,900원 · 혀클리너 2+2 7,900원 · 칫솔 8개+치약 4개 15,900원 · 핸드워시 본품 8,900원",
            "12월 톡딜 1,000원 쿠폰은 1만원 이상 조건이라 해당 없음 · 상품 100원 쿠폰(5,000원 이상) 적용 시 8,800원",
            "에누리 12/10 동일 제품 시세: 제이베럴즈 미세모 칫솔 16개 12,900원(1개당 806원) · 8개 7,480원(1개당 935원) → 톡딜 16개 8,900원은 4,000원(31%) 저렴",
        ],
        "saving": "동일 브랜드 16개 시세 12,900원보다 4,000원(31%) 저렴",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/12 23:59 · 12/12(토) 23:59 종료 · 제주 5,000원 추가",
        "note": "미세모 칫솔 8개입 2세트 묶음 · 치약·혀클리너·핸드워시는 옵션에서 선택",
        "how_to": "옵션 '미세모 칫솔 8+8 (총16개)' 선택 → 8,900원 무료배송. '쿠폰 받기' 100원 쿠폰 적용 시 8,800원 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/jbetters/products/103774960",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "칫솔 8+8 = 총 16개 8,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(제이베럴즈 미세모 칫솔 16개)", "price": 12900, "condition": "1개당 806원 · 배송비 포함", "checkedOn": "2026-12-10"},
            {"mall": "에누리(제이베럴즈 미세모 칫솔 8개)", "price": 7480, "condition": "1개당 935원", "checkedOn": "2026-12-10"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260508132411_d4c3d047c37f40c0b39e1e839a65b3c7.jpg",
    },
    {
        "id": "baby-sanghamokjang-organic-cheese-80-kakao",
        "category": "baby",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "상하목장 유기농 치즈 80매 28,500원 · 무료배송 · 12/15 23:59 마감",
        "title": "상하목장 유기농 첫치즈·아기치즈·어린이치즈·고칼슘치즈 17g 80매 (단계 택1)",
        "price": 28500,
        "priceText": "28,500원",
        "unit": "17g×80매 = 1,360g (10g당 209원 · 매당 356원)",
        "was": "정가 58,500원 → 톡딜가 28,500원(51% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 07:59 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/15 23:59 · 옵션 4종(첫치즈 1단계·아기치즈 2단계·어린이치즈 3단계·고칼슘) 모두 17g 80매 28,500원(재고 542~1,375) · 무료배송(제주 6,000원) · 매일유업 직영스토어 · 리뷰 84건·만족도 95%",
            "플친 전용 100원 쿠폰(2만원 이상) 적용 시 28,400원",
            "에누리 12/10 동일 상품 시세: 상하목장 유기농 첫치즈 1단계 17g 80매 34,000원(10g당 250원) · 60매 26,550원 · 40매 17,900원 · 10매 5,830원 → 톡딜 80매 28,500원은 5,500원(16%) 저렴",
        ],
        "saving": "동일 80매 시세 34,000원보다 5,500원(16%) 저렴 · 10g당 209원(시세 250원)",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/15 23:59 · 12/15(화) 23:59 종료 · 제주 6,000원 추가",
        "note": "유기농 인증 · 단계별(6개월~ / 25개월~) 선택 · 색소·보존료·설탕 무첨가 · 냉장배송",
        "how_to": "원하는 단계(첫치즈/아기치즈/어린이치즈/고칼슘) 선택 → 28,500원 무료배송. 플친 추가 후 100원 쿠폰 적용 시 28,400원 (12/15 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/maeilecommerce/products/715696755",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "17g 80매 28,500원 (무료배송, 단계 4종 동일가)",
        "priceOffers": [
            {"mall": "에누리 최저(상하목장 유기농 첫치즈 80매)", "price": 34000, "condition": "10g당 250원 · 배송비 포함", "checkedOn": "2026-12-10"},
            {"mall": "에누리(상하목장 유기농 첫치즈 60매)", "price": 26550, "condition": "10g당 260원", "checkedOn": "2026-12-10"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-15T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260730134417_53d462b3a8d34f06a0c672fbef34e488.jpg",
    },
    {
        "id": "food-fresh-dodram-samgyeop-1kg-kakao",
        "category": "food",
        "subCategory": "fresh",
        "mall": "카카오 톡딜",
        "tag": "국내산 칼집 삼겹살 1kg 17,780원(쿠폰 적용) · 무료배송 · 12/16 23:59 마감",
        "title": "도드람한돈 1등급 냉장 칼집 삼겹살 구이용 1kg (보쌈·목심·앞다리 등 8종 택1)",
        "price": 17780,
        "priceText": "17,780원",
        "unit": "1kg = 100g당 1,778원 (톡딜가 23,400원은 100g당 2,340원)",
        "was": "정가 33,000원 → 톡딜가 23,400원, 농축산물 쿠폰 2종 적용 시 17,780원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 08:00 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/16 23:59 · 옵션 '01.1등급 생 칼집 삼겹살 구이용 1kg' 23,400원(재고 4,349) · 무료배송 · HACCP·국내산 1등급 · 리뷰 228건·만족도 91%",
            "같은 페이지 옵션: 02.생 삼겹살 구이용 1kg 23,400원 · 03.보쌈용 1kg 23,400원 · 04.칼집 목심 21,400원 · 05.목심 21,400원 · 06.앞다리 구이 19,700원 · 07.앞다리 보쌈 19,700원 · 08.앞다리 찌개 500g 12,000원",
            "쿠폰 12/10 08:00 기준: 농축산물 카카오쿠폰 5%(최대 5,000원) -1,170원 + 농축산물 할인지원 20% 장바구니 쿠폰(최대 30,000원) -4,450원 → 최대혜택가 17,780원(카카오 표시 최대혜택가와 일치) · 두 쿠폰 모두 12/16 23:59까지",
            "에누리 12/10 동일 상품 시세: 도드람한돈 칼집 삼겹살 구이용 1kg 25,110원(100g당 2,511원·30일 내 최저가 표시) → 쿠폰 적용 17,780원은 7,330원(29%) 저렴",
        ],
        "saving": "동일 상품 시세 25,110원(100g당 2,511원)보다 7,330원(29%) 저렴 · 100g당 1,778원",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/16 23:59 · 12/16(수) 23:59 종료",
        "note": "국내산 1등급 냉장 · HACCP 인증 · 칼집 삼겹살 구이용 1kg 외 8종 중 택1",
        "how_to": "상품 페이지에서 '농축산물 카카오쿠폰 5%'와 '농축산물 할인지원 20%' 쿠폰을 모두 받고 → 옵션 '01.1등급 생 칼집 삼겹살 구이용 1kg' 선택 → 장바구니에서 20% 쿠폰 적용 시 17,780원 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/dodramhandon/products/436521399",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "칼집 삼겹살 구이용 1kg · 쿠폰 2종 적용 17,780원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(도드람한돈 칼집 삼겹살 1kg)", "price": 25110, "condition": "100g당 2,511원 · 배송비 포함", "checkedOn": "2026-12-10"},
            {"mall": "에누리(도드람한돈 반반팩 1kg)", "price": 26730, "condition": "삼겹살+목심 500g씩", "checkedOn": "2026-12-10"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261027095506_7c8486fcf9334859aad62a989caf9771.jpg",
    },
    {
        "id": "living-jalpoolriji-toilet-paper-60roll-kakao",
        "category": "living",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "3겹 화장지 30M 30롤×2팩 28,700원 · 무료배송 · 12/12 23:59 마감",
        "title": "잘풀리는집 명작순수 3겹 화장지 30M 30롤×2팩 (총 60롤, 리필·키친타월 등 9종 택1)",
        "price": 28700,
        "priceText": "28,700원",
        "unit": "30롤×2팩 = 60롤 (롤당 478원 · 10m당 159원)",
        "was": "정가 49,900원 → 톡딜가 29,700원, 1,000원 쿠폰 적용 시 28,700원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/10 08:01 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 '1.잘풀리는집 명작순수 30M 30롤 2팩' 29,700원(재고 2,063) · 무료배송(제주 3,000원) · 리뷰 7,098건·만족도 99%",
            "12월 톡딜 1,000원 할인 쿠폰(1만원 이상) 적용 시 28,700원 · 쿠폰 12/12 23:59까지",
            "에누리 12/10 동일 상품 시세: 잘풀리는집 명작 순수 30m 30롤 16,900원(10m당 188원) → 2팩 환산 33,800원. 톡딜 60롤 28,700원은 5,100원(15%) 저렴(10m당 159원)",
            "같은 페이지 다른 옵션: 순수퓨어 30M 30롤 2팩 25,700원 · 나무야 27M 30롤 3팩 30,700원 · 톡티슈 깜자 30M 12롤 10,700원",
        ],
        "saving": "동일 상품 2팩 시세 33,800원보다 5,100원(15%) 저렴 · 10m당 159원(시세 188원)",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/12 23:59 · 12/12(토) 23:59 종료 · 제주 3,000원 추가",
        "note": "3겹·무형광·천연펄프 30M 30롤 2팩(60롤) · 무향",
        "how_to": "옵션 '1.잘풀리는집 명작순수 30M 30롤 2팩' 선택 → 29,700원, '쿠폰 받기' 1,000원 쿠폰 적용 시 28,700원 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/perper/products/55809351",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "30M 30롤 2팩(60롤) · 1,000원 쿠폰 적용 28,700원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(잘풀리는집 명작 순수 30m 30롤 1팩)", "price": 33800, "condition": "2팩 환산(16,900×2) · 배송비 포함", "checkedOn": "2026-12-10"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261209160235_f825eb8c329b45e7adb1386d490109a1.jpg",
    },
]

by_id = {d.get("id"): d for d in data["deals"]}
removed_rows = data.setdefault("removedDeals", [])
for rid, (cur, reason) in REMOVE.items():
    deal = by_id.get(rid)
    if not deal:
        continue
    removed_rows.insert(0, {
        "id": rid,
        "title": deal.get("title"),
        "mall": deal.get("mall"),
        "listedPrice": deal.get("price"),
        "currentPrice": cur,
        "reason": "12/10 07:56~08:01 재확인: " + reason,
        "url": deal.get("url"),
        "checkedAt": NOW,
    })
    data["deals"] = [d for d in data["deals"] if d.get("id") != rid]

for nd in NEW_DEALS:
    if not any(d.get("id") == nd["id"] for d in data["deals"]):
        data["deals"].insert(0, nd)

# --- 3) 몰별 확인 상태 ---
checks = {c["mall"]: c for c in data.get("mallChecks", [])}


def set_check(mall, status, note):
    checks[mall] = {"mall": mall, "status": status, "checkedAt": NOW, "note": note}


set_check("hotdeal.wiki", "특가 발견",
          "12.10 07:13 업데이트분 199건(쿠팡·토스쇼핑)을 --refresh --with-details로 전수 수집해 30일 가격 기록까지 반영. 30일 평균가보다 싼 101건 채택(나머지는 평균가보다 비쌈·평점 4.0 미만·카테고리 제외). 반려동물·전처리 채소·도서·음반·여행은 제외.")
set_check("카카오 톡딜", "특가 발견",
          "12/10 07:56~08:01 상품 상세·옵션·쿠폰 API로 전수 확인. ① 기존 8건 중 2건 유지: 글라스윗 내열유리 8P 28,900원(12/14 16:59까지) · 순샘 구연산 주방세제 1.6L×4 11,900원(12/11 23:59까지). ② 6건 종료·판매중지로 제외: 로얄슈미츠 압력솥(28,900→198,000) · 밀크마일 기모맨투맨(11,900→판매중지) · 백년본가 참기름 2병(12,900→16,900) · 아이즈온 스팀 아이마스크(9,900→14,800) · 전라도청년 고춧가루(20,900→30,900) · 구운란 60구(16,900→26,900). ③ 신규 4건 추가: 제이베럴즈 미세모 칫솔 8+8 16개 8,900원(에누리 12,900) · 상하목장 유기농 치즈 80매 28,500원(에누리 34,000) · 도드람한돈 칼집 삼겹살 1kg 23,400원→쿠폰 17,780원(에누리 25,110) · 잘풀리는집 명작순수 30롤×2팩 29,700원→쿠폰 28,700원(에누리 33,800). ④ 시세 대조 탈락: 스파클생수 500ml 100병 16,900원(에누리 17,300, 차이 2%) · CJ 햇반 작은공기 24개 22,900원(에누리 100g당 615원보다 비쌈) · 크리넥스 데코앤소프트 24롤 2팩 31,900원(에누리 30,540) · 백설 알룰로스 700g×2 11,800원(에누리 12,680, 차이 7%) · 스웰데이 고무장갑 6켤레 9,900원(에누리 11,550, 차이 14%) · 페넬로페 크리스마스 물티슈 20팩 31,500원(다른 라인 최저 23,900원과 구성 비교 불가).")
set_check("쿠팡", "확인 실패",
          "12/10 07:4x 상품 검색·홈 직접 접속 불가(curl 403 Access Denied) — 직전 확인가 유지. hotdeal.wiki 수집분의 쿠팡 딜은 30일 최저·평균·최고가 포함 정상 반영.")
for mall, note in (
    ("지마켓", "12/10 아침 재확인 안 함(봇 차단 403 지속) — 11/29 확인가(사과 5kg 13,580원)·11/25 확인가(아기물티슈 16,900원) 유지."),
    ("오늘의집", "12/10 아침 재확인 안 함(curl 403) — 12/01 확인가 9건 유지."),
    ("컬리", "12/10 아침 재확인 안 함 — 11/30 확인가(한우 국거리 300g 12,500원) 유지."),
):
    prev = checks.get(mall, {})
    checks[mall] = {"mall": mall, "status": prev.get("status", "확인했으나 해당 특가 없음"),
                    "checkedAt": NOW, "note": note}

set_check("에누리", "특가 발견",
          "12/10 08:0x 카카오 톡딜 신규·탈락 후보 11종의 동일 상품 시세를 에누리 최저가로 대조(칫솔·아기치즈·삼겹살·화장지 채택, 생수·햇반·크리넥스·알룰로스·고무장갑·물티슈 탈락).")

for mall in ("옥션", "11번가", "SSG닷컴", "네이버쇼핑", "무신사", "유니클로"):
    if mall in checks:
        checks[mall]["checkedAt"] = NOW

order = ["hotdeal.wiki", "카카오 톡딜", "쿠팡", "지마켓", "옥션", "오늘의집", "컬리", "11번가",
         "SSG닷컴", "네이버쇼핑", "에누리", "무신사", "유니클로"]
data["mallChecks"] = [checks[m] for m in order if m in checks] + [c for m, c in checks.items() if m not in order]
data["checkedAt"] = NOW

with open(DEALS, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

print("deals", len(data["deals"]), "curated", sum(1 for d in data["deals"] if d.get("source") != "hotdeal.wiki"))
print("kakao", sum(1 for d in data["deals"] if d.get("mall") == "카카오 톡딜"))
print("removedDeals", len(data["removedDeals"]))
