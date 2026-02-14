---
name: auto-editor
description: |
  AI-powered editing for markdown content using external LLM API.
  Fixes grammar, style, and formatting issues.
  Supports large documents (200-300 pages) via chunking.
  Use when content needs polish before publication.
tools:
  - Read
  - Write
  - Edit
  - Bash
---

# Auto Editor

## Trigger
- User requests editing/proofreading
- Pipeline editing step enabled
- Quality issues detected by analyzer

## Prerequisites

1. **API Key** (환경변수 설정):
   ```bash
   export XAI_API_KEY="your-xai-api-key"
   # 또는
   export OPENAI_API_KEY="your-openai-api-key"
   ```

2. **Python 라이브러리**:
   ```bash
   pip install openai
   ```

## Usage

### Option 1: With Issues JSON (권장)

ebook-analyzer 스킬의 출력을 사용:

```bash
# 1. 분석 먼저 실행
/analyze manuscript.md > issues.json

# 2. 이슈 파일로 편집
python3 scripts/auto_edit.py manuscript.md -o edited.md --issues issues.json
```

### Option 2: Auto-Analyze

내장 분석기로 이슈 감지 후 편집:

```bash
python3 scripts/auto_edit.py manuscript.md -o edited.md --analyze
```

### Option 3: Direct API Call

Python에서 직접 사용:

```python
from editor import auto_edit, Issue, Severity
from editor.llm import create_llm_client, LLMProvider
import os

# 클라이언트 생성
client = create_llm_client(
    LLMProvider.XAI,
    os.environ.get("XAI_API_KEY")
)

# 이슈 목록
issues = [
    Issue(severity=Severity.WARNING, category="문법", message="마침표 누락", line=15),
    Issue(severity=Severity.INFO, category="스타일", message="비격식체", line=23),
]

# 편집 실행
result = auto_edit(content, issues, client)

print(f"모드: {result.mode_used}")       # selective/full/chunked/cached
print(f"패치: {result.patches_applied}개")
print(f"비용: ${result.total_cost:.4f}")
```

## CLI Options

```
python3 scripts/auto_edit.py input.md [OPTIONS]

필수:
  input.md              입력 마크다운 파일

옵션:
  -o, --output FILE     출력 파일 (기본: 덮어쓰기)
  --issues FILE         이슈 JSON 파일
  --analyze             내장 분석기 사용
  --provider NAME       LLM 제공자 (xai, openai)
  --model NAME          모델명
  --max-cost USD        비용 상한선
  --no-cache            캐싱 비활성화
  --workers N           병렬 워커 수 (기본: 3)
  --dry-run             예상 비용만 표시
  -v, --verbose         상세 출력
```

## Features

### 1. 대용량 문서 처리
- 15,000 토큰 초과 시 자동 청크 분할
- 청크별 병렬 처리 (3 workers)
- 200-300 페이지 문서 지원

### 2. 비용 최적화
- Selective 모드: 이슈 줄만 전송 (73% 절감)
- 캐싱: 동일 콘텐츠 재편집 시 API 호출 생략
- 비용 상한선 설정 가능

### 3. 안정성
- 지수 백오프 재시도 (3회)
- 레이트 리밋 자동 대응
- 패치 검증 (손실 방지)

### 4. Fallback
- Selective 모드 실패 시 Full 모드로 자동 전환
- 다중 LLM 제공자 폴백 지원

## Editing Categories

### 1. Grammar & Spelling
- Typo correction
- Subject-verb agreement
- Tense consistency

### 2. Style
- 격식체 통일 (합니다체)
- 불필요한 조사 제거
- 문장 간결화

### 3. Formatting
- 마침표 추가
- 헤딩 레벨 수정
- 코드 블록 언어 태그

## Output

```
════════════════════════════════════════════════════════════
  Auto Edit Complete
════════════════════════════════════════════════════════════

  상태: success
  모드: chunked
  패치: 47개

  비용: $0.0234
  청크: 12개 (병렬 처리)

  검증: ✓ 통과

════════════════════════════════════════════════════════════
```

## Cost Estimation

| 문서 크기 | 페이지 | 예상 비용 (grok-4-1-fast-reasoning) |
|-----------|--------|------------------------|
| 50,000자  | ~30    | $0.01 - $0.03          |
| 200,000자 | ~120   | $0.04 - $0.08          |
| 500,000자 | ~300   | $0.10 - $0.20          |

## Constraints

- **Never change meaning**: Only style/grammar fixes
- **Preserve voice**: Keep author's tone
- **Minimal changes**: Only fix clear issues
- **Verify results**: Check for content loss

## File Structure

```
scripts/
├── auto_edit.py           # CLI 래퍼
└── editor/
    ├── __init__.py
    ├── auto_editor.py     # 메인 로직
    ├── cache.py           # 캐싱
    ├── retry.py           # 재시도
    ├── section_splitter.py # 청킹
    ├── patch_generator.py  # 패치 생성/적용
    └── llm/
        ├── __init__.py
        ├── client.py      # LLM 추상화
        ├── xai_client.py  # xAI Grok
        └── openai_client.py # OpenAI GPT
```

## Pipeline Integration

이 스킬은 `scripts/pipeline.py`에서 `publishing` 또는 `korean` 프로필로 자동 호출됩니다.

```bash
# 파이프라인으로 AI 편집 포함
python scripts/pipeline.py input.md -o output/ --profile publishing

# 워크플로우로 편집만 실행
python scripts/workflow_runner.py input.md --skills edit
python scripts/workflow_runner.py input.md --workflow quality-pipeline
```

## References
- See scripts/editor/ for implementation
- See README.md for installation
