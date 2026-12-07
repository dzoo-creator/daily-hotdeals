#!/usr/bin/env python3
"""12/07 점심 직접 검증 딜 반영: 기존 카카오 톡딜 8건 재확인 + 신규 1건 추가 + mallChecks 갱신."""
import datetime as dt
import json
import os

from scripts.build_deals import assert_no_personal_info

ROOT = os.path.dirname(os.path.abspath(__file__))
DEALS = os.path.join(ROOT, "deals.json")
KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
STAMP = "12/07 12:2x~12:3x"

with open(DEALS, encoding="utf-8") as fh:
    data = json.load(fh)

deals = data["deals"]

RECHECK = {
    "food-canned-gochugaru-jeollayouth-1kg-kakao": (
        "12/07 12:2x 상품페이지 재확인: 정가 30,900원 · 톡딜가 20,900원(굵은가루 1kg) 그대로 · 최대혜택가 20,800원(100원 쿠폰 D-3) · "
        "톡딜 12/6 17:00~12/9 23:59 · 주문중 602건 · 누적 41,761 · 식품 BEST"),
    "food-fresh-gouran-daeran-30x2-kakao": (
        "12/07 12:2x 상품페이지 재확인: 정가 26,900원 · 톡딜가 16,900원(대란 30구×2판) · 최대혜택가 16,800원 그대로 · "
        "톡딜 12/6 17:00~12/9 23:59 · 주문중 2,147건 · 누적 27,581 · 식품 랭킹 2위"),
    "food-canned-yangmo-yechon-kimchi-5kg-kakao": (
        "12/07 12:2x 재확인: 톡딜가 15,900원 그대로 · 오늘(12/7) 23:59 톡딜 종료 · 1판 구성 무료배송 · 리뷰 120건"),
    "food-canned-gwonseobang-dol-kimjaban-40x10-kakao": (
        "12/07 12:2x 재확인: 톡딜가 10,900원 + 500원 쿠폰 = 10,400원 그대로 · 주문중 2,925건 · 톡딜 12/5 17:00~12/8 23:59"),
    "living-3m-corn-scrubber-12-kakao": (
        "12/07 12:2x 재확인: 톡딜가 15,900원 그대로 · 12/5~8 구매 사은품 증정 유효 · 톡딜 12/5 17:00~12/8 23:59"),
    "baby-cheese-debinci-organic-10x10-kakao": (
        "12/07 12:2x 재확인: 톡딜가 30,900원 · 최대혜택가 30,800원 그대로 · 톡딜 12/4 17:00~12/8 23:59"),
    "food-canned-dongwon-chamchiaek-jin-900x2-kakao": (
        "12/07 12:2x 재확인: 톡딜가 10,900원 · 최대혜택가 9,810원(동원쎈딜 쿠폰) 그대로, 톡딜 오늘 23:59 종료"),
    "food-canned-grilly-buerst-500x3-kakao": (
        "12/07 12:2x 재확인: 톡딜가 17,900원 · 최대혜택가 16,110원 그대로, 톡딜 오늘 23:59 종료"),
}

for d in deals:
    line = RECHECK.get(d.get("id"))
    if line:
        refs = d.setdefault("refs", [])
        if line not in refs:
            refs.append(line)

