---
name: generate-epub
description: Quick EPUB generation from markdown files
trigger: /generate-epub
skill: epub-generator
---

# /generate-epub Command

**Quick EPUB generation from markdown files.**

---

## Usage

```
/generate-epub                    # Auto-detect markdown files
/generate-epub book.md            # Single file
/generate-epub *.md               # Multiple files
/generate-epub ./chapters         # From folder
```

---

## Task

Generate an EPUB file from markdown content following these steps:

### 1. Discover Source Files

```bash
# Find all markdown files in the project
find . -name "*.md" -type f | grep -v node_modules | grep -v .git | grep -v README
```

**Organize by priority:**
- Look for `chapters/`, `content/`, or `manuscript/` directories first
- Check for files with YAML frontmatter
- Identify chapter structure (H1 headers)

### 2. Quick Validation

Before generating, check:
- [ ] At least one H1 header exists (for TOC)
- [ ] Code fences are properly closed
- [ ] YAML frontmatter is valid (if present)

### 3. Generate EPUB

```python
from pathlib import Path
import sys

# Run build script
python scripts/build_epub.py input.md -o output/book.epub
```

### 4. Validate Output

```bash
# Check file integrity
unzip -t output/book.epub

# Check size
ls -lh output/book.epub
```

### 5. Report Results

Provide:
- ✅ Success confirmation
- 📊 File statistics (size, chapters)
- 📥 Output path
- ⚠️ Any warnings

---

## Options

| Option | Description |
|--------|-------------|
| `-o, --output` | Output file path |
| `--design-system` | 디자인 시스템 (minimal, editorial, classic, swiss, soft, dark, academic) |
| `--title` | Book title (overrides frontmatter) |
| `--author` | Author name (overrides frontmatter) |

## 디자인 시스템

| 시스템 | 설명 | 적합한 콘텐츠 |
|--------|------|--------------|
| minimal | 미니멀, 절제된 타이포그래피 | 기술서, 매뉴얼 |
| editorial | 잡지 스타일, 드롭캡 | 에세이, 매거진 |
| classic | 전통적 책, 세리프, 크림색 | 문학, 역사 |
| swiss | 강한 그리드, 높은 대비 | 기술서, 매뉴얼 |
| soft | 둥근 모서리, 부드러운 그림자 | 자기계발, 교육 |
| dark | 어두운 배경 | 기술서, 야간 독서 |
| academic | 학술 스타일, 각주 | 논문, 학술서 |

---

## Example Session

```
User: /generate-epub

Claude: I'll generate an EPUB from your markdown files.

[Scans for markdown files]
Found: 5 markdown files in chapters/

[Validates structure]
✅ 5 H1 headers detected
✅ All code fences closed
✅ Valid YAML frontmatter

[Generates EPUB]
✅ Generated: output/my-book.epub (342 KB)

📊 Contents:
- 5 chapters
- 20 sections
- Syntax highlighting: monokai

📥 Output: output/my-book.epub
```

---

## Notes

- If multiple markdown files exist, they will be combined in alphabetical order
- Use YAML frontmatter to specify metadata (title, author, etc.)
- Output directory is `output/` by default
- For full publishing with AI features, use `/publish` instead
