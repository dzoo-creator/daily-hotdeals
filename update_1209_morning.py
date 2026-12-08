#!/usr/bin/env python3
"""12/09 아침 실행: 카카오 톡딜 재검증(3건 유지·7건 종료 제외) + 신규 4건 추가 + mallChecks 갱신."""
import datetime as dt
import json

KST = dt.timezone(dt.timedelta(hours=9))
NOW = dt.datetime.now(KST).replace(microsecond=0).isoformat()
DEALS = "deals.json"

with open(DEALS, encoding="utf-8") as fh:
    data = json.load(fh)

# --- 1) 기존 카카오 톡딜 10건 재확인 결과(12/09 07:5x 상품 상세·옵션 API 직접 확인) ---
RECHECK = {
    "living-izone-steam-eyemask-40-kakao":
        "카카오 상품 상세·옵션 API 12/09 07:52 재확인: 판매중(ON_SALE) · 톡딜 12/6 17:00~12/9 23:59 유효 · 옵션 01.아이마스크 10매입 2+2(총 40매) 9,900원(재고 있음) · 무료배송 · 장바구니 990원 쿠폰 적용 시 8,910원 · 리뷰 1,344건·만족도 4.0/4",
    "food-canned-gochugaru-jeollayouth-1kg-kakao":
        "카카오 상품 상세·옵션 API 12/09 07:52 재확인: 판매중(ON_SALE) · 톡딜 12/6 17:00~12/9 23:59 유효 · 옵션 청년 국산 고춧가루(굵은가루) 1kg 20,900원(고운가루 +3,000원) · 무료배송 · 100원 쿠폰 → 20,800원",
    "food-fresh-gouran-daeran-30x2-kakao":
        "카카오 상품 상세·옵션 API 12/09 07:52 재확인: 판매중(ON_SALE) · 톡딜 12/6 17:00~12/9 23:59 유효 · 옵션 대란 30구×2판 16,900원(30구 1판 11,900원) · 무료배송(도서산간 불가) · 100원 쿠폰 → 16,800원 · 주문중 3,246건",
}

TODAY_END = " · 오늘(12/9) 23:59 종료"

for deal in data["deals"]:
    line = RECHECK.get(deal.get("id"))
    if not line:
        continue
    refs = deal.setdefault("refs", [])
    if line not in refs:
        refs.append(line)
    deal["checkedOn"] = "2026-12-09"
    if "오늘(12/9) 23:59 종료" not in (deal.get("shipping") or ""):
        deal["shipping"] = (deal.get("shipping") or "") + TODAY_END

# --- 2) 톡딜 종료·판매중지 7건 제외 ---
REMOVE = {
    "living-3m-scotch-box-tape-8-roll-kakao": (13900, "톡딜 종료(AFTER_SALE) — 12/5 17:00~12/8 23:59 기간 만료, 현재 13,900원으로 복귀(12/8 톡딜 8,900원)"),
    "food-canned-gwonseobang-dol-kimjaban-40x10-kakao": (39900, "톡딜 종료(AFTER_SALE) — 12/5~12/8 23:59 기간 만료, 현재 39,900원으로 복귀(12/8 톡딜 10,400원)"),
    "living-3m-corn-scrubber-12-kakao": (19900, "톡딜 종료(AFTER_SALE) — 12/5~12/8 23:59 기간 만료, 현재 19,900원으로 복귀(12/8 톡딜 15,900원)"),
    "baby-cheese-debinci-organic-10x10-kakao": (59000, "톡딜 종료(AFTER_SALE) — 12/4~12/8 23:59 기간 만료, 현재 59,000원으로 복귀(12/8 톡딜 30,900원)"),
    "food-mealkit-cheongdamok-hanwoo-sagol-10-kakao": (35900, "톡딜 종료(AFTER_SALE) — 12/5~12/8 23:59 기간 만료, 현재 35,900원으로 복귀(12/8 톡딜 12,900원)"),
    "food-canned-sanjimyeongin-nurungji-2kg-kakao": (23800, "톡딜 종료(AFTER_SALE) — 12/5~12/8 23:59 기간 만료, 현재 23,800원으로 복귀(12/8 톡딜 10,900원)"),
    "living-vaseline-bodylotion-1000x2-handcream-kakao": (27800, "상품 판매중지(CLOSE) — 12/5~12/8 23:59 톡딜 종료와 함께 판매 자체가 닫힘. 현재 구매 불가(12/8 톡딜 13,900원)"),
}