new_deal = {
    "id": "living-izone-steam-eyemask-40-kakao",
    "category": "living",
    "subCategory": None,
    "mall": "카카오 톡딜",
    "tag": "아이즈온 스팀 아이마스크 10매입 2+2 (총 40매) 9,900원 · 무료배송",
    "title": "6가지향 마음대로 2+2 아이즈온 스팀 아이마스크 10매입 꿀잠 온열안대 (총 40매)",
    "price": 9900,
    "priceText": "9,900원",
    "unit": "10매입×4 = 총 40매 (1매당 248원)",
    "was": "정가 14,800원 → 톡딜가 9,900원(33% 할인)",
    "refs": [
        ("카카오 스토어 상품페이지 12/07 12:3x 확인: 정가 14,800원 · 톡딜가 9,900원 · 최대혜택가 8,910원(장바구니 990원 할인쿠폰, D-3) · "
         "옵션 01.아이마스크 10매입 2+2(총 40매) 9,900원 · 향 6종 중 2종 선택 · 무료배송(제주 3,000원·도서 6,000원 추가) · "
         "지금 결제 시 12/10(목) 도착(확률 100%) · 톡딜 12/6 17:00~12/9 23:59 · 리뷰 892건 · 주문중 2,532건 · 누적구매 50,728 · 생활 랭킹 2위"),
        ("에누리 12/07 동일 구성(2+2 총 40매) 최저가: 13,140원(KB카드 12,490원) · 13,180원 · 17,840원 → "
         "톡딜 9,900원이 최저가보다 3,240원(25%) 저렴, 1매당 248원 vs 최저가 329원"),
    ],
    "saving": "에누리 동일 구성 최저 13,140원보다 3,240원(25%) 저렴 · 장바구니 990원 쿠폰 적용 시 8,910원으로 4,230원(32%) 저렴",
    "shipping": "무료배송 · 12/10(목) 도착 예정 · 톡딜 12/6 17:00 ~ 12/9 23:59 · 제주 3,000원·도서 6,000원 추가",
    "note": "아이즈온 스팀 아이마스크(꿀잠 온열안대) 10매입 2+2 구성 · 향 6종 중 2종 선택 · 겨울철 눈 피로·수면용 · 생활 랭킹 2위 · 리뷰 892건",
    "how_to": "상품페이지에서 '01. 아이마스크 10매입 2+2(총 40매)' 9,900원 선택 → 향 2종 선택 → 장바구니에서 990원 할인쿠폰 받으면 8,910원",
    "coupon_links": [],
    "url": "https://store.kakao.com/airblanc/products/516637799",
    "linkLabel": "카카오 톡딜에서 구매",
    "linkType": "product",
    "priceCondition": "아이마스크 10매입 2+2 (총 40매) 9,900원 (무료배송)",
    "priceOffers": [
        {"mall": "에누리(2+2 총 40매 최저)", "price": 13140, "condition": "무료배송 최저가(KB카드 12,490원)", "checkedOn": "2026-12-07"},
        {"mall": "에누리(2+2 총 40매)", "price": 13180, "condition": "무료배송", "checkedOn": "2026-12-07"},
        {"mall": "에누리(2+2 총 40매)", "price": 17840, "condition": "무료배송", "checkedOn": "2026-12-07"},
    ],
    "shippingCost": 0,
    "endsAt": "2026-12-09T23:59:00+09:00",
    "image": ("https://st.kakaocdn.net/thumb/C375x375.fjpg/?fname=https%3A%2F%2Fst.kakaocdn.net%2Fshoppingstore%2Fproduct%2F"
              "20261204160113_1c4b93a9aa8f4f7e82cf9f6a918bd75b.png"),
}

# 새 딜은 기존 직접 검증분 맨 앞에 넣는다.
existing = [d for d in deals if d.get("id") != new_deal["id"]]
data["deals"] = [new_deal] + existing

