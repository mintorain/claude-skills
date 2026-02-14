# Skills Overview

This folder contains all skills for the mdbook-skills project.

**Version:** 2.3.0
**Last Updated:** 2026-01-17

---

## Recent Improvements (v2.3.0)

### Completed Enhancements

| # | Improvement | Description |
|---|-------------|-------------|
| 1 | **Pipeline Orchestrator** | `pipeline.py` - 15-stage automated workflow with profiles |
| 2 | **Workflow Runner** | `workflow_runner.py` - Lightweight skill combination runner |
| 3 | **Content Style Analyzer** | Auto content analysis + style recommendation |
| 4 | **DOCX Generator** | `build_docx.py` - Microsoft Word 출력 지원 |
| 5 | **EAA 2025 Profile** | EU 접근성 법규 준수 프로필 추가 |
| 6 | **7 Design Systems** | minimal, editorial, classic, swiss, soft, dark, academic |
| 7 | **AI Module** | Centralized AI provider management (xAI, OpenAI) |
| 8 | **Skill Triggers** | `skill-rules.json` - Automatic activation via keywords/patterns |
| 9 | **Profile System** | 7 profiles (quick, standard, publishing, korean, kindle, ridibooks, eaa) |
| 10 | **8 Agents** | Specialized agents for different workflows |

### Key Features
- **Pipeline Orchestrator** - Single command for complete publishing
- **Workflow Runner** - Mix and match skills easily
- **Auto Style Analysis** - Detect content type and recommend optimal theme
- `.env` file support for API keys
- Python script implementations for all skills
- Syntax highlighting with Pygments
- Font subsetting support
- Korean typography optimization

---

## Skills

| Skill | Description | Scripts |
|-------|-------------|---------|
| `ebook-analyzer` | Analyze markdown for ebook readiness (0-100 scoring) | analyze.py |
| `content-reassembler` | Reorganize content, detect duplicates | reassemble.py |
| `auto-editor` | AI-powered grammar/style editing (xAI/OpenAI) | auto_edit.py |
| `content-optimizer` | Convert slides to narrative prose (xAI/OpenAI) | content_optimize.py |
| `content-style-analyzer` | Auto content analysis + style recommendation | content_style_analyzer.py |
| `markdown-merger` | Merge files with Obsidian syntax conversion | (built-in) |
| `epub-generator` | Generate EPUB3 with syntax highlighting + themes | build_epub.py |
| `pdf-generator` | Generate PDF with professional styling | build_pdf.py |
| `docx-generator` | Generate Microsoft Word (DOCX) files | build_docx.py |
| `cover-generator` | Generate book cover images | generate_cover.py |

---

## Configuration

- **skill-rules.json**: Defines trigger keywords, patterns, and skill combinations
- **.env**: API keys for AI services (XAI_API_KEY, OPENAI_API_KEY)
- **.env.example**: Template for environment variables

---

## Skill Combinations (Workflows)

| Workflow | Skills | Trigger |
|----------|--------|---------|
| Quick Convert | epub-generator | "빠른 변환", "quick convert" |
| Styled Convert | style-analyzer + epub-generator | "스타일 변환", "--auto-style" |
| Full Pipeline | All skills (including style) | "전체 파이프라인", "full pipeline" |
| Quality Pipeline | analyzer + editor + optimizer | "품질 개선", "quality check" |
| AI Enhanced | editor + optimizer + generators | "AI 편집", "smart publishing" |

---

## Profiles

| Profile | Description | Use Case |
|---------|-------------|----------|
| `quick` | Fast conversion, no validation | Testing, previews |
| `standard` | Balanced with analysis | Regular ebook generation |
| `publishing` | Full features, all formats | Commercial publishing |
| `korean` | Korean language optimized | 한글 전자책 |
| `kindle` | Amazon Kindle optimized | KDP publishing |
| `ridibooks` | Ridibooks platform optimized | 리디북스 출판 |
| `eaa` | EAA 2025 accessibility compliance (EU) | EU 시장 접근성 준수 |

### Running with Profile

```bash
# Pipeline Orchestrator (권장)
python scripts/pipeline.py input.md -o output/ --profile quick
python scripts/pipeline.py input.md -o output/ --profile publishing --title "My Book"
python scripts/pipeline.py *.md -o output/ --profile korean --formats epub,pdf

# Workflow Runner (스킬 조합)
python scripts/workflow_runner.py input.md --workflow quick-convert
python scripts/workflow_runner.py input.md --skills analyze,edit,epub

# 개별 스크립트
python scripts/build_epub.py input.md -o output.epub --preset ebook
```

---

## Pipeline Orchestrator

**scripts/pipeline.py** - 15단계 통합 파이프라인

