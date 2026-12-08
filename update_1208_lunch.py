#!/usr/bin/env python3
"""12/08 점심 실행: 카카오 톡딜 재검증 결과 반영 + 신규 1건(3M 스카치 박스테이프) 추가 + mallChecks 갱신."""
import datetime as dt
import json

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
DEALS = "deals.json"

with open(DEALS, encoding="utf-8") as fh:
    data = json.load(fh)

# --- 1) 기존 카카오 톡딜 9건 재확인 결과(12/08 12:1x 상품 상세 API 직접 확인) ---
RECHECK = {
    "living-izone-steam-eyemask-40-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 9,900원 동일 · 톡딜 12/6 17:00~12/9 23:59 유효 · 장바구니 990원 쿠폰(D-2) 적용 시 8,910원",
    "food-canned-gochugaru-jeollayouth-1kg-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 20,900원 동일 · 톡딜 12/6 17:00~12/9 23:59 · 100원 쿠폰 → 20,800원",
    "food-fresh-gouran-daeran-30x2-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 16,900원 동일 · 톡딜 12/6 17:00~12/9 23:59 · 100원 쿠폰 → 16,800원",
    "food-canned-gwonseobang-dol-kimjaban-40x10-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 10,900원 + 플친 500원 쿠폰 = 10,400원 동일 · 톡딜 12/8 23:59 종료",
    "living-3m-corn-scrubber-12-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 15,900원 동일 · 추가 쿠폰 없음 · 톡딜 12/8 23:59 종료",
    "baby-cheese-debinci-organic-10x10-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 30,900원 동일 · 100원 쿠폰 → 30,800원 · 톡딜 12/8 23:59 종료",
    "food-mealkit-cheongdamok-hanwoo-sagol-10-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 12,900원 동일 · 100원 쿠폰 → 12,800원 · 톡딜 12/8 23:59 종료",
    "food-canned-sanjimyeongin-nurungji-2kg-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 10,900원 동일 · 100원 쿠폰 → 10,800원 · 톡딜 12/8 23:59 종료",
    "living-vaseline-bodylotion-1000x2-handcream-kakao":
        "카카오 상품 상세 12/08 12:13 재확인: 판매중(ON_SALE) · 톡딜가 13,900원 동일 · 100원 쿠폰 → 13,800원 · 톡딜 12/8 23:59 종료",
}

TODAY_END = " · 오늘(12/8) 23:59 종료"

for deal in data["deals"]:
    line = RECHECK.get(deal.get("id"))
    if not line:
        continue
    refs = deal.setdefault("refs", [])
    if line not in refs:
        refs.append(line)
    if deal.get("endsAt", "").startswith("2026-12-08") and "오늘(12/8) 23:59 종료" not in (deal.get("shipping") or ""):
        deal["shipping"] = (deal.get("shipping") or "") + TODAY_END
    deal["checkedOn"] = "2026-12-08"

# --- 2) 신규 1건: 3M 스카치 포장용 박스테이프 기획세트(8롤+디스펜서) ---
NEW = {
    "id": "living-3m-scotch-box-tape-8-roll-kakao",
    "category": "living",
    "subCategory": None,
    "mall": "카카오 톡딜",
    "tag": "8롤+디스펜서 8,900원 · 무료배송 · 오늘 23:59 마감",
    "title": "3M 스카치 포장용 박스테이프 기획세트 (48mm×50m 8롤 + 디스펜서) 투명·갈색 택1",
    "price": 8900,
    "priceText": "8,900원",
    "unit": "48mm×50m 8롤 + 디스펜서 (1롤당 1,113원)",
    "was": "정가 13,900원 → 톡딜가 8,900원(35% 할인)",
    "refs": [
        "카카오 스토어 3M 공식 온라인 대리점(아이에스컴퍼니) 상품페이지 12/08 12:2x 확인: 판매중(ON_SALE) · 옵션 1.투명 8,900원(재고 64) · 2.갈색 8,900원(재고 94) · 무료배송(제주 3,000원·도서 7,000원 추가) · 톡딜 12/5 17:00~12/8 23:59 · 사은품 증정 12/5~8 구매분 · 리뷰 10건·평점 4.0",
        "G마켓 동일 기획세트(3M 스카치 포장용 박스테이프 8롤+디스펜서) 12/08 10,800원 무료배송 → 톡딜 8,900원이 1,900원(17.6%) 저렴",
        "쿠팡·네이버 동일 상품(스카치 3650 48mm×50m 8롤+디스펜서) 12/08 11,900원(로켓배송, 프라이스토리 30일 평균도 11,900원) → 톡딜이 3,000원(25%) 저렴",
        "에누리 12/08 동일 테이프 8입 최저 13,980원(트레이더스, 배송비 4,000원 별도 = 배송비 포함 17,980원) → 톡딜이 배송비 포함 기준 9,080원 저렴",
    ],
    "saving": "G마켓 동일 구성 10,800원보다 1,900원(17.6%) · 쿠팡 11,900원보다 3,000원(25%) 저렴",
    "shipping": "무료배송 · 톡딜 12/5 17:00 ~ 12/8 23:59 · 제주 3,000원·도서 7,000원 추가 · 오늘(12/8) 23:59 종료",
    "note": "3M 스카치 포장용 박스테이프 3650 48mm×50m 8롤 + 디스펜서 · 투명/갈색 중 택1 · 이사·택배·연말 포장용",
    "how_to": "옵션 '1.포장용 테이프 기획세트(8롤+디스펜서)투명' 또는 '2.갈색' 8,900원 선택 → 8,900원 무료배송 (12/8 23:59까지)",
    "coupon_links": [],
    "url": "https://store.kakao.com/3mmarket/products/643158826",
    "linkLabel": "카카오 톡딜에서 구매",
    "linkType": "product",
    "priceCondition": "8롤+디스펜서 8,900원 (무료배송)",
    "priceOffers": [
        {"mall": "G마켓(동일 기획세트)", "price": 10800, "condition": "무료배송", "checkedOn": "2026-12-08"},
        {"mall": "쿠팡(동일 8롤+디스펜서)", "price": 11900, "condition": "로켓배송 무료", "checkedOn": "2026-12-08"},
        {"mall": "에누리(트레이더스 8입)", "price": 13980, "condition": "배송비 4,000원 별도", "checkedOn": "2026-12-08"},
    ],
    "shippingCost": 0,
    "endsAt": "2026-12-08T23:59:00+09:00",
    "image": "https://st.kakaocdn.net/shoppingstore/product/20261201144248_5a0a1b5da62141e7835ec3b6de92e376.jpg",
}