data["mallChecks"] = [
    {
        "mall": "hotdeal.wiki",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": ("12.07 12:03 업데이트분 212건(쿠팡·토스쇼핑)을 --refresh --with-details로 다시 수집해 30일 가격 기록까지 반영. "
                 "30일 평균가보다 싼 113건만 채택(12/07 아침 104건 → 113건). 반려동물·전처리 채소·도서·음반·여행은 제외."),
    },
    {
        "mall": "카카오 톡딜",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": ("12/07 12:2x~12:3x 상품페이지 직접 확인. ① 기존 8건 모두 판매중·동일가(고춧가루 20,900 · 구운란 16,900 · 예천김치 15,900 · "
                 "권서방 김자반 10,400 · 3M 수세미 15,900 · 드빈치 아기치즈 30,900 · 참치액 9,810 · 그릴리 16,110). "
                 "② 오늘 23:59 마감: 예천 김치·참치액·그릴리, 12/8 마감: 권서방·3M·드빈치, 12/9 마감: 고춧가루·구운란. "
                 "③ 신규 1건 추가: 아이즈온 스팀 아이마스크 10매입 2+2(총 40매) 9,900원(에누리 동일 구성 최저 13,140원보다 25% 저렴, 쿠폰 시 8,910원). "
                 "④ 시세 대조 탈락: 부산 꼬치어묵 30개입 10,900원(에누리 최저 10,830원) · 해남 꿀고구마 5kg 14,900원(에누리 8,090원~) · "
                 "펩시 제로라임 355ml 24캔 16,500원(에누리 13,510원) · 어묵탕 230g 3,900원(에누리 최저 3,740원) · 제주 흙당근 3kg 11,900원(에누리 7,280원~) · "
                 "모둠순대 400g 1+1 12,900원(에누리 400g 5,453원~) · 롤유부초밥 254g 2+2 14,310원(에누리 400g 환산 12,800원~) · "
                 "양반 100밥 36개 25,560원(보유 쿠팡 양반 현미밥 48개 31,200원=개당 650원보다 비쌈) · "
                 "교동식 차돌짬뽕 400g 4팩 18,900원(에누리 최저 19,630원 대비 4%로 근소) · 냉동 블루베리 2kg 24,900원(에누리 15,210원~)."),
    },
    {
        "mall": "쿠팡",
        "status": "확인 실패",
        "checkedAt": NOW,
        "note": ("12/07 12:2x 직접 접속 'Access Denied(403)'로 차단 — 시세는 에누리 최저가 표기로 대조. "
                 "hotdeal.wiki 수집분의 쿠팡 딜(30일 최저·평균·최고가 포함)은 정상 반영."),
    },
    {
        "mall": "지마켓",
        "status": "확인 실패",
        "checkedAt": NOW,
        "note": "봇 확인 화면으로 가격 확인 불가 — 11/29 확인가(사과 5kg 13,580원) 유지. 12/07 시세 대조에는 쓰지 않음.",
    },
    {
        "mall": "옥션",
        "status": "확인했으나 해당 특가 없음",
        "checkedAt": NOW,
        "note": "11/30 확인 결과 유지(등록 딜 없음).",
    },
    {
        "mall": "오늘의집",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": "12/07 점심 직접 재확인 없음 — 12/01 12:19 확인가(발매트 9,900원 포함 9건) 유지.",
    },
    {
        "mall": "컬리",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": "12/07 점심 직접 재확인 없음 — 12/01 12:19 확인가(KF365 한우 국거리 300g 12,500원) 유지.",
    },
    {
        "mall": "11번가",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": "12/07 점심 직접 재확인 없음 — 김자반 시세 12,900원(9월) 인용.",
    },
    {
        "mall": "SSG닷컴",
        "status": "확인했으나 해당 특가 없음",
        "checkedAt": NOW,
        "note": "11/30 07:47 확인 결과 유지(등록 딜 없음).",
    },
    {
        "mall": "네이버쇼핑",
        "status": "확인 실패",
        "checkedAt": NOW,
        "note": "로그인 요구·자동화 차단으로 직접 확인 불가 — 12/07 시세는 에누리 최저가로 대조.",
    },
    {
        "mall": "에누리",
        "status": "특가 발견",
        "checkedAt": NOW,
        "note": ("12/07 갱신 최저가 직접 확인 — 아이즈온 2+2 스팀 아이마스크 총 40매 13,140원 · 꼬치어묵 30개입 10,830원 · "
                 "꿀고구마 5kg 8,090원~ · 펩시 제로라임 355ml 24캔 13,510원 · 어묵탕 230g 3,740원 · 흙당근 3kg 7,280원~ · "
                 "교동식 차돌짬뽕 400g 4팩 19,630원(이상 탈락 판정 근거) · '아이즈온 2+2 40매' 채택 근거."),
    },
]
data["checkedAt"] = NOW

assert_no_personal_info(data)

with open(DEALS, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

print("직접 검증 %d건 (신규 1, 재확인 8), removedDeals %d" % (len(data["deals"]), len(data.get("removedDeals", []))))