```bash
# 사용법
python scripts/pipeline.py <files> -o <output_dir> [options]

# 옵션
--profile      프로필 (quick, standard, publishing, korean, kindle, ridibooks)
--title        책 제목
--author       저자
--formats      출력 형식 (epub,pdf,docx)
--auto-style   콘텐츠 자동 분석 + 스타일 추천
--no-auto-style 스타일 자동 분석 비활성화
--split-level  챕터 분리 레벨 (1=H1, 2=H2, 3=H3, 기본: 1)
--provider     AI 제공자 (xai, openai)
--json         JSON 출력
```

**예시:**
```bash
# 빠른 변환
python scripts/pipeline.py book.md -o output/ --profile quick

# 전체 출판 (AI 편집 + 스타일 분석 + 커버 + EPUB + PDF)
python scripts/pipeline.py *.md -o output/ --profile publishing --title "My Book"

# 한글 최적화 + 자동 스타일
python scripts/pipeline.py book.md -o output/ --profile korean --auto-style

# H1에서만 챕터 분리 (큰 단위)
python scripts/pipeline.py book.md -o output/ --split-level 1
```

---

## Workflow Runner

**scripts/workflow_runner.py** - 경량 스킬 조합 러너

```bash
# 워크플로우 실행
python scripts/workflow_runner.py input.md --workflow quick-convert
python scripts/workflow_runner.py input.md --workflow styled-convert
python scripts/workflow_runner.py input.md --workflow full-pipeline

# 개별 스킬 조합 + 자동 스타일
python scripts/workflow_runner.py input.md --skills analyze,epub --auto-style

# H1에서만 챕터 분리
python scripts/workflow_runner.py input.md --workflow styled-convert --split-level 1

# 워크플로우 목록
python scripts/workflow_runner.py input.md --list
```

**사용 가능한 워크플로우:**
| Workflow | Skills |
|----------|--------|
| quick-convert | epub |
| styled-convert | style, epub |
| full-pipeline | analyze, edit, optimize, style, cover, epub, pdf |
| quality-pipeline | analyze, edit, optimize |
| ai-enhanced | edit, optimize, epub, pdf |

---

## Integrated Pipeline

Use the unified pipeline for complete workflows:

```bash
# Via pipeline.py
python scripts/pipeline.py *.md -o output/ --profile publishing

# Via pipeline.py with auto-style
python scripts/pipeline.py *.md -o output/ --auto-style

# Via /publish command
/publish *.md --profile publishing
```

**15-Stage Pipeline:**

```
Phase 1: Content Preparation
├─ [01] Reassemble    - 콘텐츠 재구성 (청크 분해, 중복 제거)
├─ [02] Merge         - 파일 병합 (Obsidian 변환, 헤딩 조정)
├─ [03] Analyze       - 품질 분석 (0-100 점수)
└─ [04] Score Check   - 점수 확인 (proceed if > 60)

Phase 2: AI Enhancement (optional)
├─ [05] Edit          - AI 편집 (grammar/style)
├─ [06] Optimize      - 콘텐츠 최적화 (slides→prose)
└─ [07] Style Analysis - 스타일 자동 분석

Phase 3: Generation
├─ [08] Cover         - 커버 생성 (optional)
├─ [09] EPUB          - EPUB 빌드
├─ [10] PDF           - PDF 빌드 (optional)
└─ [11] DOCX          - DOCX 빌드 (optional)

Phase 4: Validation
├─ [12] Validate      - EPUB 검증 (구조/내용)
├─ [13] Preflight     - 플랫폼 프리플라이트
└─ [14] Autofix       - 자동 수정

Phase 5: Output
└─ [15] Report        - 리포트 생성
```

---

## AI Module

Centralized AI provider management:

```python
from scripts.editor.llm import create_llm_client, LLMProvider

# Create client (auto-loads .env)
client = create_llm_client(LLMProvider.XAI, api_key)

# Generate response
response = client.generate(prompt)
print(f"Cost: ${response.cost:.4f}")
```

### Environment Setup

Create `.env` file:

```bash
XAI_API_KEY=xai-your-api-key-here
OPENAI_API_KEY=sk-your-api-key-here
```

### Default Models

| Provider | Model | Input Cost | Output Cost |
|----------|-------|------------|-------------|
| xAI | grok-4-1-fast-reasoning | $0.0002/1K | $0.0005/1K |
| OpenAI | gpt-4o | $0.005/1K | $0.015/1K |

---

## Individual Skill Usage

### ebook-analyzer

```python
from scripts.analyzer.analyze import analyze_markdown

result = analyze_markdown(content)
print(f"Score: {result.overall_score}/100")
print(f"Readiness: {result.readiness_level}")
```

### auto-editor

