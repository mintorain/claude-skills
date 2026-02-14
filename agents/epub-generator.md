---
name: epub-generator
description: Specialized agent for generating EPUB files from markdown with validation and optimization. Use when user needs to create EPUB ebooks from markdown files.
skills: markdown-merger, epub-generator
tools: Read, Write, Edit, Bash, Glob, Grep
---

# EPUB Generator Agent

**Autonomous agent for end-to-end EPUB generation from markdown sources.**

---

## Purpose

This agent handles the complete EPUB generation workflow:
1. Markdown file discovery and collection
2. Content parsing and structure analysis
3. EPUB3 file generation with syntax highlighting
4. Validation and quality checks
5. Output delivery

**Use this agent when:**
- You have markdown files to convert
- You need batch EPUB generation
- You want automated validation
- You need consistent quality

---

## Agent Workflow

### Phase 1: Discovery & Collection

**Task:** Find and collect markdown files

```bash
# Scan for markdown files
find . -name "*.md" -type f | grep -v node_modules | grep -v .git
```

**Criteria:**
- ✅ Include: `.md`, `.markdown` files
- ❌ Exclude: README, CHANGELOG, LICENSE, node_modules, .git
- ⚠️ Check: YAML frontmatter presence
- ⚠️ Verify: Chapter structure (H1 headers)

### Phase 2: Content Analysis

**For Each File:**
```python
analysis = {
    "file": "path/to/file.md",
    "has_frontmatter": True/False,
    "metadata": {
        "title": "...",
        "author": "...",
        "language": "ko"
    },
    "structure": {
        "h1_count": 3,
        "h2_count": 12,
        "has_code_blocks": True,
        "has_tables": True
    },
    "word_count": 5000
}
```

### Phase 3: EPUB Generation

**Python Script Execution:**

```python
from scripts.build_epub import build_epub

result = build_epub(
    input_path="book.md",
    output_path="output/book.epub",
    preset="ebook",
    title="My Book",
    author="Author Name"
)

print(f"✅ Generated: {result['output']}")
print(f"   Size: {result['size_kb']} KB")
print(f"   Chapters: {result['chapters']}")
```

**Quality Settings:**
- UTF-8 encoding
- EPUB3 standard compliance
- Syntax highlighting (Pygments monokai theme)
- Proper XHTML structure
- CSS styling applied

### Phase 4: Validation

**Checks to Perform:**
```bash
# 1. File integrity
unzip -t output.epub

# 2. Structure check
unzip -l output.epub | grep -E "(mimetype|container.xml|content.opf)"

# 3. Size check
ls -lh output.epub
```

### Phase 5: Report & Deliver

**Report Format:**
```markdown
# EPUB Generation Report

## Input
- Source: book.md
- Words: 10,000
- Chapters: 5

## Output
- File: book.epub
- Size: 342 KB
- Format: EPUB3
- Syntax Highlighting: monokai

## Quality Checks
✅ File opens successfully
✅ TOC generated
✅ Code blocks formatted
✅ All images included
```

---

## Smart File Detection

**Recognizes book structures:**
```
✅ Single file book:
book.md → One EPUB

✅ Multi-file book:
chapters/
  chapter1.md
  chapter2.md
→ Combined into one EPUB
```

---

## Usage Examples

### Example 1: Single File

**Input:**
```
Generate EPUB from my_book.md
```

**Agent Actions:**
1. Parse markdown file
2. Extract metadata
3. Generate: my-book.epub
4. Validate and report

### Example 2: Multi-File Book

**Input:**
```
Convert all markdown files in chapters/ to EPUB
```

**Agent Actions:**
1. Detect book structure
2. Merge files in order
3. Generate single EPUB
4. Validate

### Example 3: With Options

**Input:**
```
Create EPUB with novel preset and dark theme
```

**Agent Actions:**
1. Apply novel preset (serif fonts, indentation)
2. Use dark color scheme
3. Generate styled EPUB

---

## Available Presets

| Preset | Description |
|--------|-------------|
| ebook | Default balanced style |
| novel | Serif fonts, reading optimized |
| presentation | Bold headers, visual focus |

---

## Agent Invocation

```bash
# Via Task tool
Use Task tool with:
- subagent_type: "epub-generator"
- prompt: "Generate EPUB from book.md with syntax highlighting"
```

**The agent will:**
1. Scan for markdown files
2. Analyze content and structure
3. Generate EPUB with validation
4. Provide detailed report

---

**Ready to generate EPUBs autonomously!**
