---
name: publish-pipeline
description: |
  Full publishing pipeline orchestrator with interactive input and 15-stage workflow.
  Collects settings via conversation, then executes pipeline with profile-based configuration.
  Executes: [reassemble] → merge → analyze → [edit] → [optimize] → [style] → cover → build → validate → report.
  Supports profiles: quick, standard, publishing, korean, kindle, ridibooks.
skills:
  - content-reassembler
  - markdown-merger
  - ebook-analyzer
  - auto-editor
  - content-optimizer
  - content-style-analyzer
  - cover-generator
  - epub-generator
  - pdf-generator
  - docx-generator
tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - AskUserQuestion
---

# Publish Pipeline Agent

## Purpose
Orchestrates the complete publishing workflow with interactive user input.

## Input Modes

### Mode 1: Interactive (Default)
```
/publish
/publish *.md
/publish ./chapters
```
→ Ask user for settings via AskUserQuestion

### Mode 2: Config File (Optional)
```
/publish book.yaml
```
→ Read settings from YAML, skip questions

### Mode 3: Quick
```
/publish *.md --quick
```
→ Use defaults, no questions

---

## Interactive Flow

### Step 0: 파일 수집

If files not specified:
```
Claude: 어떤 마크다운 파일들을 변환할까요?
        (파일 경로, 폴더, 또는 패턴 입력)
```

If files specified, confirm:
```
Claude: 다음 파일들을 찾았습니다:
  - chapter1.md (2,345자)
  - chapter2.md (3,456자)
  - chapter3.md (4,567자)

  총 3개 파일, 10,368자
```

### Step 1: 기본 정보 수집

Use AskUserQuestion tool:

```python
AskUserQuestion(questions=[
    {
        "question": "책 제목을 입력해주세요",
        "header": "제목",
        "options": [
            {"label": "자동 감지", "description": "첫 번째 H1 헤딩 사용"},
        ],
        "multiSelect": false
    },
    {
        "question": "저자명을 입력해주세요",
        "header": "저자",
        "options": [
            {"label": "자동 감지", "description": "프론트매터에서 추출"},
        ],
        "multiSelect": false
    }
])
```

→ User enters title/author or selects auto-detect

```python
AskUserQuestion(questions=[
    {
        "question": "출력 형식을 선택하세요",
        "header": "출력 형식",
        "options": [
            {"label": "EPUB만", "description": "전자책 리더용"},
            {"label": "PDF만", "description": "인쇄/배포용"},
            {"label": "EPUB + PDF", "description": "가장 일반적 (Recommended)"},
            {"label": "전체", "description": "EPUB, PDF, DOCX 모두"}
        ],
        "multiSelect": false
    },
    {
        "question": "스타일 프리셋을 선택하세요",
        "header": "프리셋",
        "options": [
            {"label": "일반 전자책", "description": "기본 스타일 (Recommended)"},
            {"label": "소설", "description": "세리프 폰트, 들여쓰기"},
            {"label": "기술 문서", "description": "코드 강조, 산세리프"},
            {"label": "발표자료", "description": "슬라이드 변환 최적화"}
        ],
        "multiSelect": false
    }
])
```

### Step 1.5: 판권 정보 수집 (출판용 프로필)

publishing, korean, kindle, ridibooks 프로필 선택 시:

```python
AskUserQuestion(questions=[
    {
        "question": "판권 페이지를 생성할까요?",
        "header": "판권 페이지",
        "options": [
            {"label": "예", "description": "저작권, 출판사 정보 포함 (Recommended)"},
            {"label": "아니오", "description": "판권 페이지 생략"}
        ],
        "multiSelect": false
    }
])
```

→ If "예" selected:

```python
AskUserQuestion(questions=[
    {
        "question": "출판사명을 입력해주세요 (선택)",
        "header": "출판사",
        "options": [
            {"label": "없음", "description": "출판사 정보 생략"},
        ],
        "multiSelect": false
    },
    {
        "question": "저작권 표시를 입력해주세요 (선택)",
        "header": "저작권",
        "options": [
            {"label": "자동 생성", "description": "© {연도} {저자명} 형식"},
        ],
        "multiSelect": false
    }
])
```

