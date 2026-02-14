---
name: publish
description: Publish markdown files to EPUB/PDF using interactive 15-stage pipeline
trigger: /publish
skill: epub-generator, pdf-generator, ebook-analyzer, auto-editor, content-optimizer
---

# /publish Command

> **중요: 절대 CLI로 바로 실행하지 않는다!**
>
> 사용자가 "파이프라인 테스트", "전자책 만들어줘", "EPUB 생성" 등을 요청하면
> **반드시 AskUserQuestion으로 대화형 시작**해야 한다.
> `python3 pipeline.py` 직접 실행 금지!

대화형 15단계 출판 파이프라인. **반드시 4개 확인 포인트에서 사용자 승인을 받아야 합니다.**

## 필수 확인 포인트 (4단계)

```
[확인 1] 시작 전     → 파일/단계/옵션 선택
[확인 2] AI 편집 전  → 편집 범위 확인
[확인 3] 생성 전     → 테마/스타일 확인
[확인 4] 완료 후     → 결과 확인 및 재생성 여부
```

---

## 확인 포인트 1: 시작 전 (파일/단계/옵션)

### Step 1-1: 파일 확인
```
Claude: 다음 파일들을 발견했습니다:
  1. chapter1.md (12KB)
  2. chapter2.docx (8KB) → 마크다운 변환 예정
  3. chapter3.txt (15KB) → 마크다운 변환 예정

  모든 파일을 포함할까요?
```
→ AskUserQuestion 사용

**지원 형식**: `.md`, `.docx` (pandoc), `.txt` (자동 인코딩 감지)

### Step 1-1.5: 챕터 순서 선택
```
Claude: 챕터 순서를 선택하세요:

  현재 순서:
    1. 솔로프리너를 위한 세무용어 사전 (08_세무용어_사전.md)
    2. 세금신고 일정 캘린더 (05_세금신고_일정캘린더.md)
    3. 필요경비 세금공제 가이드 (06_필요경비_가이드.md)

  [ ] 현재 순서 유지
  [ ] 파일명순 자동 정렬
  [ ] 직접 순서 지정
```
→ AskUserQuestion 사용

**CLI 옵션**: `--show-chapters`, `--chapter-order keep|auto|1,3,2`

### Step 1-2: 기본 정보
AskUserQuestion으로 수집:
```
질문 1: 책 제목
질문 2: 부제목 (선택, 빈칸 가능)
질문 3: 저자명
질문 4: 출력 형식 [EPUB만 / PDF만 / EPUB+PDF / 전체]
```

**CLI 옵션**: `--title`, `--subtitle`, `--author`, `--formats`

### Step 1-2.5: 콘텐츠 유형 선택 ⭐ 중요
AskUserQuestion으로 수집:
```
질문: 어떤 유형의 책인가요?

[ ] 기술서/프로그래밍 (추천: 코드 블록 감지됨)
[ ] 소설/문학
[ ] 에세이
[ ] 학술/논문
[ ] 교육/교과서
[ ] 어린이
[ ] 시집
[ ] 자기계발
[ ] 요리
[ ] 경제/경영
```

**중요 규칙:**
- 콘텐츠 분석 결과에 따라 추천 표시 (예: "코드 블록 3개 감지됨")
- 소설/문학, 시집 선택 시 → Optimize 단계 자동 스킵
- 콘텐츠 유형에 따라 테마/스타일 자동 설정

**콘텐츠 유형별 동작:**
| 유형 | Optimize | 테마 | 문단 스타일 |
|------|----------|------|-------------|
| 기술서 | 적용 | tech-programming | spaced |
| 소설 | **스킵** | novel-literary | indented |
| 시집 | **스킵** | poetry | centered |
| 에세이 | 적용 | essay | spaced |
| 교과서 | 적용 | edu-textbook | spaced |

**CLI 옵션**: `--content-type`

### Step 1-2.55: 언어 설정 (선택)
AskUserQuestion:
```
질문: 책의 주 언어를 선택하세요

[ ] 한국어 (ko, 기본)
[ ] 영어 (en)
[ ] 일본어 (ja)
[ ] 기타 (직접 입력)
```

**CLI 옵션**: `--language`

### Step 1-2.6: 판권 정보 (선택)
AskUserQuestion:
```
질문: 판권 페이지를 생성할까요?

[ ] 생성 안 함 (기본)
[ ] 기본 판권 (저작권만)
[ ] 상세 판권 (ISBN, 출판사 등)
```

