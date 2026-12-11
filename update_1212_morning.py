#!/usr/bin/env python3
"""12/12 아침: 카카오 톡딜 기존 16건 재확인 + 신규 3건 추가 + 종료·인상 3건 제외 + mallChecks 갱신."""
import datetime as dt
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
TODAY = "2026-12-12"

NEW = [
    {
        "id": "baby-bluna-wipes-70x10-kakao",
        "category": "baby",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "블루나 물티슈 70매 10팩 10,700원(쿠폰) · 팩당 1,070원 · 무료배송 · 12/14 23:59 마감",
        "title": "블루나 더퍼스트 블루 도톰한 70평량 유아물티슈 캡형 70매 10팩",
        "price": 10700,
        "priceText": "10,700원",
        "unit": "70매×10팩 (팩당 1,070원 · 매당 15.3원)",
        "was": "정가 23,900원 → 톡딜가 10,800원(55% 할인), 톡채널친구 100원 쿠폰 적용 시 10,700원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/12 07:47 확인: 판매중(ON_SALE) · 톡딜 12/11 17:00~12/14 23:59 · 옵션 'a.블루나 블루 70평량, 70매*10팩' 10,800원(재고 4,911) · 무료배송 · 리뷰 162건·긍정 96%",
            "쿠폰 12/12 07:47 기준: '우리 톡채널 친구할까요?' 100원(12/14 23:59까지) 적용 시 10,700원. 톡딜위크 5% 장바구니 쿠폰은 이 상품 최대혜택가에 반영되지 않음",
            "에누리 12/12 동일 상품(블루나 더퍼스트 블루 물티슈 캡형 70매 [10팩]) 최저 21,060원(6몰) → 톡딜 10,700원이 10,360원(49.2%) 저렴",
        ],
        "saving": "에누리 70매 10팩 최저 21,060원(6몰)보다 10,360원(49.2%) 저렴",
        "shipping": "무료배송 · 톡딜 12/11 17:00 ~ 12/14 23:59",
        "note": "70평량 도톰한 캡형·유아용 · 70매 10팩 · 20팩 구성은 21,400원",
        "how_to": "옵션 'a.블루나 블루 70평량, 70매*10팩' 선택 → 10,800원 무료배송. '쿠폰 받기'로 톡채널친구 100원 쿠폰 적용 시 10,700원 (12/14 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/jaywave/products/47536873",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "70매×10팩 10,700원 (톡채널친구 100원 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(블루나 더퍼스트 블루 70매 10팩)", "price": 21060,
             "condition": "6몰 · 배송비 포함 · 동일 구성", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261211152207_03cc7df0d1de49108c72cdd2600b85e7.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-canned-yukjeupang-frank-70x20-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "육즙팡 통그릴후랑크 70g 20개 15,900원 · 개당 795원 · 무료배송 · 12/12 23:59 마감",
        "title": "사조오양 육즙팡 통그릴후랑크 70g 20개 (국내산 돈육 87.77%)",
        "price": 15900,
        "priceText": "15,900원",
        "unit": "70g×20개 (개당 795원)",
        "was": "정가 25,900원 → 톡딜가 15,900원(39% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/12 07:47 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 '01. 육즙팡 통그릴후랑크 70g 20개' 15,900원(재고 9,602) · 무료배송 · 리뷰 1,737건·긍정 97%",
            "쿠폰 12/12 07:47 기준: 상품·장바구니 쿠폰 없음(톡딜가 15,900원이 최종 결제가)",
            "에누리 12/12 동일 상품(사조오양 육즙팡 통그릴후랑크 70g [20개]) 최저 19,280원(2몰) → 톡딜 15,900원이 3,380원(17.5%) 저렴",
        ],
        "saving": "에누리 동일 20개 구성 최저 19,280원(2몰)보다 3,380원(17.5%) 저렴",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/12 23:59",
        "note": "국내산 돈육 87.77% · 70g 개별포장 20개 · 육즙팡/매콤팡/혼합 선택",
        "how_to": "옵션 '01. 육즙팡 통그릴후랑크 70g 20개' 선택 → 15,900원 무료배송 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/mssfood2/products/259329747",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "70g×20개 15,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(사조오양 육즙팡 통그릴후랑크 70g 20개)", "price": 19280,
             "condition": "2몰 · 배송비 포함 · 동일 구성", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261204170322_b990f77ac7d643b983df48c672bc322c.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-canned-baekmyeongran-paji-400-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "백명란젓 파지 400g 8,900원(쿠폰) · 100g당 2,225원 · 무료배송 · 12/12 23:59 마감",
        "title": "밥도둑 백명란젓 파지 400g (2개 구매 시 무말랭이 250g 증정)",
        "price": 8900,
        "priceText": "8,900원",
        "unit": "400g 1팩 (100g당 2,225원)",
        "was": "정가 20,500원 → 톡딜가 9,500원(54% 할인), 600원 쿠폰 적용 시 8,900원",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/12 07:47 확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 · 옵션 '백명란젓 파지 400g' 9,500원(재고 9,342) · 무료배송 · 리뷰 10건·긍정 100%",
            "쿠폰 12/12 07:47 기준: '백명란젓 400g 톡딜 600원 할인 쿠폰' 적용 시 8,900원",
            "에누리 12/12 동일 규격(백명란젓 파지 400g) 최저 13,440원(전라도청년·7몰) · 마녀바스켓 18,690원(3몰) → 톡딜 8,900원이 최저가보다 4,540원(33.8%) 저렴",
        ],
        "saving": "에누리 동일 400g 파지 최저 13,440원(7몰)보다 4,540원(33.8%) 저렴",
        "shipping": "무료배송 · 톡딜 12/9 17:00 ~ 12/12 23:59",
        "note": "리뷰 10건으로 적은 편 · 1kg 구성은 17,500원 · 2개 구매 시 무말랭이 250g 증정",
        "how_to": "옵션 '백명란젓 파지 400g' 선택 → 9,500원, 600원 할인 쿠폰 받아 적용 시 8,900원 (12/12 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/foodathome/products/756202531",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "400g 8,900원 (600원 쿠폰 적용 · 무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(백명란젓 파지 400g)", "price": 13440,
             "condition": "전라도청년 · 7몰 · 배송비 포함 · 동일 규격", "checkedOn": TODAY},
            {"mall": "에누리(백명란젓 파지 400g)", "price": 18690,
             "condition": "마녀바스켓 · 3몰 · 배송비 포함", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-12T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20230913150943_9621295c666442f18618740df491d959.jpg",
        "checkedOn": TODAY,
    },
]

