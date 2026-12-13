#!/usr/bin/env python3
"""12/14 아침: 카카오 톡딜 종료·판매중지 8건 제외 + 신규 5건 추가 + mallChecks 갱신."""
import datetime as dt
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
TODAY = "2026-12-14"

# 12/14 07:41~07:43 상품 상세·옵션·쿠폰 API 재확인: 12/13 23:59 마감분이 톡딜 종료/판매중지로 가격 복귀
REMOVE = {
    "food-canned-sesame-oil-350x2-kakao": (13900, 30900,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 정가 30,900원(쿠폰 적용 30,800원)"),
    "baby-brown-wipes-khaki-70x20-kakao": (37810, 61650,
        "12/14 07:41 재확인: 상품 판매중지(CLOSE) — 현재 구매 불가(정가 64,900원, 최대혜택가 61,650원 표기)"),
    "food-mealkit-samihun-galbitang-7-kakao": (48350, 65830,
        "12/14 07:41 재확인: 상품 판매중지(CLOSE) — 현재 구매 불가(정가 69,300원, 최대혜택가 65,830원 표기)"),
    "food-mealkit-chuncheon-dakgalbi-4-kakao": (21660, 38800,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 40,900원(쿠폰 적용 38,800원)"),
    "food-mealkit-raymondkim-doganitang-8-kakao": (18400, 39900,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 39,900원"),
    "food-mealkit-tteokbokki-factory-5-kakao": (12300, 20000,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 20,000원"),
    "living-franklin-kitchen-detergent-2plus1-kakao": (18900, 28500,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 30,000원(쿠폰 적용 28,500원)"),
    "food-canned-nuldam-ddongcarong-16-kakao": (19380, 33640,
        "12/14 07:41 재확인: 톡딜 종료(AFTER_SALE) — 12/13 23:59 기간 만료, 현재 39,800원(쿠폰 적용 33,640원)"),
}

NEW = [
    {
        "id": "food-drink-seoulmilk-black9-soy-190x20-kakao",
        "category": "food",
        "subCategory": "drink",
        "mall": "카카오 톡딜",
        "tag": "서울우유 검은콩 블랙9곡 두유 190ml 20팩 9,800원 · 팩당 490원 · 무료배송 · 12/16 23:59 마감",
        "title": "서울우유 고칼슘 검은콩 블랙9곡 두유 190ml 20팩 (무가당·32팩 옵션)",
        "price": 9800,
        "priceText": "9,800원",
        "unit": "190ml×20팩 = 3.8L (팩당 490원)",
        "was": "정가 35,000원 → 톡딜가 9,900원, 톡채널 상품쿠폰 100원 적용 시 9,800원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/14 07:42 확인: 판매중(ON_SALE) · 톡딜 12/13 17:00~12/16 23:59 · 옵션 '01_고칼슘 검은콩 블랙9곡두유(20팩)' 9,900원(재고 99,668) · 무료배송(제주 3,000원) · 리뷰 6,314건·긍정 98%",
            "쿠폰 12/14 07:42 기준: 상품쿠폰 '검은콩 블랙9곡' 100원(12/17 23:59까지) 적용 시 9,800원 · 톡딜위크 장바구니 쿠폰은 2만원 이상 조건 미달로 미적용",
            "에누리 12/14 동일 제품(서울우유 고칼슘 검은콩 블랙9곡 두유 190ml 20팩) 카탈로그 최저 13,120원, 하프클럽 14,990원 → 9,800원이 3,320원(25.3%) 저렴",
            "같은 페이지 옵션: 32팩 14,900원(팩당 466원) · 무가당 20팩 9,900원 · 서리태두유 32팩 20,900원",
        ],
        "saving": "에누리 동일 20팩 최저 13,120원보다 3,320원(25.3%) 저렴",
        "shipping": "무료배송 · 톡딜 12/13 17:00 ~ 12/16 23:59",
        "note": "고칼슘 검은콩 블랙9곡 두유 190ml 20팩 · 칼슘 250mg",
        "how_to": "옵션 '01_고칼슘 검은콩 블랙9곡두유(20팩)' 선택 → 9,900원, 상품쿠폰 100원 받으면 9,800원 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/greesim/products/172997154",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "190ml 20팩 9,800원 (상품쿠폰 100원 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 카탈로그(서울우유 고칼슘 검은콩 블랙9곡 두유 190ml 20팩)", "price": 13120,
             "condition": "20팩 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20220713120231_335647802fb740cebcb909c976da4323.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "living-cla-capsule-detergent-100-kakao",
        "category": "living",
        "mall": "카카오 톡딜",
        "tag": "캡슐세제 100개입 7,560원 · 개당 76원 · 무료배송 · 12/16 23:59 마감",
        "title": "CLA 클라 국산 고농축 2in1 실내건조 캡슐세제 듀얼클린 100개입",
        "price": 7560,
        "priceText": "7,560원",
        "unit": "100개입 (개당 76원)",
        "was": "정가 20,000원 → 톡딜가 7,800원, 톡채널 친구 할인쿠폰 240원 적용 시 7,560원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/14 07:43 확인: 판매중(ON_SALE) · 톡딜 12/13 17:00~12/16 23:59 · 옵션 '1_듀얼클린 100개' 7,800원 · 무료배송(제주 3,000원) · 리뷰 1,557건·긍정 99%",
            "쿠폰 12/14 07:43 기준: 톡채널 친구 특별 할인쿠폰 240원 적용 시 7,560원",
            "에누리 12/14 동종 100개입 캡슐세제 최저 9,720원(순수크린 옥시풀 파워클린 라벤더) · 슈퍼딥큐 11,890원 · 맘스럽 12,900원 · 탐사 18,990원 → 7,560원이 최저가 대비 2,160원(22.2%) 저렴",
            "같은 페이지 옵션: 듀얼클린 200개 · 300개+런드리케이스 · 파워클린 80개+런드리케이스 등",
        ],
        "saving": "에누리 동종 100개입 최저 9,720원보다 2,160원(22.2%) 저렴",
        "shipping": "무료배송 · 톡딜 12/13 17:00 ~ 12/16 23:59",
        "note": "국산 고농축 2in1 실내건조 캡슐세제 100개입",
        "how_to": "옵션 '1_듀얼클린 100개' 선택 → 7,800원, 톡채널 친구 쿠폰 240원 받으면 7,560원 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/clakorea/products/380446999",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "100개입 7,560원 (톡채널 친구 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(순수크린 옥시풀 파워클린 캡슐세제 100개입)", "price": 9720,
             "condition": "100개입 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260910105314_9f2a52ed876e40afa0fb6c37e8654eea.png",
        "checkedOn": TODAY,
    },
    {
        "id": "living-huggly-kf94-mask-100-kakao",
        "category": "living",
        "mall": "카카오 톡딜",
        "tag": "KF94 마스크 100매 6,900원 · 장당 69원 · 무료배송 · 12/16 23:59 마감",
        "title": "허글리 KF94 새부리형 마스크 100매 (슬림핏·데일리핏·라이트핏 택1)",
        "price": 6900,
        "priceText": "6,900원",
        "unit": "100매 (장당 69원)",
        "was": "정가 30,000원 → 톡딜가 6,900원 (77% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/14 07:43 확인: 판매중(ON_SALE) · 톡딜 12/13 17:00~12/16 23:59 · 옵션 3종(슬림핏H·데일리핏v2·라이트핏H) 6,900원 · 무료배송(제주 3,000원) · 리뷰 1,276건·긍정 96%",
            "쿠폰 12/14 07:43 기준: 적용 가능한 추가 쿠폰 없음 — 결제가 6,900원",
            "에누리 12/14 동종 KF94 100매 최저 8,900원(다온 퓨어핏) · 혜원클린 10,470원 · 하림 세이피 10,620원 · 케이마스크 12,050원 → 6,900원이 최저가 대비 2,000원(22.5%) 저렴",
        ],
        "saving": "에누리 동종 KF94 100매 최저 8,900원보다 2,000원(22.5%) 저렴",
        "shipping": "무료배송 · 톡딜 12/13 17:00 ~ 12/16 23:59",
        "note": "KF94 새부리형 마스크 100매 · 슬림핏/데일리핏/라이트핏 택1",
        "how_to": "원하는 핏(1~3번) 옵션 선택 → 6,900원 무료배송 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/huggly/products/543545385",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "100매 6,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(다온 퓨어핏 KF94 2D 황사마스크 100매)", "price": 8900,
             "condition": "100매 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260108132232_1c1e64e71d9d48a397677b4d6168931e.png",
        "checkedOn": TODAY,
    },
    {
        "id": "food-canned-mishik-rice-200x24-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "더미식 백미밥 200g 24개 20,860원(쿠폰 적용) · 개당 869원 · 무료배송 · 12/16 23:59 마감",
        "title": "더미식 밥알이 살아있는 백미밥 200g 24개 + 찰현미쌀밥 1개 (진백미·현미 등 택1)",
        "price": 20860,
        "priceText": "20,860원",
        "unit": "200g×24개 + 찰현미쌀밥 1개 (개당 869원)",
        "was": "정가 35,000원 → 톡딜가 24,400원, 상품쿠폰 2,440원 + 톡딜위크 5% 장바구니 쿠폰 1,100원 적용 시 20,860원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/14 07:44 확인: 판매중(ON_SALE) · 톡딜 12/13 17:00~12/16 23:59 · 옵션 '01.밥알이200g24개+찰현미쌀밥1개 set' 24,400원(재고 94,018) · 무료배송 · 리뷰 13,014건·긍정 99%",
            "쿠폰 12/14 07:44 기준: 상품쿠폰 '12/13 톡딜 OPEN 1' 2,440원(1/7까지) + 톡딜위크 5% 장바구니 쿠폰(2만원 이상, 최대 2천원) 1,100원 → 20,860원 · 톡딜위크 쿠폰은 12/14 16:59 종료라 이후에는 21,960원",
            "에누리 12/14 동일 제품(더미식 밥알이 살아있는 백미밥 200g 24개) 최저 23,800원 → 20,860원이 2,940원(12.4%) 저렴 (톡딜가 24,400원만으로는 23,800원보다 2.5% 비쌈)",
            "같은 페이지 옵션: 48개 46,000원 · 진백미밥 210g 24개 24,400원 · 현미밥+밥알이 24개씩 53,700원",
        ],
        "saving": "에누리 동일 24개 최저 23,800원보다 2,940원(12.4%) 저렴 (쿠폰 적용가 기준)",
        "shipping": "무료배송 · 톡딜 12/13 17:00 ~ 12/16 23:59",
        "note": "즉석밥 200g 24개 + 찰현미쌀밥 1개 · 상품쿠폰+톡딜위크 쿠폰 필요",
        "how_to": "옵션 '01.밥알이200g24개+찰현미쌀밥1개 set' 선택 → 24,400원, 상품쿠폰 2,440원과 톡딜위크 5% 장바구니 쿠폰(2만원 이상) 받아 20,860원 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/themishik/products/158972009",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "200g 24개 20,860원 (상품쿠폰+톡딜위크 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(더미식 밥알이 살아있는 백미밥 200g 24개)", "price": 23800,
             "condition": "24개 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261209163904_0e3a57f388e24696854738725b639ba4.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-canned-hunhunsusan-shrimp-jang-300x3-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "깐새우장 300g 3통 19,900원 · 100g당 2,211원 · 무료배송 · 12/16 23:59 마감",
        "title": "훈훈수산 밥도둑 깐새우장 300g 3통 (간장·양념·매운양념)",
        "price": 19900,
        "priceText": "19,900원",
        "unit": "300g×3통 = 900g (100g당 2,211원)",
        "was": "정가 27,900원 → 톡딜가 19,900원 (29% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/14 07:44 확인: 판매중(ON_SALE) · 톡딜 12/13 17:00~12/16 23:59 · 옵션 '간장300g+양념300g+매운300g 깐새우장' 19,900원(재고 9,299) · 무료배송(제주 5,000원) · 리뷰 12,090건·긍정 95%",
            "쿠폰 12/14 07:44 기준: 적용 가능한 추가 쿠폰 없음 — 결제가 19,900원",
            "같은 상품이 앱에 토스쇼핑 21,690원(30일 평균 24,418원)으로 올라 있어 톡딜 19,900원이 1,790원(8.3%) 저렴 — 토스쇼핑 항목을 이 딜로 교체",
            "에누리 12/14 훈훈수산 깐새우장 300g 카탈로그 18,810원(1통 단위 표기)으로 3통 구성 동일 비교 불가",
            "같은 페이지 옵션: 간장1+양념2통 20,900원 · 간장2+매운1통 20,900원 등",
        ],
        "saving": "토스쇼핑 동일 3통 21,690원(30일 평균 24,418원)보다 1,790원(8.3%) 저렴",
        "shipping": "무료배송 · 톡딜 12/13 17:00 ~ 12/16 23:59",
        "note": "간장·양념·매운양념 깐새우장 300g 3통 · 냉동 보관",
        "how_to": "옵션 '간장300g+양념300g+매운300g 깐새우장' 선택 → 19,900원 무료배송 (12/16 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/hunhunsusan/products/11006026",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "300g 3통 19,900원 (무료배송)",
        "priceOffers": [
            {"mall": "토스쇼핑(앱 기존 등록가)", "price": 21690,
             "condition": "동일 300g 3통 · 배송비 포함 · 30일 평균 24,418원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-16T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20250305145308_e55e92937a8c4743b21720e06aa23849.jpg",
        "checkedOn": TODAY,
    },
]

RECHECK = {
    "food-fresh-dodram-samgyeop-1kg-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/16 23:59 유지 · '01. 1등급 생 칼집 삼겹살 구이용 1kg' 23,400원(재고 2,545) · 농축산물 5%+20% 쿠폰 적용 17,780원 유지",
    "baby-sanghamokjang-organic-cheese-80-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 4종 17g 80매 28,500원(재고 16~202) · 플친 100원 쿠폰 28,400원",
    "kitchen-glasswit-meal-prep-8p-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지(오늘 마감) · '01.8P 풀세트' 28,900원(재고 3,618) · 장바구니 할인 2,000원(12/31까지) 유지 · 톡딜위크 5% 쿠폰은 12/14 16:59 종료",
    "food-mealkit-jangsoonfeel-yukgaejang-8-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지(오늘 마감) · 600g 8봉 22,900원(재고 15,410) · 톡딜위크 5% 쿠폰 21,750원 (쿠폰은 12/14 16:59 종료)",
    "food-frozen-oban-hotdog-30-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 크런치15+찰15 26,900원(재고 5,964) · 쿠폰 적용 25,080원(신세계푸드 친구쿠폰 500원·톡딜위크 5%)",
    "baby-bluna-wipes-70x10-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지(오늘 마감) · 70매 10팩 10,800원(재고 4,512) · 톡채널 친구 100원 쿠폰 9,951원(톡딜위크 5% 포함)",
    "food-mealkit-hadong-jaecheopguk-5-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지(오늘 마감) · 320g 5팩 16,900원(재고 96,868) · 추가 쿠폰 없음",
    "food-drink-starbucks-dolce-capsule-5box-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 23:59까지(오늘 마감) · 12P 3+2박스 39,900원(재고 973~1,309) · 톡딜위크 5% 쿠폰 37,900원 (쿠폰은 12/14 16:59 종료)",
    "baby-lamaze-washable-caterpillar-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지(오늘 마감) · 노랑(재고 8,037)·핑크(재고 234) 27,900원 · 톡딜위크 5% 쿠폰 26,500원 (쿠폰은 12/14 16:59 종료)",
    "food-frozen-chamdoggaebi-kkochi-eomuk-3-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 꼬치어묵 10개입×3봉+장국 6봉 11,900원(재고 9,281) · 추가 할인 없음",
    "food-mealkit-jjukkumi-bullasseu-300x4-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 300g×4팩 21,800원(재고 9,096) · 추가 할인 없음",
    "food-fresh-buyeo-chestnut-2-5kg-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/25 23:59까지 유지 · 2.5kg 특 12,800원 · 발송일 지정 옵션(12/14~) 선택 가능",
    "living-body-shop-white-musk-shower-gel-400-2-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/14 16:59까지(오늘 마감) · 400ml 1+1 31,000원(재고 확인) · 톡딜위크 5% 쿠폰 적용 27,550원 (쿠폰은 12/14 16:59 종료)",
    "food-mealkit-hanchon-seolleongtang-8-kakao":
        "12/14 07:41 재확인: 판매중(ON_SALE) · 톡딜 12/15 23:59까지 유지 · 500g 8팩 22,900원(재고 8,000대) · 톡딜위크 5% 쿠폰 21,660원 (쿠폰은 12/14 16:59 종료)",
}

KAKAO_NOTE = (
    "12/14 07:41~07:44 상품 상세·옵션 재고·쿠폰 API로 기존 22건 전수 재확인 — 유지 14건, 톡딜 종료(AFTER_SALE) 6건·상품 판매중지(CLOSE) 2건 제외"
    "(꼬소명가 참기름 30,900 · 브라운 물티슈 카키 판매중지 · 사미헌 갈비탕 판매중지 · 춘천 닭갈비 40,900 · 레이먼킴 도가니탕 39,900 · 떡볶이공장 20,000 · 프랭클린 주방세제 30,000 · 널담 뚱카롱 39,800). "
    "오늘 16:59 마감: 글라스윗 8P · 장순필 육개장 · 라마즈 애벌레 · 더바디샵 샤워젤(4건). 23:59 마감: 블루나 물티슈 · 하동 재첩국 · 스타벅스 캡슐(3건). "
    "신규 5건: 서울우유 검은콩 블랙9곡 두유 20팩 9,800(에누리 13,120 대비 25.3% 저렴) · CLA 캡슐세제 100개입 7,560(에누리 동종 최저 9,720 대비 22.2%) · "
    "허글리 KF94 100매 6,900(에누리 최저 8,900 대비 22.5%) · 더미식 백미밥 200g 24개 20,860(에누리 23,800 대비 12.4%) · 훈훈수산 깐새우장 3통 19,900(토스쇼핑 21,690 대비 8.3% 저렴, 토스쇼핑 항목 교체). "
    "시세 대조 탈락: 제주 조생감귤 4.5kg 12,900(기존 토스쇼핑 10kg 10,110원 대비 kg당 2.8배) · 떡국떡 1kg×3 10,900(에누리 9,180~9,520보다 비쌈) · 참기름 350ml 2병 12,900(에누리 11,340~12,670보다 비쌈) · "
    "부광 칫솔 24입 9,900(에누리 9,680) · 삼다수 2L 24입 24,600(에누리 18,700) · 거창 부사사과 3kg 12,900(기존 지마켓 5kg 13,580원보다 100g당 58% 비쌈) · 생연어 필렛 1kg 33,900(에누리 34,520 대비 1.8% 차) · "
    "하겐다즈 파인트 3개 27,900(에누리 29,670 대비 6%, 쿠폰 의존)."
)

WIKI_NOTE = (
    "12.14 07:13 업데이트분 248건(쿠팡·토스쇼핑)을 --refresh 전수 재수집해 30일 가격 기록까지 반영. "
    "30일 평균가보다 싼 상품만 채택(평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려). 반려동물·전처리 채소·도서·음반·여행은 제외."
)

COUPANG_NOTE = (
    "12/14 07:40 쿠팡 상품 페이지·골드박스 직접 접속 403(Access Denied) — 직전 확인가 유지. "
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
                         note="12/14 07:44~07:47 신규 후보 15건과 기존 딜 5건의 동일 규격 최저가를 에누리 검색 결과로 대조했다(통과 4건·탈락 8건).")
        elif mall == "쿠팡":
            check.update(status="확인 실패", checkedAt=NOW, note=COUPANG_NOTE)
        elif mall in ("지마켓", "오늘의집"):
            check.update(status="확인 실패", checkedAt=NOW,
                         note="12/14 07:40 %s 직접 접속 차단(curl 403·봇 차단) — 직전 확인가 유지." % mall)
        elif mall == "무신사":
            check.update(status="확인했으나 해당 특가 없음", checkedAt=NOW,
                         note="12/14 07:45 무신사 스페셜 진입 확인 — 연말 결산 빅세일(최대 30% 쿠폰)·유즈드 최대 80%는 패션·뷰티 위주로, 생필품·먹거리·육아용품 특가 없음.")

    with open(DEALS, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("제외 %d건 · 신규 %d건 · deals.json %d건" % (removed, added, len(data["deals"])))


if __name__ == "__main__":
    main()