**"기본 판권" 선택 시:**
```
질문 1: 저작권 표시 (예: © 2026 홍길동)
```

**"상세 판권" 선택 시:**
AskUserQuestion (multiSelect: false):
```
질문 1: 출판사명 (선택)
질문 2: ISBN (선택)
질문 3: 판/쇄 정보 (예: 초판 1쇄)
질문 4: 저작권 표시 (예: © 2026 홍길동)
```

**CLI 옵션**: `--colophon`, `--copyright`, `--isbn`, `--publisher`, `--edition`, `--print-date`

### Step 1-2.7: PDF 옵션 (PDF 선택 시)
**PDF 출력을 선택한 경우에만 표시**

AskUserQuestion:
```
질문 1: 페이지 크기
[ ] A4 (기본, 일반 문서)
[ ] A5 (소형 책, 휴대용)
[ ] Letter (미국 표준)

질문 2: 여백
[ ] 2cm (기본)
[ ] 1.5cm (좁은 여백)
[ ] 2.5cm (넓은 여백)
```

**CLI 옵션**: `--page-size`, `--margin`

### Step 1-2.8: 커버 옵션 (Cover 선택 시)
**Phase 3에서 Cover를 선택한 경우에만 표시**

AskUserQuestion:
```
질문: 커버 설정 방식

[ ] 자동 생성 (기본)
[ ] 커스텀 이미지 사용
[ ] 자동 생성 + 스타일 선택
```

**"자동 생성 + 스타일 선택" 시:**
```
질문 1: 커버 스타일
[ ] gradient (기본, 그라데이션)
[ ] minimal (미니멀)
[ ] dark (어두운)
[ ] ocean (바다 테마)

질문 2: 메인 색상 (선택, 예: #667eea)
질문 3: 보조 색상 (선택, 예: #764ba2)
```

**"커스텀 이미지 사용" 시:**
```
질문: 커버 이미지 경로
→ 사용자가 파일 경로 입력
```

**CLI 옵션**: `--cover-image`, `--cover-style`, `--cover-primary`, `--cover-secondary`

### Step 1-2.9: 고급 옵션 (선택)
AskUserQuestion:
```
질문: 고급 옵션이 필요하신가요?

[ ] 기본 설정 사용 (추천)
[ ] 고급 옵션 설정
```

**"고급 옵션 설정" 선택 시:**
```
질문 1: 챕터 분리 기준
[ ] H1 기준 (기본, # 제목)
[ ] H2 기준 (## 제목)
[ ] 분할 안 함 (단일 챕터)

질문 2: 이미지 최적화
[ ] 사용 안 함 (기본)
[ ] 사용 (압축, 리사이즈, WebP 변환)

질문 3: 폰트 임베딩 (선택)
→ 폰트 파일 경로 입력 (빈칸 = 시스템 폰트 사용)
```

**CLI 옵션**: `--split-level`, `--no-split`, `--optimize-images`, `--embed-font`, `--subset-font`

### Step 1-3: 실행할 단계 선택 (Phase별 질문)

**15단계 전체를 Phase별로 나누어 질문합니다.**

먼저 15단계 전체 구조를 텍스트로 보여줍니다:
```
Claude: 15단계 파이프라인 구조입니다:

Phase 1: Content Preparation
  [01] Reassemble - 청크 분해, 역할 분석, 중복 제거, 의존성 순서 최적화
  [02] Merge - Obsidian 변환, 헤딩 조정, 파일 병합 (필수)
  [03] Analyze - 품질 분석
  [04] Score Check - 점수 확인 (자동)

Phase 2: AI Enhancement
  [05] Auto Edit - AI 편집 💰
  [06] Optimize - 슬라이드→서술형 💰
  [07] Style Analysis - 테마 추천

Phase 3: Generation
  [08] Cover - 표지 생성
  [09] EPUB Build
  [10] PDF Build
  [11] DOCX Build

Phase 4: Validation
  [12] Validate - EPUB 검증
  [13] Preflight - 플랫폼 체크
  [14] Auto-fix - EPUB 오류 자동 수정

Phase 5: Output
  [15] Report - 결과 리포트 (자동)

💰 = 비용 발생 (AI 호출)
```

그 다음 Phase별로 AskUserQuestion (multiSelect: true):

**Phase 1 질문:**
```
질문: Phase 1 - Content Preparation 옵션을 선택하세요
[ ] Reassemble - 청크 분해, 역할 분석, 중복 제거, 의존성 순서 최적화
[x] Analyze - 품질 분석 (추천)
```