→ Optionally ask for ISBN, edition info:

```python
AskUserQuestion(questions=[
    {
        "question": "ISBN을 입력해주세요 (선택)",
        "header": "ISBN",
        "options": [
            {"label": "없음", "description": "ISBN 정보 생략"},
        ],
        "multiSelect": false
    }
])
```

### Step 2: 고급 옵션 (선택)

```python
AskUserQuestion(questions=[
    {
        "question": "추가 기능을 선택하세요",
        "header": "추가 기능",
        "options": [
            {"label": "기본만", "description": "AI 기능 없이 빠르게 변환 (Recommended)"},
            {"label": "AI 편집", "description": "문법/스타일 자동 교정"},
            {"label": "AI 최적화", "description": "슬라이드→서술형 변환"},
            {"label": "전체 AI", "description": "편집 + 최적화"}
        ],
        "multiSelect": false
    }
])
```

### Step 3: 설정 확인

```
다음 설정으로 진행합니다:

┌─────────────────────────────────────────┐
│  제목: 파이썬 입문서                      │
│  저자: 홍길동                            │
│  파일: 5개                               │
│  출력: EPUB, PDF                         │
│  프리셋: 기술 문서                        │
│  AI 기능: 없음                           │
├─────────────────────────────────────────┤
│  판권 페이지: 예                          │
│  출판사: (없음)                          │
│  저작권: © 2026 홍길동                   │
│  ISBN: (없음)                            │
└─────────────────────────────────────────┘

진행할까요?
```

→ User confirms

---

## Pipeline Execution

After settings confirmed:

```
┌─────────────────────────────────────────────────────────────┐
│              15-STAGE PUBLISH PIPELINE                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Phase 1: Content Preparation                                │
│  ├─ [1] REASSEMBLE (content-reassembler) [if enabled]       │
│  │      └─ Chunk decomposition → Duplicate detection        │
│  │      └─ Structure reorganization                         │
│  ├─ [2] MERGE (markdown-merger)                             │
│  │      └─ Collect files → Convert Obsidian syntax          │
│  │      └─ Adjust headings → Combine into manuscript        │
│  ├─ [3] ANALYZE (ebook-analyzer)                            │
│  │      └─ Score 0-100 → Report issues                      │
│  └─ [4] SCORE CHECK                                         │
│         └─ If score < 60 → Ask user to continue             │
│                                                              │
│  Phase 2: AI Enhancement [if enabled]                        │
│  ├─ [5] EDIT (auto-editor)                                  │
│  │      └─ Fix grammar, style, formatting via xAI/OpenAI    │
│  ├─ [6] OPTIMIZE (content-optimizer)                        │
│  │      └─ Convert slides to narrative prose                │
│  └─ [7] STYLE ANALYSIS (content-style-analyzer)             │
│         └─ Auto detect content type → Recommend theme/color │
│                                                              │
│  Phase 3: Generation                                         │
│  ├─ [8] COVER (cover-generator) [if enabled]                │
│  │      └─ Generate cover image                             │
│  ├─ [9] EPUB BUILD                                          │
│  │      └─ epub-generator → .epub (with detected style)     │
│  ├─ [10] PDF BUILD [if selected]                            │
│  │      └─ pdf-generator → .pdf                             │
│  └─ [11] DOCX BUILD [if selected]                           │
│         └─ docx-generator → .docx                           │
│                                                              │
│  Phase 4: Validation                                         │
│  ├─ [12] EPUB VALIDATION                                    │
│  │      └─ Structure and integrity check                    │
│  ├─ [13] PLATFORM PREFLIGHT                                 │
│  │      └─ Kindle, Ridibooks, etc. requirements             │
│  └─ [14] AUTO-FIX [if issues found]                         │
│         └─ Apply automatic corrections                      │
│                                                              │
│  Phase 5: Output                                             │
│  └─ [15] REPORT GENERATION                                  │
│         └─ Summary, stats, next steps                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Available Profiles

| Profile | Description | Stages Used |
|---------|-------------|-------------|
| `quick` | Fast, no validation | 2, 9 only |
| `standard` | Balanced with analysis + style | 2-4, 7, 9, 12 |
| `publishing` | Full features | All 15 stages |
| `korean` | Korean optimized + style | 2-5, 7, 9, 12-13 |
| `kindle` | Amazon KDP + style | 2-4, 7, 9, 12-13 |
| `ridibooks` | Ridibooks + style | 2-4, 7, 9, 12-13 |

---

## Config File Format (Optional)

If user prefers config file:

```yaml
title: "책 제목"
author: "저자명"
language: ko

