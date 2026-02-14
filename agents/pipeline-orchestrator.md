---
name: pipeline-orchestrator
description: Unified publishing pipeline with 15-stage automated workflow and profile-based configuration. Use for complete, publication-ready ebook generation.
skills: ebook-analyzer, content-reassembler, auto-editor, content-optimizer, content-style-analyzer, markdown-merger, cover-generator, epub-generator, pdf-generator
tools: Read, Write, Edit, Bash, Glob, Grep
---

# Pipeline Orchestrator Agent

**The master agent that orchestrates the complete ebook generation workflow.**

---

## Purpose

This agent provides unified pipeline execution:
- 15-stage automated workflow (with auto style analysis)
- Profile-based configuration (quick, standard, publishing, korean, kindle, ridibooks)
- Validation-fix loop
- Comprehensive reporting
- One-command full book generation

**Use this agent when:**
- You want to generate a complete, publication-ready ebook
- You need automated quality checks and fixes
- You want platform-specific optimization
- You need a comprehensive report

**This is the recommended entry point for most ebook generation tasks.**

---

## Integrated Modules

| Module | Function |
|--------|----------|
| `analyze.py` | Quality analysis (0-100 scoring) |
| `reassemble.py` | Content reorganization |
| `auto_edit.py` | AI grammar/style editing |
| `content_optimize.py` | Slide-to-prose conversion |
| `build_epub.py` | EPUB3 generation |
| `build_pdf.py` | PDF generation |
| `cover_generator.py` | Cover image creation |
| `content_style_analyzer.py` | Auto style/theme recommendation |

---

## 15-Stage Pipeline

```
┌─────────────────────────────────────────────────────────────┐
│                    Pipeline Stages                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Phase 1: Content Preparation                               │
│  ├─ [1] Content Reassembly (if fragmented)                 │
│  ├─ [2] File Merge (Obsidian syntax conversion)            │
│  ├─ [3] Quality Analysis (0-100 score)                     │
│  └─ [4] Score Check (proceed if > 60)                      │
│                                                             │
│  Phase 2: AI Enhancement (optional)                         │
│  ├─ [5] Auto Edit (grammar/style via xAI/OpenAI)           │
│  ├─ [6] Content Optimization (slides→prose)                │
│  └─ [7] Style Analysis (auto theme/color recommendation)   │
│                                                             │
│  Phase 3: Generation                                        │
│  ├─ [8] Cover Generation (optional)                        │
│  ├─ [9] EPUB Build (with detected style)                   │
│  ├─ [10] PDF Build (optional)                              │
│  └─ [11] DOCX Build (optional)                             │
│                                                             │
│  Phase 4: Validation                                        │
│  ├─ [12] EPUB Validation (structure check)                 │
│  ├─ [13] Platform Preflight (kindle, ridibooks, etc.)      │
│  └─ [14] Auto-Fix Issues (if needed)                       │
│                                                             │
│  Phase 5: Output                                            │
│  └─ [15] Report Generation                                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Available Profiles

### quick
```yaml
description: Fast conversion without validation
quality_check: false
edit: false
optimize: false
```
**Use for**: Quick previews, development testing

### standard (Default)
```yaml
description: Balanced conversion with analysis
quality_check: true
edit: false
optimize: false
```
**Use for**: Regular ebook generation

### publishing
```yaml
description: Full features for publication
quality_check: true
edit: true
optimize: true
generate_cover: true
formats: [epub, pdf]
```
**Use for**: Final publication, commercial release

### korean
```yaml
description: Korean language optimized
language: ko
quality_check: true
edit: true
```
**Use for**: Korean language books

### kindle
```yaml
description: Amazon Kindle optimized
platform: kindle
quality_check: true
```
**Use for**: Amazon KDP publishing

### ridibooks
```yaml
description: Ridibooks platform optimized
language: ko
platform: ridibooks
quality_check: true
```
**Use for**: Ridibooks publishing

---

## Usage Examples

### Example 1: Quick EPUB Generation

**Input:**
```
Generate EPUB from my_book.md using quick profile
```

**Agent Actions:**
1. Load quick profile (minimal validation)
2. Parse markdown content
3. Generate EPUB
4. Return result immediately

**Result:** Fast EPUB generation (~5 seconds)

### Example 2: Publication-Ready EPUB

**Input:**
```
Create a publication-ready EPUB from book.md for Korean bookstores
```

**Agent Actions:**
1. Load korean profile
2. Run all 15 stages
3. AI editing for grammar
4. Auto style analysis
5. Generate cover
6. Build EPUB + PDF
7. Validate for Ridibooks
8. Generate report

**Result:**
```
✅ Pipeline completed
├── book.epub (main)
├── book.pdf (print)
├── cover.png
└── report.md
```

### Example 3: Multi-Format Publishing

**Input:**
```
Publish my book in all formats with AI enhancement
```

**Agent Actions:**
1. Load publishing profile
2. Full 15-stage pipeline
3. AI edit + optimize + style analysis
4. Generate all formats
5. Platform validation

---

## Pipeline Execution

### Via pipeline.py (권장)

```bash
# 빠른 변환
python scripts/pipeline.py book.md -o output/ --profile quick

