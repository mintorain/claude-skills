---
name: content-reassembler
description: |
  Reassembles multiple markdown files using Python rules.
  Chunk decomposition, duplicate detection, role analysis.
  Outputs optimized single file with logical structure.
  100% rule-based (no AI, no cost, fast).
tools:
  - Read
  - Bash
  - Glob
---

# Content Reassembler

## Trigger
- Content scattered across multiple files
- Duplicated content needs consolidation
- Files need section-level reorganization
- Before EPUB generation in pipeline

## Usage

### CLI (권장)

```bash
# 여러 파일 재조립
python3 scripts/reassemble.py *.md -o combined.md

# 특정 파일만
python3 scripts/reassemble.py ch1.md ch2.md ch3.md -o book.md

# 폴더 전체
python3 scripts/reassemble.py ./chapters/ -o book.md

# 리포트 출력
python3 scripts/reassemble.py *.md -o combined.md --report

# 순서 유지 (재정렬 비활성화)
python3 scripts/reassemble.py *.md -o combined.md --no-reorder
```

### Python API

```python
from reassembler import reassemble_files, ContentReassembler
from pathlib import Path

# 편의 함수
files = [Path("ch1.md"), Path("ch2.md"), Path("ch3.md")]
result = reassemble_files(files)

print(f"청크 수: {len(result.chunks)}")
print(f"중복 그룹: {len(result.duplicates)}")
print(result.content)

# 상세 제어
reassembler = ContentReassembler(
    remove_duplicates=True,
    reorder_by_role=True,
    reorder_by_dependency=True,
    similarity_threshold=0.9,
)
result = reassembler.reassemble(files)
```

## CLI Options

```
python3 scripts/reassemble.py [FILES] [OPTIONS]

위치 인수:
  FILES                 입력 파일/폴더

필수 옵션:
  -o, --output FILE     출력 파일

선택 옵션:
  --no-duplicates       중복 제거 비활성화
  --no-reorder          순서 최적화 비활성화
  --report              리포트 출력
```

## Core Concept: Chunks

A **Chunk** is the minimal semantic unit:
- One heading + its body content
- Analyzed for topic and role
- Can be moved/merged

```
Chunk:
  id: "file1_h2_3"          # unique identifier
  source_file: path         # original file
  heading: "Installation"   # heading text
  heading_level: 2          # H1-H6
  content: "..."            # full text

  # 분석 결과
  role: procedure           # 청크 역할
  word_count: 150
  has_code: true
  has_images: false
  references: [...]         # 참조하는 청크
  referenced_by: [...]      # 이 청크를 참조하는 청크
```

## Chunk Roles

| Role | Description | Keywords |
|------|-------------|----------|
| intro | 소개, 개요 | 소개, 개요, intro, overview |
| concept | 개념 설명 | 개념, 원리, concept, theory |
| example | 예시, 샘플 | 예시, 예제, example, sample |
| procedure | 절차, 단계 | 절차, 단계, step, how to |
| conclusion | 결론, 정리 | 결론, 정리, summary, conclusion |
| reference | 부록, 참고 | 부록, 참고, appendix, reference |

## Role Priority (재조립 순서)

```
1. intro      → 문서 시작
2. concept    → 개념 설명
3. procedure  → 절차/방법
4. example    → 예시 (unknown도 여기)
5. conclusion → 마무리
6. reference  → 부록
```

## Process

### 1. Decomposition (청크 분해)
파일을 헤딩 기준으로 청크로 분해

### 2. Role Analysis (역할 분석)
키워드 기반 역할 판단

### 3. Reference Analysis (참조 분석)
- 마크다운 링크: `[text](url)`
- 위키링크: `[[page]]`
- 직접 언급: `「제목」`, `"제목"`

### 4. Duplicate Detection (중복 감지)
콘텐츠 해시 비교 (MD5)

### 5. Order Optimization (순서 최적화)
- 역할 기반 정렬
- 의존성 기반 조정 (참조하는 청크가 앞에 오도록)

### 6. Assembly (조립)
최종 콘텐츠 생성

## Output

### 텍스트 (--report)
```
════════════════════════════════════════════════════════════
  Reassemble Report
════════════════════════════════════════════════════════════

  청크 수: 23개
  중복 감지: 3개 그룹
  제거된 중복: 3개

  중복 그룹:
    - ['ch1_h2_1', 'ch2_h2_1'] (대표: ch1_h2_1)
    - ['ch1_h2_3', 'ch3_h2_2'] (대표: ch1_h2_3)

  역할별 청크:
    - intro: 3개
    - concept: 8개
    - procedure: 5개
    - example: 4개
    - conclusion: 2개
    - reference: 1개

════════════════════════════════════════════════════════════
```

### ReassembleResult

```python
@dataclass
class ReassembleResult:
    status: ReassembleStatus  # success, no_changes, error
    content: str              # 재조립된 콘텐츠
    chunks: List[Chunk]       # 청크 목록
    duplicates: List[DuplicateGroup]  # 중복 그룹
    order: List[str]          # 최종 청크 순서
    removed_count: int        # 제거된 중복 수
    error_message: str        # 에러 메시지
```

## File Structure

```
scripts/
├── reassemble.py           # CLI 래퍼
└── reassembler/
    ├── __init__.py
    └── content_reassembler.py  # 재조립 로직 (규칙 기반)
```

## Features

- 100% 규칙 기반 (AI 없음)
- 비용 0원
- 밀리초 단위 처리
- 대용량 문서 지원
- 중복 자동 감지/제거
- 의존성 기반 순서 최적화

## Integration

Pipeline에서 사용:
```bash
# 1. 재조립
python3 scripts/reassemble.py *.md -o combined.md

# 2. 분석
python3 scripts/analyze.py combined.md --json

# 3. EPUB 생성
python3 scripts/build_epub.py combined.md -o output.epub
```
