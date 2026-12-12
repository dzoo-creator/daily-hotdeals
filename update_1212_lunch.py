#!/usr/bin/env python3
"""12/12 점심: 카카오 톡딜 기존 18건 전수 재확인 + 신규 3건 추가 + mallChecks 갱신."""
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
        "id": "food-mealkit-hadong-jaecheopguk-5-kakao",
        "category": "food",
        "subCategory": "mealkit",
        "mall": "카카오 톡딜",
        "tag": "하동 재첩국 320g 5팩 16,900원 · 팩당 3,380원 · 무료배송 · 12/14 23:59 마감",
        "title": "하동 섬진강 재첩국 320g 5팩 (20년 전통 조리법)",
        "price": 16900,
        "priceText": "16,900원",
        "unit": "320g×5팩 (팩당 3,380원 · 100g당 1,056원)",
        "was": "정가 49,900원 → 톡딜가 16,900원(66% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/12 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/11 17:00~12/14 23:59 · 옵션 '하동 섬진강 재첩국 320g*5팩' 16,900원(재고 97,156) · 무료배송 · 리뷰 116건·긍정 98%",
            "쿠폰 12/12 12:2x 기준: 상품 쿠폰 없음(톡딜가 16,900원이 최종 결제가)",
            "에누리 12/12 동일 상품(지구마을 하동 섬진강 속편한 재첩국 320g×5팩) 최저 18,140원(9몰) → 톡딜 16,900원이 1,240원(6.8%) 저렴",
            "같은 페이지 10팩 구성은 28,900원(팩당 2,890원)",
        ],
        "saving": "에누리 동일 320g×5팩 최저 18,140원(9몰)보다 1,240원(6.8%) 저렴",
        "shipping": "무료배송 · 톡딜 12/11 17:00 ~ 12/14 23:59",
        "note": "하동산 재첩 · 320g×5팩 · 실온 보관 간편식",
        "how_to": "옵션 '하동 섬진강 재첩국 320g*5팩' 선택 → 16,900원 무료배송 (12/14 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/ham00/products/750057242",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "320g×5팩 16,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(하동 섬진강 속편한 재첩국 320g×5팩)", "price": 18140,
             "condition": "9몰 · 배송비 포함 · 동일 구성", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20260609151550_4b4a2990e8814eb8a67a9a0b4e044756.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "food-drink-starbucks-dolce-capsule-5box-kakao",
        "category": "food",
        "subCategory": "drink",
        "mall": "카카오 톡딜",
        "tag": "스타벅스 돌체구스토 캡슐 12P 3+2박스 39,900원 · 캡슐당 665원 · 무료배송 · 12/14 23:59 마감",
        "title": "스타벅스 돌체구스토 캡슐커피 12P 3+2박스 (총 5박스·60캡슐)",
        "price": 39900,
        "priceText": "39,900원",
        "unit": "12캡슐×5박스 = 60캡슐 (캡슐당 665원)",
        "was": "정가 59,900원 → 톡딜가 39,900원(33% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/12 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/11 17:00~12/14 23:59 · 옵션 '스벅 하우스블렌드 12P×3BOX' + '하우스블렌드 12P×2BOX' 39,900원(재고 71) · 무료배송(제주 4,000원) · 리뷰 4,812건·긍정 99%",
            "상품명에 '신세계상품권 1만원권 증정' 표기 · 2세트 구매 시 커피머신 증정(한정수량)",
            "쿠폰 12/12 12:2x 기준: 톡딜위크 5% 장바구니 쿠폰(2만원 이상·최대 2,000원, 12/12 16:59까지) 적용 시 37,900원",
            "에누리 12/12 동일 캡슐(스타벅스 하우스블렌드 by 돌체구스토 12입×3박스) 최저 26,480원(2몰) → 5박스 환산 44,133원. 톡딜 39,900원은 4,233원(9.6%) 저렴(캡슐당 665원, 에누리 환산 736원)",
        ],
        "saving": "에누리 3박스 26,480원 기준 5박스 환산 44,133원보다 4,233원(9.6%) 저렴 · 상품권 1만원권 별도",
        "shipping": "무료배송 · 톡딜 12/11 17:00 ~ 12/14 23:59 · 제주 4,000원 추가",
        "note": "12P 3박스+2박스 구성 · 맛 12종 중 3BOX·2BOX 각각 선택",
        "how_to": "3BOX 옵션 선택 후 2BOX 맛 선택 → 39,900원. '쿠폰 받기'로 톡딜위크 5% 장바구니 쿠폰(2만원 이상·최대 2,000원) 적용 시 37,900원 (12/12 16:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/sedam01/products/97156248",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "12P×5박스(60캡슐) 39,900원 (무료배송) · 5% 장바구니 쿠폰 적용 시 37,900원",
        "priceOffers": [
            {"mall": "에누리 최저(스타벅스 하우스블렌드 돌체구스토 12입×3박스)", "price": 26480,
             "condition": "2몰 · 5박스 환산 44,133원", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261207140746_c25f219dd49f4298872d72a5405013ea.jpg",
        "checkedOn": TODAY,
    },
    {
        "id": "baby-lamaze-washable-caterpillar-kakao",
        "category": "baby",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "라마즈 워셔블 뮤지컬 자극 애벌레 27,900원 · 무료배송 · 12/14 16:59 마감",
        "title": "라마즈 워셔블 뮤지컬 자극 애벌레 인형 (노랑·핑크 택1)",
        "price": 27900,
        "priceText": "27,900원",
        "unit": "애벌레 인형 1개 (노랑·핑크 중 택1)",
        "was": "정가 99,000원 → 톡딜가 27,900원(72% 할인)",
        "refs": [
            "카카오 상품 상세·옵션·쿠폰 API 12/12 12:2x 확인: 판매중(ON_SALE) · 톡딜 12/11 17:00~12/14 16:59 · 옵션 '01_워셔블 뮤지컬자극애벌레 노랑' 27,900원(재고 8,108)·핑크 27,900원(재고 313) · 무료배송(제주 3,000원) · 리뷰 202건·긍정 99%",
            "쿠폰 12/12 12:2x 기준: 톡딜위크 5% 장바구니 쿠폰(2만원 이상·최대 2,000원) 적용 시 26,500원 (12/12 16:59까지)",
            "에누리 12/12 동일 상품(라마즈 뮤지컬 자극 애벌레 인형) 최저 34,900원(5몰) → 톡딜 27,900원이 7,000원(20.1%) 저렴",
        ],
        "saving": "에누리 동일 상품 최저 34,900원(5몰)보다 7,000원(20.1%) 저렴 · 세탁 가능(워셔블)",
        "shipping": "무료배송 · 톡딜 12/11 17:00 ~ 12/14 16:59 · 제주 3,000원 추가",
        "note": "워셔블 뮤지컬 자극 애벌레 · 노랑/핑크 택1 · 선물세트 구성은 49,900원부터",
        "how_to": "옵션 '01_워셔블 뮤지컬자극애벌레 노랑'(또는 핑크) 선택 → 27,900원. 톡딜위크 5% 쿠폰 적용 시 26,500원 (12/12 16:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/zambus/products/43640635",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "애벌레 인형 1개 27,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(라마즈 뮤지컬 자극 애벌레 인형)", "price": 34900,
             "condition": "5몰 · 배송비 포함 · 동일 상품", "checkedOn": TODAY},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T16:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261209142657_94eb003964604db28ce3cc02aa2ff8ce.png",
        "checkedOn": TODAY,
    },
]