**Phase 2 질문:**
```
질문: Phase 2 - AI Enhancement 옵션을 선택하세요
[ ] Auto Edit - AI 편집 💰 ~$0.01
[ ] Optimize - 슬라이드→서술형 💰 ~$0.02
[x] Style Analysis - 테마 추천 (추천)
```

**Phase 3 질문:**
```
질문: Phase 3 - Generation 옵션을 선택하세요
[ ] Cover - 표지 자동 생성
[x] EPUB Build (추천)
[x] PDF Build (추천)
[ ] DOCX Build
```
**CLI 옵션**: `--cover`, `--no-cover`, `--formats`

**Phase 4 질문:**
```
질문: Phase 4 - Validation 옵션을 선택하세요
[x] Validate - EPUB 검증 (추천)
[ ] Preflight - 플랫폼별 체크
[x] Auto-fix - EPUB 오류 자동 수정 (Validate 선택 시 추천)
```

**중요 규칙:**
- 💰 비용 발생 단계는 예상 비용 표시
- 필수 단계(Merge, Score Check, Report)는 자동 포함
- 각 Phase별로 (추천) 기본값 표시
- Validate 선택 시 Auto-fix도 함께 추천

### Step 1-4: 설정 확인
```
Claude: 다음 설정으로 진행합니다:

  📖 기본 정보:
    제목: 크롬 확장 프로그램 가이드
    부제목: 처음 시작하는 개발자를 위한
    저자: Claude Code
    파일: 3개
    출력: EPUB, PDF

  📋 판권 정보:
    ✓ 판권 페이지 생성
    출판사: (미지정)
    저작권: © 2026 Claude Code

  📄 PDF 옵션:
    페이지 크기: A5
    여백: 2cm

  🎨 커버 옵션:
    스타일: gradient
    색상: 자동

  ⚙️ 고급 옵션:
    챕터 분리: H1 기준
    이미지 최적화: 사용 안 함
    폰트 임베딩: 시스템 폰트

  🔧 실행 단계:
    ✓ Merge, Analyze, Style Analysis
    ✓ EPUB Build, PDF Build, Validate
    ✗ AI Edit, Optimize, Cover (스킵)

  진행할까요?
```

---

## 확인 포인트 2: AI 편집 전 (편집 범위)

**Auto Edit 또는 Optimize 선택 시에만 표시**

### Step 2-1: 품질 분석 결과 공유
```
Claude: 품질 분석 완료:

  점수: 45/100
  주요 이슈:
    - 헤딩 레벨 점프 3개
    - 중복 내용 5개
    - 슬라이드 스타일 감지 (불릿 71%)

  AI 편집을 진행할까요?
```

### Step 2-2: 편집 수준 선택
AskUserQuestion:
```
질문: AI 편집 수준을 선택하세요

[ ] 가벼운 교정 - 오타, 문법만
[ ] 표준 교정 - 문법 + 스타일 개선
[ ] 깊은 교정 - 문장 재구성 포함
```

### Step 2-3: 예상 비용 확인
```
Claude: AI 편집 예상:

  콘텐츠: 15,000자
  예상 비용: ~$0.02
  예상 시간: ~30초

  진행할까요?
```

---

## 확인 포인트 3: 생성 전 (테마/스타일)

### Step 3-1: 스타일 분석 결과 공유
```
Claude: 콘텐츠 분석 완료:

  감지된 유형: technical (기술 문서)
  추천 디자인: swiss (기술서에 적합)

  이 디자인으로 진행할까요?
```

### Step 3-2: 디자인 시스템 선택 ⭐ 중요

**먼저 텍스트로 전체 목록 표시:**
```
Claude: 📚 사용 가능한 디자인 시스템 (7개):

  1. minimal   - 미니멀, 절제된 타이포그래피 (기본)
  2. editorial - 잡지 스타일, 드롭캡, 대담한 헤딩
  3. classic   - 전통적 책, 세리프, 크림색 배경
  4. swiss     - 강한 그리드, 높은 대비 ⭐ 기술서 추천
  5. soft      - 둥근 모서리, 부드러운 그림자, 따뜻한 색감
  6. dark      - 어두운 배경, 현대적, 눈 피로 감소
  7. academic  - 학술 논문 스타일, 들여쓰기, 각주
```

