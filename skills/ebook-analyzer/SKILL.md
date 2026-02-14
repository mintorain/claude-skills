---
name: ebook-analyzer
description: |
  Analyzes markdown content for ebook suitability using Python rules.
  Scores structure, content quality, and technical correctness.
  Outputs JSON for auto-editor integration.
  100% rule-based (no AI, no cost, fast).
tools:
  - Read
  - Bash
  - Glob
---

# Ebook Analyzer

## Trigger
- User asks to check ebook readiness
- Before EPUB generation in pipeline
- Quality check requested

## Usage

### CLI (권장)

```bash
# 단일 파일 분석
python3 scripts/analyze.py manuscript.md

# JSON 출력 (auto-editor 연동)
python3 scripts/analyze.py manuscript.md --json > issues.json

# 여러 파일 요약
python3 scripts/analyze.py *.md --summary

# 출력 파일 저장
python3 scripts/analyze.py manuscript.md --json -o analysis.json
```

### Python API

```python
from analyzer import analyze_file, analyze_content
from pathlib import Path

# 파일 분석
report = analyze_file(Path("manuscript.md"))

print(f"점수: {report.score}/100")
print(f"상태: {report.readiness.value}")

# 이슈 출력
for issue in report.issues:
    print(f"[{issue.severity}] {issue.message}")

# JSON 출력 (auto-editor 연동)
print(report.to_json())
```

## CLI Options

```
python3 scripts/analyze.py [FILES] [OPTIONS]

위치 인수:
  FILES                 분석할 마크다운 파일

옵션:
  --json               JSON 출력
  --summary            요약만 출력
  --no-structure       구조 검사 비활성화
  --no-quality         품질 검사 비활성화
  --no-duplicates      중복 검사 비활성화
  -o, --output FILE    출력 파일
```

## Scoring System (0-100)

### Structure (40 points)
| Check | Points | Criteria |
|-------|--------|----------|
| H1 헤딩 | 15 | 1개만 존재 |
| 헤딩 계층 | 15 | 점프 없음 (H1→H2→H3) |
| 섹션 길이 | 10 | 평균 100+ 단어 |

### Content (30 points)
| Check | Points | Criteria |
|-------|--------|----------|
| 마침표 | 10 | 문장 종결 |
| 불릿 비율 | 10 | 60% 이하 |
| 코드 블록 | 5 | 언어 태그 |
| 미완성 마커 | 5 | TODO, FIXME 없음 |

### Quality (20 points)
| Check | Points | Criteria |
|-------|--------|----------|
| 이미지 alt | 10 | 모든 이미지에 설명 |
| 빈 링크 | 5 | 없음 |
| 중복 콘텐츠 | 5 | 없음 |

### Metadata (10 points)
| Check | Points | Criteria |
|-------|--------|----------|
| 프론트매터 | 5 | 존재 |
| title/author | 5 | 필수 필드 |

## Output

### 텍스트 (기본)
```
════════════════════════════════════════════════════════════
  Ebook Readiness Analysis: manuscript.md
════════════════════════════════════════════════════════════

  [OK] 점수: 85/100
  상태: 바로 변환 가능

  콘텐츠 통계
  ──────────────────────────────
    총 글자 수: 45,678
    총 단어 수: 12,345
    헤딩 수: 25
    불릿 비율: 35%

  발견된 이슈 (3개)
  ──────────────────────────────
    [!] [structure] H1 헤딩이 2개입니다
        -> 이북에서는 H1을 문서 제목으로만 사용하세요
    [i] [quality] L45 문장이 마침표로 끝나지 않습니다
        -> 마침표를 추가하세요

════════════════════════════════════════════════════════════
```

### JSON (auto-editor 연동)
```json
{
  "file": "manuscript.md",
  "score": 85,
  "readiness": "ready",
  "stats": {
    "total_chars": 45678,
    "total_words": 12345,
    "heading_count": 25,
    "bullet_ratio": 0.35
  },
  "issues": [
    {
      "category": "structure",
      "severity": "warning",
      "message": "H1 헤딩이 2개입니다",
      "suggestion": "이북에서는 H1을 문서 제목으로만 사용하세요",
      "line": null
    }
  ]
}
```

## Readiness Levels

| Score | Level | Meaning |
|-------|-------|---------|
| 80-100 | Ready | 바로 변환 가능 |
| 60-79 | Review | 검토 필요 |
| 0-59 | Optimize | 최적화 필요 |

## auto-editor 연동

```bash
# 1. 분석 → JSON
python3 scripts/analyze.py manuscript.md --json -o issues.json

# 2. 이슈 기반 편집
python3 scripts/auto_edit.py manuscript.md --issues issues.json -o edited.md
```

## File Structure

```
scripts/
├── analyze.py           # CLI 래퍼
└── analyzer/
    ├── __init__.py
    └── ebook_analyzer.py # 분석 로직 (규칙 기반)
```

## Features

- 100% 규칙 기반 (AI 없음)
- 비용 0원
- 밀리초 단위 처리
- 대용량 문서 지원
- JSON 출력 (auto-editor 연동)

## Pipeline Integration

이 스킬은 `scripts/pipeline.py`에서 `standard` 이상 프로필로 자동 호출됩니다.

```bash
# 파이프라인으로 분석 포함
python scripts/pipeline.py input.md -o output/ --profile standard

# 워크플로우로 분석만 실행
python scripts/workflow_runner.py input.md --skills analyze
python scripts/workflow_runner.py input.md --workflow quality-pipeline
```