# 12/12 07:4x 카카오 상품 상세·옵션·재고·쿠폰 API 재확인 (유지 15건)
RECHECK = {
    "living-jalpoolriji-toilet-paper-60roll-kakao":
        "12/12 07:4x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '명작순수 30M 30롤 2팩' 29,700원(재고 1,976) · 1,000원 쿠폰 → 28,700원",
    "food-fresh-dodram-samgyeop-1kg-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/16 23:59 유지 · '1등급 생 칼집 삼겹살 구이용 1kg' 23,400원(재고 1,713) · 농축산물 할인지원 20% 쿠폰 → 17,780원",
    "baby-sanghamokjang-organic-cheese-80-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/15 23:59 유지 · 4단계 옵션 모두 28,500원(재고 195~547) · 톡채널친구 100원 쿠폰 → 28,400원",
    "living-jbetters-micro-toothbrush-16-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/12 23:59 유지 · '미세모 칫솔 8+8(총16개)' 8,900원(재고 2,755) · 100원 쿠폰 → 8,800원",
    "kitchen-glasswit-meal-prep-8p-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/7 17:00~12/14 16:59 유지 · '01.8P 풀세트' 28,900원(재고 3,627) · 톡딜위크 5% 쿠폰까지 27,360원",
    "food-mealkit-jangsoonfeel-yukgaejang-8-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/14 16:59 유지 · '가마솥 600g 육개장 8봉' 22,900원(재고 16,012) · 톡딜위크 5% 쿠폰까지 21,750원",
    "food-frozen-bibigo-dumpling-10-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/12 23:59 유지 · 10봉 옵션 29,900원(재고 3,275~3,994) · CJ 톡채널친구 1,000원 쿠폰 → 28,900원(5% 쿠폰까지 27,450원)",
    "food-fresh-beef-la-galbi-1kg-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/9 17:00~12/12 23:59 유지 · '양념LA갈비 500g 2팩(1kg)' 24,900원(재고 16,264) · 500원 쿠폰 → 24,400원(5% 쿠폰까지 23,180원)",
    "food-canned-sesame-oil-350x2-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '1. 착한 참기름 X 2병' 13,900원(재고 99,087) · 톡채널친구 100원 쿠폰 → 13,800원",
    "baby-brown-wipes-khaki-70x20-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '1.카키 레드에디션 70매 캡 10+10팩' 39,800원(재고 9,220) · 톡딜위크 5% 쿠폰 1,990원 → 37,810원",
    "food-mealkit-samihun-galbitang-7-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '한끼 갈비탕 7팩' 51,000원(재고 8,872) · 톡딜위크 5% 쿠폰 2,550원 + 톡채널친구 100원 → 48,350원",
    "food-mealkit-chuncheon-dakgalbi-4-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '[1] 우리집 왕 닭갈비 750G X 4팩' 22,900원(재고 98,052) · 톡딜위크 5% 쿠폰 1,140원 + 100원 → 21,660원",
    "food-mealkit-raymondkim-doganitang-8-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '도가니탕의 정석 500g*8팩' 18,900원(재고 2,354) · 톡채널친구 500원 쿠폰 → 18,400원",
    "food-frozen-oban-hotdog-30-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/15 23:59 유지 · '1) 크런치 15개+찰 15개' 26,900원(재고 6,272) · 핫도그 1,000원 쿠폰 + 톡딜위크 5% 1,300원 → 24,600원",
    "food-mealkit-tteokbokki-factory-5-kakao":
        "12/12 07:4x 재확인: 판매중 · 톡딜 12/10 17:00~12/13 23:59 유지 · '01. [보통맛] 떡볶이 5팩(소스포함)' 12,900원(재고 54,364) · 600원 쿠폰 → 12,300원",
}

