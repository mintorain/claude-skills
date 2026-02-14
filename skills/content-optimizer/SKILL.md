---
name: content-optimizer
description: |
  Transforms slide-style content into narrative prose using external LLM API.
  Converts bullet points to flowing paragraphs.
  Supports large documents (200-300 pages) via chunking.
  Use when adapting presentations or lecture notes for ebook format.
tools:
  - Read
  - Write
  - Edit
  - Bash
---

# Content Optimizer

## Trigger
- User wants to convert slides/bullets to prose
- Content flagged as "slide-style" by analyzer
- Pipeline optimization step enabled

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

### Option 1: Analyze First (권장)

콘텐츠 분석 후 최적화:

```bash
# 1. 분석
python3 scripts/content_optimize.py manuscript.md --analyze

# 2. 최적화 실행
python3 scripts/content_optimize.py manuscript.md -o optimized.md --level standard
```

### Option 2: Direct Optimization

```bash
python3 scripts/content_optimize.py manuscript.md -o output.md
```

### Option 3: Direct API Call

```python
from optimizer import optimize_content, TransformLevel
from editor.llm import create_llm_client, LLMProvider
import os

client = create_llm_client(
    LLMProvider.XAI,
    os.environ.get("XAI_API_KEY")
)

result = optimize_content(content, client, level="standard")

print(f"확장률: {result.expansion_ratio:.0%}")
print(f"비용: ${result.total_cost:.4f}")
print(result.content)
```

## CLI Options

```
python3 scripts/content_optimize.py input.md [OPTIONS]

필수:
  input.md              입력 마크다운 파일

옵션:
  -o, --output FILE     출력 파일 (기본: 덮어쓰기)
  --level LEVEL         변환 강도 (basic, standard, aggressive)
  --analyze             분석만 실행
  --provider NAME       LLM 제공자 (xai, openai)
  --model NAME          모델명
  --max-cost USD        비용 상한선
  --no-cache            캐싱 비활성화
  --workers N           병렬 워커 수 (기본: 3)
  --dry-run             예상 비용만 표시
  -v, --verbose         상세 출력
```

## Transform Levels

### Basic
- 불릿 포인트를 자연스럽게 연결
- 구어체 표현 제거 (그래서, 뭐, 자 등)
- 불완전 문장 완성

### Standard (기본)
- 불릿 → 문단 변환
- 주제문 추가
- 문단 간 전환 표현 추가
- 구어체 → 문어체 변환

### Aggressive
- 콘텐츠 구조 재구성
- 도입부/결론 추가
- 축약된 개념 확장 설명

## Transformation Examples

### Bullet Points → Paragraphs
```markdown
BEFORE:
- Point one about topic
- Point two explains more
- Point three concludes

AFTER:
The topic begins with point one. Building on this,
point two provides additional explanation. Finally,
point three brings these ideas together.
```

### Oral → Written Style
```markdown
BEFORE:
그래서, 이 부분을 보면요...
뭐 기본적으로 이런 식으로...

AFTER:
이 부분에서는 다음과 같은 내용을 확인할 수 있습니다.
기본적인 구조는 다음과 같이 구성됩니다.
```

## Features

### 1. 대용량 문서 처리
- 15,000 토큰 초과 시 자동 청크 분할
- 청크별 병렬 처리 (3 workers)
- 200-300 페이지 문서 지원

### 2. 비용 최적화
- 슬라이드 스타일 아닌 섹션 자동 스킵
- 캐싱으로 중복 변환 방지
- 비용 상한선 설정 가능

### 3. 분석 기능
- 불릿 비율 측정
- 구어체 마커 감지
- 슬라이드 스타일 자동 판정
- 예상 확장률 계산

## Output

```
════════════════════════════════════════════════════════════
  Content Optimize Complete
════════════════════════════════════════════════════════════

  상태: success

  원본 크기: 45,678자
  최적화 후: 68,234자
  확장률: 149%

  비용: $0.0456
  청크: 8개 (병렬 처리)

  분석:
    불릿 비율: 42%
    구어체 마커: Y

════════════════════════════════════════════════════════════
```

## Cost Estimation

| 문서 크기 | 예상 확장 | 예상 비용 (grok-4-1-fast-reasoning) |
|-----------|----------|------------------------|
| 50,000자  | 75,000자 | $0.02 - $0.04          |
| 200,000자 | 300,000자 | $0.08 - $0.15          |
| 500,000자 | 750,000자 | $0.20 - $0.40          |

## Constraints

- **Preserve meaning**: No new information added
- **Maintain structure**: Keep section hierarchy
- **Keep technical accuracy**: Don't simplify jargon incorrectly
- **Verify results**: Check expansion ratio

## File Structure

```
scripts/
├── content_optimize.py    # CLI 래퍼
└── optimizer/
    ├── __init__.py
    ├── content_optimizer.py  # 메인 로직
    └── transformer.py        # 변환 프롬프트
```

## Pipeline Integration

이 스킬은 `scripts/pipeline.py`에서 `publishing` 프로필로 자동 호출됩니다.

```bash
# 파이프라인으로 콘텐츠 최적화 포함
python scripts/pipeline.py input.md -o output/ --profile publishing

# 워크플로우로 최적화만 실행
python scripts/workflow_runner.py input.md --skills optimize
python scripts/workflow_runner.py input.md --workflow quality-pipeline
```

## References
- See scripts/optimizer/ for implementation
- editor/ 모듈의 LLM, 캐싱, 청킹 재사용