if not any(d.get("id") == NEW["id"] for d in data["deals"]):
    data["deals"].insert(0, NEW)

# --- 3) 몰별 확인 상태 ---
checks = {c["mall"]: c for c in data.get("mallChecks", [])}


def set_check(mall, status, note):
    checks[mall] = {"mall": mall, "status": status, "checkedAt": NOW, "note": note}


set_check("hotdeal.wiki", "특가 발견",
          "12.08 12:09 업데이트분 209건(쿠팡·토스쇼핑)을 --refresh --with-details로 전수 수집해 30일 가격 기록까지 반영. 30일 평균가보다 싼 96건 채택(나머지는 평균가보다 비쌈·평점 4.0 미만·카테고리 제외). 반려동물·전처리 채소·도서·음반·여행은 제외.")
set_check("카카오 톡딜", "특가 발견",
          "12/08 12:10~12:25 상품 상세 API·상품페이지로 전수 확인. ① 기존 9건 전부 판매중·톡딜가 동일 유지(아이즈온 40매 9,900 · 고춧가루 1kg 20,900 · 구운란 60구 16,900 · 권서방 김자반 10,400 · 3M 수세미 12입 15,900 · 드빈치 아기치즈 110매 30,900 · 청담옥 사골곰탕 12,900 · 산지명인 누룽지 2kg 10,900 · 바세린 로션 1000ml×2 13,900). 6건은 오늘 23:59 종료, 3건은 12/9 23:59 종료. ② 신규 1건 추가: 3M 스카치 포장용 박스테이프 기획세트 8롤+디스펜서 8,900원(정가 13,900, 무료배송, 12/8 23:59 종료) — G마켓 동일 구성 10,800원·쿠팡 11,900원보다 1,900~3,000원 저렴. ③ 시세 대조 탈락: 크리넥스 데코앤소프트 28M 24롤×2팩 31,900(팩당 15,950원이 지름알림 평소 핫딜가 13,228원보다 비쌈) · 한끼통살 단백질 30팩 38,800(팩당 1,293원, 최근 6개월 평균 1,256원보다 비쌈) · 놀부 부대찌개 4팩 20,000(에누리 최저 20,310원·토스 역대 최저 16,020원) · 마니커 바사삭 닭다리 3봉 19,900(직전 핫딜 19,800원과 동일) · 벡셀 AA 40알 14,600(에누리 슈퍼가드 벌크 11,280원) · 고려은단 메가도스C 100포 23,900(상품 직링크 확인 불가한 기획전 배너).")
set_check("쿠팡", "확인 실패",
          "12/08 12:2x 상품별 직접 접속 불가(curl 403 Access Denied) — 오전 확인가 유지. hotdeal.wiki 수집분의 쿠팡 딜은 30일 최저·평균·최고가 포함 정상 반영.")
for mall, note in (
    ("지마켓", "12/08 점심 재확인 안 함(봇 차단 403 지속) — 11/29 확인가(사과 5kg 13,580원)·11/25 확인가(아기물티슈 16,900원) 유지."),
    ("오늘의집", "12/08 점심 재확인 안 함(curl 403) — 12/01 확인가 9건 유지."),
    ("컬리", "12/08 점심 상품페이지 200 확인(판매 페이지 유효) — 한우 국거리 300g 12,500원 유지."),
):
    prev = checks.get(mall, {})
    checks[mall] = {"mall": mall, "status": prev.get("status", "확인했으나 해당 특가 없음"),
                    "checkedAt": NOW, "note": note}

for mall in ("옥션", "11번가", "SSG닷컴", "네이버쇼핑", "에누리", "무신사", "유니클로"):
    if mall in checks:
        checks[mall]["checkedAt"] = NOW

order = ["hotdeal.wiki", "카카오 톡딜", "쿠팡", "지마켓", "옥션", "오늘의집", "컬리", "11번가",
         "SSG닷컴", "네이버쇼핑", "에누리", "무신사", "유니클로"]
data["mallChecks"] = [checks[m] for m in order if m in checks] + [c for m, c in checks.items() if m not in order]
data["checkedAt"] = NOW

with open(DEALS, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

print("deals", len(data["deals"]), "curated", sum(1 for d in data["deals"] if d.get("source") != "hotdeal.wiki"))
print("mallChecks", [c["mall"] for c in data["mallChecks"]])
