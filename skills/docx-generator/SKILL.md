---
name: docx-generator
description: |
  Generates Microsoft Word (DOCX) files from markdown content.
  Uses Python python-docx for native DOCX output.
  Falls back to pandoc if Python not available.
tools:
  - Read
  - Write
  - Bash
---

# DOCX Generator

## Trigger
- User requests Word/DOCX output
- Pipeline build step with DOCX format
- Editable document needed for collaboration

## Method Selection

### Method 1: Python Script (Recommended)

Check if Python and python-docx are available:
```bash
python3 scripts/build_docx.py --help
```

If available, use the Python script:
```bash
python3 scripts/build_docx.py input.md \
  -o output.docx \
  -t "Document Title" \
  -a "Author Name" \
  --design-system minimal \
  --json
```

Options:
| Option | Description |
|--------|-------------|
| `-o` | Output DOCX path (required) |
| `-t` | Document title |
| `-a` | Author name |
| `--design-system` | 디자인 시스템 (7종: minimal, editorial, classic, swiss, soft, dark, academic) |
| `--json` | Output result as JSON |

### Method 2: Pandoc (Fallback)

```bash
# Check availability
which pandoc

# Basic conversion
pandoc input.md -o output.docx

# With options
pandoc input.md \
  -o output.docx \
  --metadata title="Document Title" \
  --metadata author="Author Name" \
  --toc \
  --toc-depth=3 \
  --reference-doc=reference.docx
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

## Features

### Supported Markdown
- Headings (H1-H6)
- Paragraphs with inline formatting (**bold**, *italic*, `code`)
- Bullet lists
- Numbered lists
- Code blocks (monospace)
- Blockquotes
- Horizontal rules

### Document Properties
- Title
- Author
- Custom styles per design system

## Output

Python script output (JSON):
```json
{
  "success": true,
  "output": "output/document.docx",
  "title": "Document Title",
  "author": "Author Name",
  "size_kb": 156.2,
  "design_system": "minimal"
}
```

Report format:
```
═══════════════════════════════════════════════════════
  DOCX GENERATED
═══════════════════════════════════════════════════════

  Output: output/document.docx
  Size: 156 KB
  Method: Python (python-docx)

  Open: open output/document.docx

═══════════════════════════════════════════════════════
```

## Fallback: Manual Instructions

If no tools available:
```
═══════════════════════════════════════════════════════
  DOCX GENERATION - MANUAL STEPS
═══════════════════════════════════════════════════════

  No DOCX tools found. Options:

  1. Install python-docx (recommended):
     pip install python-docx

  2. Install pandoc:
     brew install pandoc

  3. Use online converter:
     - pandoc.org/try
     - cloudconvert.com

═══════════════════════════════════════════════════════
```

## Known Limitations

- Complex tables may need manual adjustment
- Images require absolute paths
- Some markdown extensions not supported
- Custom styles require reference document

## References
- See references/docx-styles.md for style customization
- See references/pandoc-options.md for full option list