RECHECK = {
    'living-jalpoolriji-toilet-paper-60roll-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '1.잘풀리는집 명작순수 30M 30롤 2팩' 29,700원(재고 1,967) · 1,000원 쿠폰 → 28,700원",
    'food-fresh-dodram-samgyeop-1kg-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/16 23:59 유지 · '01. 1등급 생 칼집 삼겹살 구이용 1kg' 23,400원(재고 1,330) · 농축산물 할인지원 20% 쿠폰 적용가 17,780원 유지",
    'baby-sanghamokjang-organic-cheese-80-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/15 23:59 유지 · '상하목장 유기농 첫치즈 170g 80매' 28,500원 · 카드가 28,500원 유지",
    'living-jbetters-micro-toothbrush-16-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '미세모 칫솔 8+8 (총16개)' 8,900원 · 카드가 8,900원 유지",
    'kitchen-glasswit-meal-prep-8p-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/7 17:00~12/14 16:59 유지 · '01.8P 풀세트(400 6p+1L냄비+찜기)' 28,900원 · 카드가 28,900원 유지",
    'food-mealkit-jangsoonfeel-yukgaejang-8-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/14 16:59 유지 · '장순필 가마솥 600g 육개장 8봉' 22,900원(재고 15,929) · 카드가 22,900원 유지",
    'food-frozen-bibigo-dumpling-10-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '①왕교자/김치+찐만두3종 각2봉(총10봉)' 29,900원(재고 3,395) · 1,000원 쿠폰 → 28,900원",
    'food-fresh-beef-la-galbi-1kg-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '양념LA갈비 500g 2팩 (1kg)' 24,900원(재고 16,231) · 500원 쿠폰 → 24,400원",
    'food-canned-sesame-oil-350x2-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '1. 착한 참기름 X 2병' 13,900원 · 카드가 13,900원 유지",
    'baby-brown-wipes-khaki-70x20-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '1.카키 레드에디션 70매 캡 10+10팩' 39,800원 · 카드가 37,810원 유지",
    'food-mealkit-samihun-galbitang-7-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '한끼 갈비탕 7팩(1팩 700g)' 51,000원 · 카드가 48,350원 유지",
    'food-mealkit-chuncheon-dakgalbi-4-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '[1]우리집 왕 닭갈비 750G X 4팩❤️' 22,900원 · 카드가 21,660원 유지",
    'food-mealkit-raymondkim-doganitang-8-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '도가니탕의 정석500g * 8팩' 18,900원(재고 2,201) · 500원 쿠폰 → 18,400원",
    'food-frozen-oban-hotdog-30-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/15 23:59 유지 · '1) 크런치 15개+찰 15개' 26,900원 · 카드가 24,600원 유지",
    'food-mealkit-tteokbokki-factory-5-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/10 17:00~12/13 23:59 유지 · '01. [보통맛] 떡볶이 5팩 (소스포함)' 12,900원(재고 54,324) · 600원 쿠폰 → 12,300원",
    'baby-bluna-wipes-70x10-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/11 17:00~12/14 23:59 유지 · 'a.블루나 블루 70평량, 70매*10팩' 10,800원(재고 4,825) · 100원 쿠폰 → 10,700원",
    'food-canned-yukjeupang-frank-70x20-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '01. 육즙팡 통그릴후랑크 70g 20개' 15,900원(재고 9,590) · 카드가 15,900원 유지",
    'food-canned-baekmyeongran-paji-400-kakao':
        "12/12 12:3x 재확인: 판매중(ON_SALE) · 톡딜 12/9 17:00~12/12 23:59 유지 · '백명란젓 파지 400g' 9,500원(재고 9,326) · 600원 쿠폰 → 8,900원",
}

