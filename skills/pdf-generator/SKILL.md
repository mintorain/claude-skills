---
name: pdf-generator
description: |
  Generates PDF files from markdown content.
  Uses Python WeasyPrint for high-quality output.
  Falls back to wkhtmltopdf/Chrome if Python not available.
tools:
  - Read
  - Write
  - Bash
---

# PDF Generator

## Trigger
- User requests PDF output
- Pipeline build step with PDF format
- Print-ready document needed

## Method Selection

### Method 1: Python Script (Recommended)

Check if Python and WeasyPrint are available:
```bash
python3 scripts/build_pdf.py --help
```

If available, use the Python script for high-quality PDF:
```bash
python3 scripts/build_pdf.py input.md \
  -o output.pdf \
  -t "Book Title" \
  -a "Author Name" \
  --design-system minimal \
  --page-size A4 \
  --margin 2cm \
  --json
```

Options:
| Option | Description |
|--------|-------------|
| `-o` | Output PDF path (required) |
| `-t` | Document title |
| `-a` | Author name |
| `--design-system` | 디자인 시스템 (7종: minimal, editorial, classic, swiss, soft, dark, academic) |
| `--page-size` | A4, A5, Letter, Legal |
| `--margin` | Page margin (e.g., 2cm, 1in) |
| `--json` | Output result as JSON |

### Method 2: wkhtmltopdf (Fallback 1)

```bash
# Check availability
which wkhtmltopdf

# Convert
wkhtmltopdf \
  --enable-local-file-access \
  --page-size A4 \
  --margin-top 20mm \
  --margin-bottom 20mm \
  --margin-left 20mm \
  --margin-right 20mm \
  --encoding utf-8 \
  input.html output.pdf
```

### Method 3: Chrome Headless (Fallback 2)

```bash
google-chrome \
  --headless \
  --disable-gpu \
  --print-to-pdf=output.pdf \
  --no-pdf-header-footer \
  input.html
```

### Method 4: Pandoc (Fallback 3)

```bash
pandoc input.md \
  -o output.pdf \
  --pdf-engine=xelatex \
  -V geometry:margin=2cm \
  -V mainfont="Apple SD Gothic Neo"
```

## Design Systems

| 시스템 | 설명 | 적합한 콘텐츠 |
|--------|------|--------------|
| `minimal` | 미니멀 (기본값) | 기술서, 매뉴얼 |
| `editorial` | 잡지 스타일, 드롭캡 | 에세이, 매거진 |
| `classic` | 전통적 책, 세리프 | 문학, 역사 |
| `swiss` | 강한 그리드, 고대비 | 기술서, 매뉴얼 |
| `soft` | 둥근 모서리, 그림자 | 자기계발, 교육 |
| `dark` | 어두운 배경 | 기술서, 야간 독서 |
| `academic` | 학술 스타일, 각주 | 논문, 학술서 |

## Page Sizes

| Size | Dimensions |
|------|------------|
| A4 | 210mm × 297mm |
| A5 | 148mm × 210mm |
| Letter | 8.5in × 11in |
| Legal | 8.5in × 14in |

## Output

Python script output (JSON):
```json
{
  "success": true,
  "output": "output/book.pdf",
  "title": "Book Title",
  "size_kb": 1245.8,
  "page_size": "A4",
  "design_system": "minimal"
}
```

Report format:
```
═══════════════════════════════════════════════════════
  PDF GENERATED
═══════════════════════════════════════════════════════

  Output: output/book-title.pdf
  Size: 1.2 MB
  Pages: ~45 (estimated)
  Method: Python (WeasyPrint)

  Preview: open output/book-title.pdf

═══════════════════════════════════════════════════════
```

## Fallback: Manual Instructions

If no PDF tools available:
```
═══════════════════════════════════════════════════════
  PDF GENERATION - MANUAL STEPS
═══════════════════════════════════════════════════════

  No PDF tools found. Options:

  1. Install WeasyPrint (recommended):
     pip install weasyprint

  2. Install wkhtmltopdf:
     brew install wkhtmltopdf

  3. Use browser:
     - Open HTML file in browser
     - Press Cmd+P / Ctrl+P
     - Select "Save as PDF"

═══════════════════════════════════════════════════════
```

## References
- See references/page-layouts.md for layout options
- See references/css-print.md for print CSS rules
