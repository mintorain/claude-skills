---
name: content-style-analyzer
description: |
  Analyzes markdown content and recommends optimal EPUB styles.
  Detects content type (technical, novel, essay, etc.) automatically.
  Recommends theme, color scheme, and typography settings.
tools:
  - Read
  - Bash
---

# Content Style Analyzer

## Trigger
- User wants to analyze content before EPUB generation
- User asks for style recommendations
- Before epub-generator in pipeline (auto mode)

## Quick Start

### CLI Usage

```bash
# 콘텐츠 분석 + 스타일 추천
python3 scripts/content_style_analyzer.py input.md

# JSON 출력
python3 scripts/content_style_analyzer.py input.md --json

# 간단 출력
python3 scripts/content_style_analyzer.py input.md --simple
```

### Python API

```python
from content_style_analyzer import analyze_and_recommend, print_analysis_report

# 분석 및 추천
result = analyze_and_recommend(markdown_content)

print(result.content_type)  # ContentType.TECHNICAL
print(result.theme)         # "tech-programming"
print(result.color)         # "light"
print(result.confidence)    # 0.85

# 보고서 출력
report = print_analysis_report(result)
print(report)
```

## Content Type Detection

콘텐츠 특성을 분석하여 유형을 자동 감지합니다:

| 분석 항목 | 감지 유형 |
|----------|----------|
| 코드 블록 비율 높음 | technical (기술서) |
| 대화문 비율 높음 | novel (소설) |
| 짧은 문단 + 한글 | essay/poetry |
| 테이블/리스트 많음 | education (교과서) |
| 참고문헌 패턴 | academic (학술) |

### 지원 유형

- `technical` - 기술서/프로그래밍
- `novel` - 소설/문학
- `essay` - 에세이
- `academic` - 학술/논문
- `education` - 교육/교과서
- `poetry` - 시집
- `selfhelp` - 자기계발
- `children` - 어린이
- `business` - 경제/경영

## Style Recommendation

### Theme Mapping

| 콘텐츠 유형 | 추천 테마 |
|------------|----------|
| technical | tech-programming |
| novel | novel-literary |
| essay | essay |
| academic | academic-thesis |
| education | edu-textbook |
| poetry | poetry |

### Color Mapping

| 조건 | 추천 색상 |
|------|----------|
| 기술서 | light, dark |
| 소설 (한글) | cream, sepia |
| 학술 | light |
| 시집 | paper, cream |

## Output Format

### 분석 보고서

```
📊 콘텐츠 분석 결과
═══════════════════════════════════════

📝 기본 정보
   총 글자 수: 15,234
   총 단어 수: 2,845
   한글 비율: 95%

📖 구조 분석
   제목 수: 12 (H1: 1, H2: 8, H3: 3)
   문단 수: 45
   평균 문단 길이: 120자

💻 코드 분석
   코드 블록: 0개
   인라인 코드: 5개

🎯 감지된 유형: 소설/문학 (85%)

🎨 스타일 추천
   테마: novel-literary
   색상: cream
   한글 최적화: 예
```

### JSON 출력

```json
{
  "content_type": "novel",
  "confidence": 0.85,
  "theme": "novel-literary",
  "color": "cream",
  "korean": true,
  "analysis": {
    "total_chars": 15234,
    "korean_ratio": 0.95,
    "dialog_ratio": 0.35,
    "code_block_count": 0
  }
}
```

## Pipeline Integration

### pipeline.py (15단계)

```
Phase 2: AI Enhancement
  [5] Auto Edit
  [6] Optimize
  [7] Style Analysis  ← content-style-analyzer
```

```bash
# 파이프라인에서 자동 실행
python scripts/pipeline.py input.md -o output/ --auto-style
```

### workflow_runner.py

```bash
# style 스킬로 사용
python scripts/workflow_runner.py input.md --workflow styled-convert

# 또는 --auto-style 옵션
python scripts/workflow_runner.py input.md --skills epub --auto-style
```

## Analysis Details

### ContentAnalysis 필드

| 필드 | 설명 |
|------|------|
| `total_chars` | 총 글자 수 |
| `total_words` | 총 단어 수 |
| `korean_ratio` | 한글 비율 (0~1) |
| `code_block_count` | 코드 블록 수 |
| `dialog_ratio` | 대화문 비율 |
| `avg_paragraph_length` | 평균 문단 길이 |
| `table_count` | 테이블 수 |
| `list_count` | 리스트 수 |

### StyleRecommendation 필드

| 필드 | 설명 |
|------|------|
| `theme` | 추천 테마 ID |
| `color` | 추천 색상 스키마 |
| `korean` | 한글 최적화 여부 |
| `font_size` | 글씨 크기 (small/normal/large) |
| `line_height` | 행간 (tight/normal/loose) |
| `content_type` | 감지된 콘텐츠 유형 |
| `confidence` | 감지 신뢰도 (0~1) |

## Interactive Mode

build_epub.py의 --auto 옵션과 연동:

```bash
python3 scripts/build_epub.py input.md -o output.epub --auto
```

```
📊 콘텐츠 분석 결과
   감지된 유형: 소설/문학 (85%)
   한글 비율: 95%

🎨 스타일 추천
   테마: novel-literary
   색상: cream
   한글 최적화: 예

이대로 진행할까요?
  1. 예, 추천대로 진행
  2. 테마만 변경
  3. 색상만 변경
  4. 글씨 크기/행간 변경
  5. 전체 직접 설정
```

## References

- See scripts/content_style_analyzer.py for implementation
- See scripts/epub_styles.py for design system definitions (7 systems)
- See .claude/skills/epub-generator/SKILL.md for EPUB generation