REMOVED = [
    {
        "id": "living-soonsoap-dish-soap-1_6l-x4-kakao",
        "title": "순샘 구연산 주방세제 1.6L×4개 (자몽·피톤치드·레몬·오렌지 택1)",
        "mall": "카카오 톡딜",
        "price": 11900,
        "prevPrice": 11900,
        "listedPrice": 11900,
        "currentPrice": 13900,
        "reason": "특가 종료·가격 인상: 12/12 07:4x 상품 API 확인 — 톡딜 상태 AFTER_SALE(12/8 17:00~12/11 23:59 기간 만료), 현재 13,900원으로 복귀(직전 11,900원). 2,000원 올라 제외",
        "removedAt": NOW,
        "url": "https://store.kakao.com/akmall/products/652718346",
    },
    {
        "id": "food-beef-soup-kurly-300",
        "title": "[KF365] 1+ 한우 국거리 300g (냉장)",
        "mall": "컬리",
        "price": 12500,
        "prevPrice": 12500,
        "listedPrice": 12500,
        "currentPrice": 16470,
        "reason": "가격 인상: 12/12 07:5x 컬리 상품페이지 확인 — 동일 상품([KF365] 1+ 한우 국거리 300g 냉장) 판매가 16,470원(재고 있음)으로 직전 확인가 12,500원보다 3,970원(31.8%) 올라 제외",
        "removedAt": NOW,
        "url": "https://www.kurly.com/goods/5103617",
    },
    {
        "id": "fashion-uniqlo-pufftech-vest-487348",
        "title": "유니클로 남성 PUFFTECH 베스트 (S~4XL)",
        "mall": "유니클로",
        "price": 59900,
        "prevPrice": 59900,
        "listedPrice": 59900,
        "currentPrice": 69900,
        "reason": "가격 인상: 12/12 07:5x 유니클로 상품페이지(젠더리스 PUFFTECH베스트 E487348) 확인 — 표시가 69,900원(재고 있음)으로 직전 확인가 59,900원보다 10,000원 올라 제외. 기간한정가 종료로 보임",
        "removedAt": NOW,
        "url": "https://www.uniqlo.com/kr/ko/products/E487348-000/00",
    },
]

WIKI_NOTE = (
    "12.12 07:20 업데이트분 199건(쿠팡·토스쇼핑)을 --refresh 전수 재수집해 30일 가격 기록까지 반영. "
    "30일 평균가보다 싼 상품만 채택(평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려). 반려동물·전처리 채소·도서·음반·여행은 제외."
)

KAKAO_NOTE = (
    "12/12 07:44~07:52 상품 상세·옵션·재고·쿠폰·최대할인 API로 기존 16건 전수 재확인 — 유지 15건, 종료·인상 1건 제외. "
    "순샘 구연산 주방세제 1.6L×4는 톡딜 종료(AFTER_SALE)로 11,900→13,900원 인상 → 제외. "
    "톡딜위크 장바구니 쿠폰(5% 2만원↑ 최대 2천원 / 7% 10만원↑ 최대 7만원)은 오늘 16:59까지 유효하며 사미헌 48,350·닭갈비 21,660·브라운 37,810·글라스윗 27,360·LA갈비 23,180·비비고 27,450·올반 24,600 등에 반영. "
    "오늘 23:59에 끝나는 잘풀리는집·제이베럴즈·비비고·LA갈비와 신규 육즙팡·백명란젓은 오늘 안에 구매해야 한다. "
    "신규 3건: 블루나 더퍼스트 블루 70매 10팩 10,700(에누리 21,060 대비 49.2% 저렴) · 사조오양 육즙팡 통그릴후랑크 70g 20개 15,900(에누리 19,280 대비 17.5%) · 밥도둑 백명란젓 파지 400g 8,900(에누리 최저 13,440 대비 33.8%). "
    "시세 대조 탈락: CJ 햇반 작은공기 130g 24개 22,900(에누리 백미 130g 24개 21,840보다 비쌈) · 베베숲 위드그린 20+4팩 29,990(에누리 20팩 29,990과 동일가) · 프링글스 9캔 16,800(에누리 6캔 11,670 환산 17,505으로 4% 차) · 하겐다즈 파인트 3개 27,900(에누리 29,670으로 5.9% 차) · 스파클 500ml 100병 16,900(에누리 17,280으로 2.2% 차) · 대추방울토마토 2kg 11,900(에누리 최저 6,480보다 비쌈) · 다우니 1L×5 28,700(에누리 1L 4,270보다 비쌈) · 고메 소바바 6팩 33,900(구성 중량 240~380g 혼합으로 375g 단가 대조 불가)."
)