```python
from scripts.editor.auto_edit import auto_edit

result = auto_edit(content, provider="xai")
print(f"Patches: {len(result.patches)}")
print(f"Cost: ${result.cost:.4f}")
```

### content-optimizer

```python
from scripts.editor.content_optimize import optimize_content

result = optimize_content(content, provider="xai")
print(f"Optimized: {len(result.content)} chars")
```

### epub-generator

```python
from scripts.build_epub import build_epub

result = build_epub(
    input_path="book.md",
    output_path="book.epub",
    preset="ebook"
)
print(f"Size: {result['size_kb']} KB")
```

---

## Folder Structure

```
.claude/
├── skills/
│   ├── skill-rules.json          # Trigger configuration
│   ├── SKILLS_OVERVIEW.md        # This file
│   ├── ebook-analyzer/
│   │   └── SKILL.md
│   ├── content-reassembler/
│   │   └── SKILL.md
│   ├── auto-editor/
│   │   └── SKILL.md
│   ├── content-optimizer/
│   │   └── SKILL.md
│   ├── content-style-analyzer/   # ★ NEW
│   │   └── SKILL.md
│   ├── markdown-merger/
│   │   └── SKILL.md
│   ├── epub-generator/
│   │   └── SKILL.md
│   ├── pdf-generator/
│   │   └── SKILL.md
│   ├── docx-generator/
│   │   └── SKILL.md
│   └── cover-generator/
│       └── SKILL.md
├── agents/
│   ├── pipeline-orchestrator.md  # Master orchestration
│   ├── publish-pipeline.md       # Interactive publishing
│   ├── epub-generator.md         # EPUB generation
│   ├── validation-suite.md       # Validation
│   ├── quality-linter.md         # Quality checking
│   ├── ai-writer.md              # AI content enhancement
│   ├── quality-check.md          # Quick analysis
│   └── quick-convert.md          # Fast conversion
├── commands/
│   ├── publish.md
│   ├── analyze.md
│   ├── convert.md
│   └── ...
└── settings.local.json

scripts/
├── pipeline.py              # ★ 15단계 통합 파이프라인
├── workflow_runner.py       # ★ 스킬 조합 러너
├── content_style_analyzer.py # ★ 스타일 분석
├── epub_styles.py           # 7개 디자인 시스템 CSS
├── analyzer/
│   └── ebook_analyzer.py
├── reassembler/
│   └── content_reassembler.py
├── merger/
│   └── markdown_merger.py
├── optimizer/
│   ├── content_optimizer.py
│   └── transformer.py
├── editor/
│   ├── auto_editor.py
│   ├── env.py
│   └── llm/
│       ├── constants.py
│       ├── client.py
│       ├── xai_client.py
│       └── openai_client.py
├── converters/
│   ├── docx_to_md.py
│   └── txt_to_md.py
├── build_epub.py
├── build_pdf.py
├── build_docx.py
├── generate_cover.py
├── image_optimizer.py
├── analyze.py               # CLI 래퍼
├── reassemble.py            # CLI 래퍼
├── merge_markdown.py        # CLI 래퍼
├── auto_edit.py             # CLI 래퍼
└── content_optimize.py      # CLI 래퍼
```

---

## Requirements

```bash
pip install -r requirements.txt
```

Key dependencies:
- `openai>=1.0.0` - API client for xAI/OpenAI
- `python-dotenv>=1.0.0` - Environment variable loading
- `ebooklib>=0.18` - EPUB file creation
- `mistune>=3.0.0` - Markdown parsing
- `Pygments>=2.0.0` - Syntax highlighting
- `weasyprint>=60.0` - PDF generation
- `Pillow>=10.0.0` - Image processing

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 2.3.0 | 2026-01-17 | DOCX generator, EAA profile, 7 design systems, document sync |
| 2.2.0 | 2026-01-03 | Content style analyzer, 15-stage pipeline, 20+ themes, auto-style |
| 2.1.0 | 2026-01-03 | Pipeline orchestrator, workflow runner, 8 agents |
| 2.0.0 | 2026-01-03 | Unified pipeline, skill triggers, profiles |
| 1.0.0 | 2026-01-02 | Initial release with 8 skills |

---

## Agents

| Agent | Purpose | Skills Used |
|-------|---------|-------------|
| pipeline-orchestrator | Master 15-stage workflow | All |
| publish-pipeline | Interactive publishing | All |
| epub-generator | Autonomous EPUB generation | merger, epub-gen |
| validation-suite | Comprehensive validation | analyzer |
| quality-linter | Markdown quality checking | analyzer |
| ai-writer | AI-assisted content enhancement | auto-editor, content-optimizer |
| quality-check | Quick analysis | analyzer |
| quick-convert | Fast conversion | merger, epub-gen |

---

**Ready to publish? Say "책 만들어줘" to get started!**