NEW_DEALS = [
    {
        "id": "food-canned-sesame-oil-1plus1-350ml-kakao",
        "category": "food",
        "subCategory": "canned",
        "mall": "카카오 톡딜",
        "tag": "참기름 350ml 1+1 12,900원 · 무료배송 · 오늘 23:59 마감",
        "title": "[백년본가] 저온압착 통참깨 참기름 350ml 1+1 (총 2병)",
        "price": 12900,
        "priceText": "12,900원",
        "unit": "350ml×2병 = 700ml (1병당 6,450원 · 100ml당 1,843원)",
        "was": "정가 16,900원 → 톡딜가 12,900원(23% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/09 07:58 확인: 판매중(ON_SALE) · 톡딜 기간 12/6 17:00~12/9 23:59 · 옵션 '🌾참기름 1+1🌾 350ml+350ml(총2병)' 12,900원(재고 6,025) · 무료배송 · 리뷰 127건·만족도 4.0/4 · 주문중 1,839건",
            "같은 페이지 다른 옵션: 참기름 350ml 1병 8,900원 · 참기름1+들기름1 2병 18,900원 · 들기름 1+1 2병 20,900원",
            "에누리 12/09 동일 상품(백년본가 참기름 350ml) 최저가 10,890원/1병 → 2병이면 21,780원. 톡딜은 6,450원/병으로 41% 저렴",
            "에누리 12/09 저온압착 참기름 350ml 시세: 대현상회 13,200~15,830원 · 미식상회 13,480원 · 단하 2병 13,580원 → 350ml 2병 12,900원은 국산 저온압착 기준 최저 구간",
        ],
        "saving": "동일 브랜드 350ml 2병 시세 21,780원보다 8,880원(41%) 저렴",
        "shipping": "무료배송 · 톡딜 12/6 17:00 ~ 12/9 23:59 · 오늘(12/9) 23:59 종료",
        "note": "통참깨 100% 저온압착 참기름 350ml 2병 세트 · 12/9 23:59까지만 이 가격",
        "how_to": "옵션 '🌾참기름 1+1🌾 350ml+350ml(총2병)' 선택 → 12,900원 무료배송 (오늘 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/100yearsbonga/products/649320755",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "참기름 350ml 1+1 = 총 2병 12,900원 (무료배송)",
        "priceOffers": [
            {"mall": "에누리 최저(백년본가 참기름 350ml 1병)", "price": 21780, "condition": "2병 환산 · 배송비 포함", "checkedOn": "2026-12-09"},
            {"mall": "대현상회 저온압착 350ml(2병 환산)", "price": 26400, "condition": "1병 13,200원×2", "checkedOn": "2026-12-09"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-09T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20251223125601_04b5a5c4bc744c4b96ae8461f55f1526.png",
    },
    {
        "id": "baby-milkmile-winter-sweatshirt-kakao",
        "category": "baby",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "유아동 기모맨투맨 11,900원 · 90~130호 · 무료배송 · 오늘 23:59 마감",
        "title": "[밀크마일] 유아동 겨울 기모맨투맨티셔츠 (90~130호, 디자인 골라담기)",
        "price": 11900,
        "priceText": "11,900원",
        "unit": "90·100·110·120·130호 (디자인별 동일가 · 일부 디자인 +1,000원)",
        "was": "정가 68,900원 → 톡딜가 11,900원(83% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/09 07:57 확인: 판매중(ON_SALE) · 톡딜 12/6 17:00~12/9 23:59 · 옵션 01~04 기모맨투맨티셔츠 11,900원(미키마우스 디자인만 +1,000원=12,900원) · 사이즈 90~130호 전 사이즈 재고 있음 · 무료배송 · 리뷰 221건",
            "같은 페이지 옵션: 기모상하복 16,500원(+,4,600) / 18,500원(+6,600) / 19,900원(+8,000) · 플리스상하복 16,500원",
            "에누리 12/09 밀크마일 동일 브랜드 기모맨투맨티셔츠 시세: GS SHOP 15,950~21,770원 · G마켓 17,520~22,320원 → 톡딜 11,900원이 4,050~10,420원 저렴",
        ],
        "saving": "동일 브랜드 동급 기모맨투맨 시세 15,950~22,320원보다 4,050~10,420원(25~47%) 저렴",
        "shipping": "무료배송 · 톡딜 12/6 17:00 ~ 12/9 23:59 · 오늘(12/9) 23:59 종료",
        "note": "겨울 기모맨투맨티셔츠 · 90~130호 · 디자인 20여 종 골라담기 · 상하복은 16,500원부터",
        "how_to": "원하는 디자인·색상·사이즈 선택 → 기모맨투맨티셔츠 11,900원 무료배송 (오늘 23:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/milkmile/products/116943439",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "기모맨투맨티셔츠 90~130호 11,900원 (무료배송)",
        "priceOffers": [
            {"mall": "GS SHOP(밀크마일 기모맨투맨)", "price": 15950, "condition": "동급 최저 · 배송비 포함", "checkedOn": "2026-12-09"},
            {"mall": "G마켓(밀크마일 기모맨투맨)", "price": 17520, "condition": "동급", "checkedOn": "2026-12-09"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-09T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261201170359_6cc063129bc44d1781c87ba296e2ae6d.jpg",
    },
    {
        "id": "kitchen-glasswit-meal-prep-8p-kakao",
        "category": "kitchen",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "내열유리 밥보관용기 8P 28,900원 · 무료배송 · 12/14 16:59 마감",
        "title": "글라스윗 내열유리 냉동밥 보관용기 8P 풀세트 (400ml 6개 + 1L 냄비 + 찜기)",
        "price": 28900,
        "priceText": "28,900원",
        "unit": "400ml 6개 + 1L 용기 + 찜기 (총 8P)",
        "was": "정가 79,800원 → 톡딜가 28,900원(64% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/09 07:59 확인: 판매중(ON_SALE) · 톡딜 12/7 17:00~12/14 16:59 · 옵션 '01.8P 풀세트(400 6p+1L냄비+찜기)' 28,900원(재고 3,656) · 14P 세트는 41,900원 · 무료배송 · 리뷰 184건·만족도 4.0/4",
            "에누리 12/09 동일 구성(글라스윗 400ml 6p+1L 찜용기 8P 세트) 최저가: 이마트몰 48,900원 · SK스토아 60,940원 · 11번가 67,040원 · 쇼핑엔티 69,800원 → 톡딜 28,900원이 최저가보다 20,000원(41%) 저렴",
        ],
        "saving": "동일 8P 세트 최저가 48,900원(이마트몰)보다 20,000원(41%) 저렴",
        "shipping": "무료배송 · 톡딜 12/7 17:00 ~ 12/14 16:59 · 12/14(월) 16:59 종료",
        "note": "전자레인지·식기세척기 사용 가능 · 냉동밥 1인분 400ml 6개 + 1L 용기 + 찜기",
        "how_to": "옵션 '01.8P 풀세트(400 6p+1L냄비+찜기)' 선택 → 28,900원 무료배송 (12/14 16:59까지)",
        "coupon_links": [],
        "url": "https://store.kakao.com/livmom/products/752076218",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "8P 풀세트 28,900원 (무료배송)",
        "priceOffers": [
            {"mall": "이마트몰(동일 8P 세트)", "price": 48900, "condition": "최저가 · 배송비 포함", "checkedOn": "2026-12-09"},
            {"mall": "SK스토아(동일 8P 세트)", "price": 60940, "condition": "동일 구성", "checkedOn": "2026-12-09"},
            {"mall": "11번가(동일 8P 세트)", "price": 67040, "condition": "동일 구성", "checkedOn": "2026-12-09"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-14T16:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20261030152059_32894ae26b0f4b7d8e4f5ecce2667b86.jpg",
    },
    {
        "id": "kitchen-royalschmids-ih-pressure-cooker-7l-kakao",
        "category": "kitchen",
        "subCategory": None,
        "mall": "카카오 톡딜",
        "tag": "IH 저압 압력솥 7L 28,900원 · 무료배송 · 오늘 23:59 마감",
        "title": "로얄슈미츠 프리미엄 IH 저압 압력솥 7L (버건디·다크그린·플라워패턴)",
        "price": 28900,
        "priceText": "28,900원",
        "unit": "7L · 색상 3종 중 택1",
        "was": "정가 198,000원 → 톡딜가 28,900원(85% 할인)",
        "refs": [
            "카카오 상품 상세·옵션 API 12/09 08:00 확인: 판매중(ON_SALE) · 톡딜 12/6 17:00~12/9 23:59 · 옵션 버건디·다크그린·플라워패턴 모두 28,900원(색상별 재고 391·513·615) · 무료배송 · 리뷰 1,155건 · 마감임박 랭킹 2위(주문중 2,180건)",
            "에누리 12/09 동일 제품명(로얄슈미츠 IH 저압 압력솥 7L) 최저가: 11번가 191,350원·191,780원, 법랑 프리미엄 모델 298,000원 → 톡딜 28,900원이 11번가 최저가보다 162,450원(85%) 저렴",
            "톡딜위크(12/6~12/9) 한정 특가로, 종료 후에는 정가 198,000원으로 돌아간다",
        ],
        "saving": "동일 제품명 시세 191,350원(11번가 최저)보다 162,450원(85%) 저렴",
        "shipping": "무료배송 · 톡딜 12/6 17:00 ~ 12/9 23:59 · 오늘(12/9) 23:59 종료",
        "note": "IH 인덕션 겸용 저압 압력솥 7L · 3~4인용 · 색상 3종",
        "how_to": "원하는 색상 선택 → 28,900원 무료배송 (오늘 23:59까지, 톡딜위크 한정가)",
        "coupon_links": [],
        "url": "https://store.kakao.com/hoodist/products/605389709",
        "linkLabel": "카카오 톡딜에서 구매",
        "linkType": "product",
        "priceCondition": "7L 28,900원 (무료배송, 색상 3종 동일가)",
        "priceOffers": [
            {"mall": "11번가(로얄슈미츠 IH 저압 압력솥 7L)", "price": 191350, "condition": "시세 최저 · 배송비 포함", "checkedOn": "2026-12-09"},
            {"mall": "에누리(법랑 프리미엄 모델 7L)", "price": 298000, "condition": "동급 상위 모델", "checkedOn": "2026-12-09"},
        ],
        "shippingCost": 0,
        "endsAt": "2026-12-09T23:59:00+09:00",
        "image": "https://st.kakaocdn.net/shoppingstore/product/20251209130428_d74acb5bf1034cd1898fbd24600a5eaa.jpg",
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
        "reason": "12/09 07:52~07:59 재확인: " + reason,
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
          "12.09 07:26 업데이트분 203건(쿠팡·토스쇼핑)을 --refresh --with-details로 전수 수집해 30일 가격 기록까지 반영. 30일 평균가보다 싼 98건 채택(나머지는 평균가보다 비쌈·평점 4.0 미만·카테고리 제외). 반려동물·전처리 채소·도서·음반·여행은 제외.")
set_check("카카오 톡딜", "특가 발견",
          "12/09 07:52~08:00 상품 상세·옵션 API로 전수 확인. ① 기존 10건 중 3건 유지(아이즈온 스팀 아이마스크 40매 9,900원 · 전라도청년 고춧가루 1kg 20,900원 · 맛군 구운란 60구 16,900원 — 모두 오늘 23:59 종료). ② 7건 종료·판매중지로 제외: 3M 스카치 박스테이프(8,900→13,900) · 권서방 돌김자반(10,400→39,900) · 3M 옥수수 수세미(15,900→19,900) · 드빈치 아기치즈(30,900→59,000) · 청담옥 사골곰탕(12,900→35,900) · 산지명인 누룽지(10,900→23,800) · 바세린 로션(13,900→판매중지). ③ 신규 4건 추가: 참기름 350ml 1+1 12,900원 · 밀크마일 유아동 기모맨투맨 11,900원 · 글라스윗 내열유리 8P 세트 28,900원 · 로얄슈미츠 IH 저압 압력솥 7L 28,900원. ④ 시세 대조 탈락: 한돈 꼬들살 400g 6,900원(롯데ON 동일 상품 6,160원) · 펩시 제로라임 355ml 24캔 16,500원(G마켓 업소용 16,550원과 동일 수준) · 교동식 차돌짬뽕 4팩 19,900원(G마켓 19,630원) · 제주 흙당근 3kg 9,900원(11번가 8,460원) · 해남 꿀고구마 5kg 14,900원(에누리 최저 12,510원) · 아토팜 판테놀 로션 180ml 1+1 43,800원(에누리 2개 33,120원) · 부산 꼬치어묵 30개입 10,900원(마녀바스켓 10,830원) · 생활공작소 고무장갑 5입 11,900원(에누리 최저 9,090원) · 소문난오부자 도시락김 54봉 16,900원(에누리 16,740원) · 무뼈닭발 1kg 17,900원(G마켓 18,810원, 차이 5% 미만).")
set_check("쿠팡", "확인 실패",
          "12/09 07:4x 상품별 직접 접속 불가(curl 403 Access Denied) — 오전 확인가 유지. hotdeal.wiki 수집분의 쿠팡 딜은 30일 최저·평균·최고가 포함 정상 반영.")
for mall, note in (
    ("지마켓", "12/09 아침 재확인 안 함(봇 차단 403 지속) — 11/29 확인가(사과 5kg 13,580원)·11/25 확인가(아기물티슈 16,900원) 유지."),
    ("오늘의집", "12/09 아침 재확인 안 함(curl 403) — 12/01 확인가 9건 유지."),
    ("컬리", "12/09 아침 재확인 안 함 — 11/30 확인가(한우 국거리 300g 12,500원) 유지."),
):
    prev = checks.get(mall, {})
    checks[mall] = {"mall": mall, "status": prev.get("status", "확인했으나 해당 특가 없음"),
                    "checkedAt": NOW, "note": note}

set_check("에누리", "특가 발견",
          "12/09 08:0x 카카오 톡딜 신규·탈락 후보 13종의 동일 상품 시세를 에누리 최저가로 대조(참기름·밀크마일·글라스윗·압력솥 채택, 꼬들살·짬뽕·당근·고구마·아토팜·어묵·고무장갑·김·닭발 탈락).")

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