KAKAO_NOTE = (
    "12/12 12:2x~12:3x 상품 상세·옵션 재고·최대할인 API로 기존 18건 전수 재확인 — 유지 18건, 종료·품절·가격 인상 0건. "
    "오늘 23:59 마감: 잘풀리는집·제이베럴즈·비비고·LA갈비·육즙팡·백명란젓 · 16:59 마감: 글라스윗·장순필. "
    "신규 3건: 하동 섬진강 재첩국 320g 5팩 16,900(에누리 18,140 대비 6.8% 저렴) · 스타벅스 돌체구스토 캡슐 12P 3+2박스 39,900(에누리 3박스 26,480의 5박스 환산 44,133 대비 9.6%) · 라마즈 워셔블 뮤지컬 자극 애벌레 27,900(에누리 34,900 대비 20.1%). "
    "시세 대조 탈락: 제주 타이벡 감귤 4.5kg 로얄과 13,900(에누리 자연맛남 로얄과 4.5kg 10,355·유수담 10,420보다 비쌈) · 무항생제 유정란 40구 최대혜택 19,850(에누리 최저 20,260으로 차이 2% 미만) · 노르웨이 생연어 필렛 1kg 33,900(에누리 34,520, 1.8% 차) · 봄동 김치 2kg 14,500(에누리 9,010~13,490보다 비쌈) · 화순 시래기국 530g 4팩 15,900(에누리 5팩 18,930 = 팩당 3,786원보다 팩당 3,975원으로 비쌈) · 삼립 호빵네빵 2박스+1 22,900(에누리 2박스 19,680) · 쿤달 샴푸 1058ml 2개+700ml 32,500(에누리 2개 28,500) · 1++ 한우 모둠구이 600g 48,400(에누리 34,510~35,870보다 비쌈)."
)

WIKI_NOTE = (
    "12.12 12:09 업데이트분 193건(쿠팡·토스쇼핑)을 --refresh 전수 재수집해 30일 가격 기록까지 반영. "
    "30일 평균가보다 싼 상품만 채택(평균가 초과·평점 4.0 미만·카테고리/품목 제외는 자동 반려). 반려동물·전처리 채소·도서·음반·여행은 제외."
)

COUPANG_NOTE = (
    "12/12 12:2x 쿠팡 상품 페이지 직접 접속 403(Access Denied) — 직전 확인가 유지. "
    "쿠팡 딜은 hotdeal.wiki 수집분(30일 최저·평균·최고가 포함)으로만 반영했다."
)


def main():
    with open(DEALS, encoding="utf-8") as fh:
        data = json.load(fh)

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
        elif mall in ("쿠팡", "오늘의집", "지마켓", "무신사"):
            check.update(status="확인 실패", checkedAt=NOW,
                         note=("12/12 12:2x %s 상품 페이지 직접 접속 403(curl 봇 차단) — 직전 확인가 유지." % mall))

    with open(DEALS, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("신규 추가 %d건 · deals.json %d건" % (added, len(data["deals"])))


if __name__ == "__main__":
    main()