source:
  files:
    - chapter1.md
    - chapter2.md
  # OR
  folder: ./chapters

output:
  dir: ./output
  formats: [epub, pdf]
  preset: ebook

# Optional features
editing:
  enabled: false

optimize:
  enabled: false

cover:
  generate: true
  style: gradient

# 판권 정보 (EPUB에만 적용)
colophon:
  enabled: true           # 판권 페이지 생성 여부
  publisher: "출판사명"    # 출판사 (선택)
  copyright: "© 2026 저자명"  # 저작권 표시 (선택, 기본값: 자동 생성)
  isbn: "979-11-1234-567-8"   # ISBN (선택)
  edition: "초판 1쇄"      # 판/쇄 정보 (선택)
  print_date: "2026년 1월"  # 인쇄일 (선택)
```

---

## Quick Mode Defaults

When `--quick` flag is used:

| Setting | Default |
|---------|---------|
| Title | First H1 or folder name |
| Author | "Unknown" |
| Output | EPUB only |
| Preset | quick |
| AI Features | None |

---

## Output

```
════════════════════════════════════════════════════════════
  Publishing Complete!
════════════════════════════════════════════════════════════

  제목: 파이썬 입문서
  저자: 홍길동
  챕터: 5개

  Pipeline:
    ✓ 병합: 5개 파일 → manuscript.md
    ✓ 분석: 85/100
    ✓ 빌드 완료

  Output:
    📗 EPUB: output/파이썬-입문서.epub (245 KB)
    📕 PDF:  output/파이썬-입문서.pdf (1.2 MB)

════════════════════════════════════════════════════════════
```

---

## Error Handling

| Error | Action |
|-------|--------|
| No files found | Ask for correct path |
| Invalid file | Report and skip |
| Low score (<60) | Warn and ask to continue |
| Build failure | Report error, suggest fixes |

---

## Comparison: Interactive vs Config

| Aspect | Interactive | Config File |
|--------|-------------|-------------|
| 사용 시점 | 일반적인 사용 | 반복 작업, 자동화 |
| 설정 방법 | 대화로 입력 | YAML 파일 작성 |
| 유연성 | 매번 다르게 가능 | 고정된 설정 재사용 |
| 권장 | 처음 사용자 | 숙련된 사용자 |

---

## Script Integration

이 에이전트는 내부적으로 `scripts/pipeline.py`를 사용합니다.

### 직접 스크립트 실행

```bash
# 프로필 기반 실행
python scripts/pipeline.py input.md -o output/ --profile publishing

# 옵션 지정
python scripts/pipeline.py *.md -o output/ \
    --profile korean \
    --title "책 제목" \
    --author "저자" \
    --formats epub,pdf
```

### 워크플로우 러너

```bash
# 워크플로우 실행
python scripts/workflow_runner.py input.md --workflow full-pipeline

# 스킬 조합
python scripts/workflow_runner.py input.md --skills analyze,edit,epub
```

### Python API

```python
from scripts.pipeline import PipelineExecutor, PROFILES

executor = PipelineExecutor(
    input_files=[Path("book.md")],
    output_dir=Path("output/"),
    profile="publishing",
    title="My Book",
    author="Author"
)

result = executor.execute()
print(f"Success: {result.success}")
print(f"EPUB: {result.epub_path}")
print(f"PDF: {result.pdf_path}")
```
