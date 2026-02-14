---
name: epub-generator
description: |
  Generates EPUB 3.0 files from markdown content.
  Uses Python ebooklib for high-quality output.
  Includes auto-analysis and 7 design systems.
  Falls back to manual ZIP if Python not available.
tools:
  - Read
  - Write
  - Bash
  - Glob
---

# EPUB Generator

## Trigger
- User requests EPUB creation
- After markdown-merger completes in pipeline

## Quick Start (Recommended)

### Auto Mode: 자동 분석 + 대화형 확인

```bash
# 콘텐츠를 분석하고 최적 스타일 추천
python3 scripts/build_epub.py input.md -o output.epub --auto

# 추천대로 바로 진행 (확인 생략)
python3 scripts/build_epub.py input.md -o output.epub --auto --yes
```

Auto 모드 실행 시:
```
📊 콘텐츠 분석 결과
   감지된 유형: 소설/문학 (75%)
   한글 비율: 100%
   코드 블록: 0개

🎨 스타일 추천
   디자인 시스템: classic
   한글 최적화: 예

이대로 진행할까요?
  1. 예, 추천대로 진행
  2. 디자인 시스템 변경
  3. 글씨 크기/행간 변경
  4. 전체 직접 설정
```

### Manual Mode: 직접 디자인 시스템 지정

```bash
# 디자인 시스템 지정
python3 scripts/build_epub.py input.md -o output.epub \
  --design-system editorial

# 판권 정보 추가
python3 scripts/build_epub.py input.md -o output.epub \
  --design-system classic \
  --colophon --publisher "출판사" --isbn "978-89-00000-00-0"
```

## Options

| Option | Description |
|--------|-------------|
| `-o` | Output EPUB path (required) |
| `-t` | Book title |
| `-a` | Author name |
| `-l` | Language code (default: ko) |
| `--cover` | Cover image path |
| `--auto` | 자동 분석 + 대화형 확인 모드 |
| `-y, --yes` | --auto와 함께: 추천대로 바로 진행 |
| `--design-system` | 디자인 시스템 (7종: minimal, editorial, classic, swiss, soft, dark, academic) |
| `--korean` | Korean typography (default: on) |
| `--split-level` | 챕터 분리 레벨 (1=H1, 2=H2, 3=H3, 기본: 1) |
| `--no-split` | Don't split chapters |
| `--json` | Output result as JSON |
| `--list-designs` | Show available design systems |

### Colophon (판권) Options

| Option | Description |
|--------|-------------|
| `--colophon` | 판권 페이지 포함 |
| `--no-colophon` | 판권 페이지 제외 |
| `--publisher` | 출판사 이름 |
| `--copyright` | 저작권 표시 |
| `--isbn` | ISBN 번호 |
| `--edition` | 판차 (예: 초판, 2판) |
| `--print-date` | 발행일 (예: 2026-01-17) |

## Chapter Split Options

챕터 분리 레벨을 지정하여 EPUB 구조를 조절할 수 있습니다:

```bash
# H1(#)에서만 분리 - 큰 챕터 단위
python3 scripts/build_epub.py input.md -o output.epub --split-level 1

# H2(##)에서 분리 - 기본값
python3 scripts/build_epub.py input.md -o output.epub --split-level 2

# H3(###)에서 분리 - 세부 단위
python3 scripts/build_epub.py input.md -o output.epub --split-level 3

# 분리 없음 - 단일 챕터
python3 scripts/build_epub.py input.md -o output.epub --no-split
```

| 옵션 | 분리 기준 | 용도 |
|------|----------|------|
| `--split-level 1` | H1 (#) | 장(Chapter) 단위 (기본, 권장) |
| `--split-level 2` | H2 (##) | 절(Section) 단위 |
| `--split-level 3` | H3 (###) | 소절 단위 |
| `--no-split` | 없음 | 단일 문서 |

## Design Systems (7)

```bash
python3 scripts/build_epub.py --list-designs
```

| 시스템 | 설명 | 적합한 콘텐츠 |
|--------|------|--------------|
| `minimal` | 미니멀 (기본값) | 기술서, 매뉴얼 |
| `editorial` | 잡지 스타일, 드롭캡 | 에세이, 매거진 |
| `classic` | 전통적 책, 세리프 | 문학, 역사 |
| `swiss` | 강한 그리드, 고대비 | 기술서, 매뉴얼 |
| `soft` | 둥근 모서리, 그림자 | 자기계발, 교육 |
| `dark` | 어두운 배경 | 기술서, 야간 독서 |
| `academic` | 학술 스타일, 각주 | 논문, 학술서 |

## Auto Analysis Features

콘텐츠 자동 분석 항목:

| 분석 항목 | 영향 |
|----------|------|
| 코드 블록 수 | → 기술서 디자인 추천 (swiss, minimal) |
| 대화문 비율 | → 소설 디자인 추천 (classic, editorial) |
| 한글 비율 | → 한글 최적화, 행간 조정 |
| 평균 문단 길이 | → 시집/에세이 감지 (editorial) |
| 테이블/리스트 | → 매뉴얼 디자인 추천 (minimal, swiss) |

## Method 2: Manual EPUB (Fallback)

If Python not available, create EPUB manually:

### Step 1: Create Working Directory
```bash
mkdir -p output_epub/META-INF output_epub/OEBPS/images
```

### Step 2: Create mimetype
Write exactly: `application/epub+zip` (no newline, no BOM)

### Step 3: Create container.xml
```xml
<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
```

### Step 4: Convert Markdown to XHTML
Split content at H2 boundaries and wrap in XHTML template.

### Step 5: Create content.opf
Include metadata, manifest, and spine.

### Step 6: Create nav.xhtml (TOC)

### Step 7: Package as EPUB
```bash
cd output_epub
zip -X0 ../output.epub mimetype
zip -rX9 ../output.epub META-INF OEBPS
cd ..
rm -rf output_epub
```

**Critical**: mimetype must be first and uncompressed (-0 flag)

## Input
- Merged markdown content (string or file path)
- Metadata: title, author, language, publisher, isbn
- Options: design-system (7종), split_chapters, include_cover, colophon

## Output

Python script output (JSON):
```json
{
  "success": true,
  "output": "output/book.epub",
  "title": "Book Title",
  "chapters": 12,
  "size_kb": 245.3
}
```

Report format:
```
═══════════════════════════════════════════════════════
  EPUB GENERATED
═══════════════════════════════════════════════════════

  Output: output/book-title.epub
  Size: 245 KB
  Chapters: 12
  Method: Python (ebooklib)

  Preview: open output/book-title.epub

═══════════════════════════════════════════════════════
```

## Validation

After creation, optionally validate:
```bash
java -jar epubcheck.jar output.epub
```

## Pipeline Integration

이 스킬은 `scripts/pipeline.py`에서 자동으로 호출됩니다.

```bash
# 파이프라인으로 EPUB 생성
python scripts/pipeline.py input.md -o output/ --profile quick

# 워크플로우로 EPUB 생성
python scripts/workflow_runner.py input.md --workflow quick-convert
```

## References
- See references/epub-structure.md for detailed specs
- See references/xhtml-template.md for chapter template
- See references/content-opf.md for manifest format
