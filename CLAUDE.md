# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

영수증 이미지/PDF를 Upstage Vision LLM으로 자동 파싱하여 지출을 관리하는 웹앱 (1-day sprint MVP).

- **OCR 엔진**: Upstage Document AI (`document-digitization-vision`)
- **API Key**: `.env` → `UPSTAGE_API_KEY` (Vercel 환경변수로도 설정 필요)

## 기술 스택

| 레이어 | 기술 |
|--------|------|
| Frontend | React 18+, Vite 5+, TailwindCSS 3+, Axios |
| Backend | Python FastAPI 0.111+, LangChain 0.2+ |
| 데이터 저장 | JSON 파일 (`backend/data/expenses.json`) 또는 localStorage |
| 배포 | Vercel (serverless) |

## 개발 명령어

### Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev        # 개발 서버 (localhost:5173)
npm run build      # 프로덕션 빌드
npm run preview    # 빌드 결과 미리보기
```

## 디렉터리 구조 (예정)

```
receipt-tracker/
├── frontend/src/
│   ├── pages/          # Dashboard, Upload, ExpenseDetail
│   ├── components/     # DropZone, ParsePreview, ExpenseCard, SummaryCard, ...
│   └── api/            # Axios API 클라이언트
├── backend/
│   ├── main.py         # FastAPI 진입점
│   ├── routers/        # API 라우터
│   ├── services/       # LangChain + Upstage OCR 로직
│   └── data/expenses.json
└── vercel.json
```

## API 엔드포인트

| Method | Path | 설명 |
|--------|------|------|
| POST | `/api/upload` | 영수증 업로드 + OCR 파싱 |
| GET | `/api/expenses` | 지출 목록 조회 (`?from=&to=`) |
| PUT | `/api/expenses/{id}` | 지출 수정 |
| DELETE | `/api/expenses/{id}` | 지출 삭제 |
| GET | `/api/summary` | 합계 및 카테고리 통계 (`?month=`) |

## 데이터 스키마 (expenses.json)

```json
{
  "id": "uuid-v4",
  "created_at": "ISO8601",
  "store_name": "string",
  "receipt_date": "YYYY-MM-DD",
  "receipt_time": "HH:MM",
  "category": "식료품|외식|교통|쇼핑|의료|기타",
  "items": [{"name": "", "quantity": 0, "unit_price": 0, "total_price": 0}],
  "subtotal": 0, "discount": 0, "tax": 0, "total_amount": 0,
  "payment_method": "string",
  "raw_image_path": "uploads/..."
}
```

## 핵심 아키텍처 결정 사항

- **Vercel 파일 지속성 문제**: serverless 함수는 요청 간 파일시스템을 유지하지 않음. MVP는 `localStorage`로 클라이언트 측 저장, 확장 시 Vercel KV / Supabase 고려
- **OCR 플로우**: 이미지 → Base64 인코딩 → Upstage Vision API → LangChain으로 JSON 구조화 → expenses.json 저장
- **인증 없음**: MVP 설계상 의도적으로 제외 (API URL 비공개로 보안 대체)

## 디자인 시스템

- **Primary Color**: `indigo-600` (#4F46E5)
- **폰트**: Pretendard / Noto Sans KR
- **반응형**: 모바일(<640px) 단일 컬럼 → 태블릿(640px+) 2열 → 데스크탑(1024px+) 3열
- **카테고리 Badge**: 식료품(green), 외식(orange), 교통(blue), 쇼핑(purple), 의료(red), 기타(gray)

## 참고 문서

- `PRD_영수증_지출관리앱.md` — 상세 제품 요구사항 (UI 스펙, API 명세, 성능 목표)
- `프로그램개요서_영수증_지출관리앱.md` — 개발 일정 및 기술 스택 선정 근거
- `images/` — 실제 영수증 샘플 이미지 (테스트용)
- `images/ui/` — UI 와이어프레임 스크린샷