**그 다음 AskUserQuestion (4개 옵션):**
```
질문: 디자인 시스템을 선택하세요 (위 목록 참고)

[ ] swiss - 강한 그리드, 높은 대비 (추천)     ← 콘텐츠 분석 기반 추천
[ ] minimal - 미니멀, 절제된 타이포그래피 (기본)
[ ] classic - 전통적 책, 세리프
[ ] 위 목록에서 직접 선택                     ← Other로 번호/이름 입력
```

**중요 규칙:**
- 텍스트로 7개 **전체 목록을 먼저 보여줌**
- AskUserQuestion 옵션은 **콘텐츠 유형에 따라 추천 변경**
- 사용자가 Other 선택 시 번호(1~7) 또는 이름(editorial, soft 등) 입력 가능

**콘텐츠 유형별 추천 (첫 번째 옵션으로 표시):**
| 콘텐츠 유형 | 추천 디자인 | AskUserQuestion 첫 옵션 |
|------------|-------------|------------------------|
| 기술서/프로그래밍 | swiss | swiss (추천) |
| 소설/문학 | classic | classic (추천) |
| 에세이 | editorial | editorial (추천) |
| 학술/논문 | academic | academic (추천) |
| 교육/교과서 | soft | soft (추천) |
| 어린이 | soft | soft (추천) |
| 시집 | classic | classic (추천) |
| 자기계발 | soft | soft (추천) |
| 야간 독서 | dark | dark (추천) |

**CLI 옵션**: `--design-system`

### Step 3-3: 최종 생성 확인
```
Claude: 다음 설정으로 EPUB/PDF를 생성합니다:

  디자인 시스템: swiss
  챕터 분리: H1 기준
  한글 최적화: 활성화

  생성할까요?
```

---

## 확인 포인트 4: 완료 후 (결과 확인)

### Step 4-1: 생성 결과 보고
```
Claude: 생성 완료!

  📗 EPUB: output/book.epub (124KB, 12챕터)
  📕 PDF: output/book.pdf (1.2MB, 45페이지)

  품질 점수: 72/100
  AI 비용: $0.015
  소요 시간: 32초
```

### Step 4-2: 다음 작업 선택
AskUserQuestion:
```
질문: 다음 작업을 선택하세요

[ ] 완료 - 결과물 유지
[ ] 다른 디자인 시스템으로 재생성
[ ] 다른 옵션으로 재생성
[ ] 파일 열어서 확인 (Finder/Apple Books)
```

---

## 실행 흐름

```
/publish 실행
    ↓
[확인 1] 파일/단계/옵션 선택 ←── AskUserQuestion
    ↓
Phase 1 실행: Merge, Analyze
    ↓
[확인 2] AI 편집 범위 확인 ←── AskUserQuestion (AI 편집 선택 시)
    ↓
Phase 2 실행: Edit, Optimize
    ↓
[확인 3] 테마/스타일 확인 ←── AskUserQuestion
    ↓
Phase 3 실행: EPUB, PDF, Cover
    ↓
Phase 4 실행: Validate
    ↓
[확인 4] 결과 확인 ←── AskUserQuestion
    ↓
완료 또는 재생성
```

---

## Quick Mode

대화 없이 빠른 실행:
```
/publish *.md --quick

→ 모든 확인 스킵
→ 기본값으로 자동 진행
→ 결과만 출력
```

---

## 주의사항

1. **모든 15단계 구현 완료**
   - Reassemble: 청크 분해, 역할 분석, 중복 제거, 의존성 순서 최적화 (reassembler 모듈)
   - Merge: Obsidian 문법 변환, 헤딩 조정, 챕터 넘버링, **TOC/메타데이터 자동 제거** (merger 모듈)
   - DOCX Build: python-docx + mistune 기반 변환 (build_docx.py)
   - Auto-fix: EPUB 오류 자동 수정

2. **각 확인 포인트에서 반드시 AskUserQuestion 사용**
   - 자동으로 넘어가지 않음
   - 사용자 선택 대기

3. **비용 발생 작업은 사전 고지**
   - AI 편집 예상 비용
   - 사용자 승인 후 실행

4. **결과 확인 기회 제공**
   - 생성 후 재생성 옵션
   - 다른 설정으로 변경 가능

5. **자동 정리 기능**
   - 본문 내 `## 목차`, `## TOC` 섹션 자동 제거 (EPUB nav는 유지)
   - 옵시디언 메타데이터 (`tags:`, `created:` 등) 자동 제거
   - 옵시디언 문법 자동 감지 후 조건부 변환
