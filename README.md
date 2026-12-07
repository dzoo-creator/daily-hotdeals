# 오늘하루 특가 · 오늘의 핫딜

생필품·먹거리·육아·주방·가전·뷰티 특가를 **최근 30일 평균가와 비교해서** 보여주는 정적 웹앱입니다.
`hotdeal.wiki`(오늘하루 특가) 공개 목록과 직접 확인한 딜을 한 화면에 모읍니다.
아이폰 사파리에서 열고 **홈 화면에 추가**하면 앱처럼 쓸 수 있습니다.

- 데스크톱: 왼쪽 카테고리 사이드바 + 4열 카드 그리드
- 모바일: 상단 고정 헤더·검색·카테고리 칩 + 2열 그리드
- 카드/모달에서 `최근 가격 기록(최저·평균·최고)`, `판매처별 배송비 포함 비교`, `받는 방법·배송`, `구매 직링크`를 확인
- 실시간 검색, 카테고리·쇼핑몰 필터, 정렬(평균가 대비 저렴순·할인율·최저가·리뷰·기본), 다크모드, 찜

## 구성

| 파일 | 역할 |
| --- | --- |
| `index.html` | 화면 전체 (CSS·JS 포함, 빌드 과정 없음) |
| `deals.json` | 딜 데이터. 이 파일만 갱신하면 화면이 자동 반영됩니다. |
| `scripts/fetch_hotdeal_wiki.py` | hotdeal.wiki 오늘의 특가 수집(목록 + 상세: 카테고리·30일 가격 기록·구매 링크·배송) → `scripts/data/wiki-deals.json` |
| `scripts/build_deals.py` | 수집 결과 + 직접 검증한 딜을 합쳐 `deals.json` 생성, `index.html` 내장 사본(fallback) 갱신 |
| `.nojekyll` | GitHub Pages에서 Jekyll 처리를 건너뛰게 함 |

## 데이터 갱신 절차 (아침·점심 루틴)

```bash
python3 scripts/fetch_hotdeal_wiki.py --workers 6   # hotdeal.wiki 오늘 목록 + 상세 수집
python3 scripts/build_deals.py                      # deals.json + index.html fallback 갱신
git add -A && git commit -m "Lunch 11/30: hotdeal.wiki 재수집" && git push
```

- `fetch_hotdeal_wiki.py`는 표준 라이브러리만 씁니다(`requests` 불필요). 상세 페이지 응답은 `scripts/data/cache/`에 캐시하며 `.gitignore` 대상입니다.
- `--list-only`는 목록만, `--refresh`는 오늘 캐시를 무시하고 다시 받습니다.

### 공개 전 문구 검사

- 일반 빌드와 직접 갱신 스크립트 모두 파일 저장 전에 같은 검사 함수를 호출합니다. 새 직접 갱신 스크립트도 이 함수를 사용하세요.
- 상품 설명에는 공개 상품 정보만 적습니다. 실제 이름·별명 등은 코드, 상품 데이터, 로그, 커밋 메시지에 넣지 않습니다.
- 특정 문구의 추가 차단이 꼭 필요하면 저장소 밖의 비공개 차단 목록 파일에 설정합니다. 공개 파일에는 값을 저장하지 않습니다. 일반 검사만으로 모든 개인정보를 잡을 수는 없으므로 발행 전 변경된 상품 문구도 확인하세요.

### build_deals.py 규칙

1. `deals.json`에 이미 있는 **직접 검증한 딜**(`source` 없음)은 그대로 유지합니다.
2. hotdeal.wiki 딜은 **최근 30일 평균가보다 실제로 낮은 상품만** 넣습니다. 평균가와 같거나 높으면(부풀린 정가) 버립니다.
3. 반려동물·도서·음반·전처리 채소 등 가족 생활과 무관한 품목은 제외합니다.
4. 같은 상품이 직접 검증 딜에 이미 있으면 hotdeal.wiki 쪽을 버립니다.
5. 링크는 **쿠팡 정식 상품 URL** 또는 **토스쇼핑 상품 링크**만 씁니다(제휴 파라미터 제거, 검색·기획전 링크 금지).
6. 버린 항목과 이유는 `scripts/data/excluded.json`에 남습니다.

## deals.json 필드 (schemaVersion 5)

```json
{
  "schemaVersion": 5,
  "date": "2026-11-29",
  "updatedAt": "2026-11-29T10:05:00+09:00",
  "malls": ["쿠팡", "토스쇼핑", "카카오 톡딜"],
  "deals": [
    {
      "id": "wiki-coupang-656315",
      "category": "food | living | kitchen | baby | digital | style | travel",
      "subCategory": "fresh | frozen | mealkit | canned | drink",
      "mall": "쿠팡",
      "title": "코멧 순백 3겹 라벤더 바닐라 롤화장지, 30m, 30개입, 1개",
      "price": 11990,
      "originalPrice": 19900,
      "discountRate": 39.7,
      "image": "https://thumbnail.coupangcdn.com/...",
      "rating": 5.0,
      "reviewCount": 960715,
      "priceHistory": {
        "averagePrice": 15740, "lowestPrice": 11990, "highestPrice": 21990,
        "days": 8, "changes": 4, "period": "30일", "source": "hotdeal.wiki", "diffPct": 24.0
      },
      "endsAt": "2026-11-29T21:00:00+09:00",
      "shipping": "무료배송 · 로켓배송 상품 중 19,800원 이상 구매 시 무료배송",
      "url": "https://www.coupang.com/vp/products/261192458?itemId=816702952&vendorItemId=5077941266",
      "linkLabel": "쿠팡에서 구매",
      "linkType": "product",
      "source": "hotdeal.wiki",
      "checkedAt": "11.29 07:02"
    }
  ],
  "mallChecks": [{ "mall": "쿠팡", "status": "특가 발견", "checkedAt": "...", "note": "..." }]
}
```

직접 검증한 딜은 같은 구조에 `source`가 없고 `was`, `saving`, `refs`, `how_to`, `unit`, `coupon_links`, `priceOffers` 같은 필드를 함께 씁니다. 화면은 이 필드들이 있을 때만 해당 블록(확인 기록·쿠폰 등)을 그립니다.

### 직접 검증 딜을 추가할 때

1. 판매처 상품 페이지에서 가격·옵션·쿠폰·배송·재고를 확인하고 `refs`에 근거(확인 시각 포함)를 남깁니다.
2. 같은 구성의 가격 이력에서 기간과 평균가를 확인해 `priceHistory`에 넣습니다(기간이 30일이 아니면 `period`에 실제 기간을 적습니다).
3. 쿠팡 외 판매처 가격은 `priceOffers`에 추가합니다(배송비는 `shippingCost`).
4. `deals.json`의 `date`·`updatedAt`(한국 시간 오프셋 포함 ISO 8601)을 갱신하고, 이어서 `python3 scripts/build_deals.py`를 돌리면 `index.html` 내장 사본까지 맞춰집니다.

## 화면 동작

- 페이지를 열거나 새로고침하면 `deals.json`을 불러옵니다. 보이는 동안 5분마다 갱신을 확인합니다.
- 오프라인이면 브라우저에 저장한 마지막 데이터 → HTML 내장 사본 순서로 보여주고, 상단에 사본 표시 안내가 뜹니다.
- 남은 시간 배지는 `endsAt`이 있는 상품만 1초마다 갱신됩니다.