COUPANG_NOTE = (
    "12/12 07:5x 쿠팡 상품 페이지 직접 접속 403(Access Denied) 지속 — 직전 확인가 유지. "
    "쿠팡 딜은 hotdeal.wiki 수집분(30일 최저·평균·최고가 포함)으로만 반영했다."
)

ENURI_NOTE = (
    "12/12 07:5x 카카오 톡딜 신규 후보 15종(블루나 물티슈·육즙팡 후랑크·백명란젓 파지·햇반 130g·베베숲 위드그린·프링글스·하겐다즈·"
    "스파클 생수·대추방울토마토·다우니 유연제·고메 소바바·삼립호빵·애사비·스웰데이 장갑·총각김치)의 동일 규격 최저가를 대조해 "
    "3건(블루나·육즙팡·백명란젓)만 채택, 나머지는 가격 차 미미·구성 대조 불가·시세보다 비싼 이유로 제외."
)


def main():
    with open(DEALS, encoding="utf-8") as fh:
        data = json.load(fh)

    removed_ids = {row["id"] for row in REMOVED}
    kept = []
    removed_now = []
    for deal in data["deals"]:
        if deal["id"] in removed_ids:
            removed_now.append(deal)
            continue
        kept.append(deal)
    print("제외 %d건: %s" % (len(removed_now), ", ".join(d["id"] for d in removed_now)))
    data["deals"] = kept

    removed_list = data.setdefault("removedDeals", [])
    existing = {row.get("id") for row in removed_list}
    for row in REMOVED:
        if row["id"] not in existing:
            removed_list.append(row)

    ids = {d["id"] for d in data["deals"]}
    added = 0
    for deal in NEW:
        if deal["id"] in ids:
            continue
        data["deals"].append(deal)
        added += 1
    print("신규 추가 %d건" % added)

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
        elif mall == "쿠팡":
            check.update(status="확인 실패", checkedAt=NOW, note=COUPANG_NOTE)
        elif mall == "에누리":
            check.update(status="특가 발견", checkedAt=NOW, note=ENURI_NOTE)
        elif mall == "오늘의집":
            check.update(status="확인 실패", checkedAt=NOW,
                         note="12/12 07:5x 상품 페이지 직접 접속 403(curl 봇 차단) — 12/01 확인가 9건 유지.")
        elif mall == "지마켓":
            check.update(status="확인 실패", checkedAt=NOW,
                         note="12/12 07:5x 상품 페이지 직접 접속 403 지속 — 11/29 확인가(사과 5kg 13,580원)·11/25 확인가(아기물티슈 16,900원) 유지.")
        elif mall == "무신사":
            check.update(status="확인 실패", checkedAt=NOW,
                         note="12/12 07:5x 403 — 매일바이오 그릭요거트 6개 17,040원(12/01 확인가) 유지.")
        elif mall == "컬리":
            check.update(status="확인했으나 해당 특가 없음", checkedAt=NOW,
                         note="12/12 07:5x 상품페이지 확인 — 한우 국거리 300g 16,470원으로 인상(직전 12,500원) → 등록 딜 제외, 새 특가 없음.")
        elif mall == "유니클로":
            check.update(status="확인했으나 해당 특가 없음", checkedAt=NOW,
                         note="12/12 07:5x 제품 페이지 확인 — 젠더리스 PUFFTECH베스트 69,900원(재고 있음)으로 인상(직전 59,900원) → 등록 딜 제외.")

    text = json.dumps(data, ensure_ascii=False, indent=1)
    with open(DEALS, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("deals.json 갱신:", len(data["deals"]), "건 · removedDeals", len(removed_list), "건")


if __name__ == "__main__":
    main()