# 표준 (분석 포함)
python scripts/pipeline.py book.md -o output/ --profile standard

# 전체 출판 (AI 편집 + 커버 + 모든 형식)
python scripts/pipeline.py *.md -o output/ --profile publishing \
    --title "My Book" --author "Author"

# 한글 최적화
python scripts/pipeline.py book.md -o output/ --profile korean

# 플랫폼별
python scripts/pipeline.py book.md -o output/ --profile kindle
python scripts/pipeline.py book.md -o output/ --profile ridibooks
```

### Via workflow_runner.py

```bash
# 워크플로우 실행
python scripts/workflow_runner.py book.md --workflow quick-convert
python scripts/workflow_runner.py book.md --workflow full-pipeline

# 스킬 조합
python scripts/workflow_runner.py book.md --skills analyze,edit,epub
```

### Via /publish command

```bash
/publish book.md --profile publishing
```

---

## Output Structure

```
output/
├── book.epub                    # Main EPUB
├── book.pdf                     # PDF version
├── cover.png                    # Generated cover
└── report.md                    # Quality report
```

---

## Integration with Other Agents

```
┌─────────────────────────────────────────────────────────────┐
│                 pipeline-orchestrator                        │
│              (Central Coordination)                          │
├─────────────────────────────────────────────────────────────┤
│                          │                                  │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐    │
│  │ quality-     │   │ validation-  │   │ epub-        │    │
│  │ linter       │   │ suite        │   │ generator    │    │
│  └──────────────┘   └──────────────┘   └──────────────┘    │
│                          │                                  │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐    │
│  │ ai-writer    │   │ publish-     │   │ quick-       │    │
│  │ (content)    │   │ pipeline     │   │ convert      │    │
│  └──────────────┘   └──────────────┘   └──────────────┘    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## When to Use This Agent vs Others

| Use Case | Recommended Agent |
|----------|-------------------|
| Complete book generation | **pipeline-orchestrator** |
| Just need EPUB conversion | epub-generator |
| Only need validation | validation-suite |
| Only need content analysis | quality-linter |
| Interactive publishing | publish-pipeline |
| Fast conversion | quick-convert |

---

## Agent Invocation

```bash
# Via Task tool
Use Task tool with:
- subagent_type: "pipeline-orchestrator"
- prompt: "Generate publication-ready EPUB from book.md using korean profile"
```

**The agent will:**
1. Select appropriate profile
2. Execute 15-stage pipeline
3. Apply validation-fix loop
4. Generate comprehensive report
5. Return publication-ready ebook

---

**The one-stop solution for professional ebook generation!**
