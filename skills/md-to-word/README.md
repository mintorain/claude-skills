# Markdown to Word 변환 스킬

GitHub에서 마크다운 문서를 가져와 Microsoft Word (DOCX) 형식으로 변환하는 Claude Code 스킬입니다.

## 기능

- ✅ GitHub 마크다운 파일을 자동으로 다운로드
- ✅ 일반 GitHub URL과 raw URL 모두 지원
- ✅ Pandoc을 사용한 고품질 DOCX 변환
- ✅ 마크다운 포맷팅 유지 (제목, 목록, 코드 블록, 표 등)
- ✅ 로컬 파일 시스템에 자동 저장

## 설치 방법

### 1. 스킬 설치

이 스킬은 프로젝트 레벨 스킬입니다. `.claude/skills/md-to-word/` 디렉토리에 있어야 합니다.

```bash
# 프로젝트 루트에서
.claude/skills/md-to-word/
├── SKILL.md
├── README.md
└── scripts/
    └── convert_md_to_docx.py
```

### 2. Pandoc 설치 (필수)

이 스킬을 사용하려면 Pandoc이 설치되어 있어야 합니다.

**Windows:**
```bash
choco install pandoc
```

**macOS:**
```bash
brew install pandoc
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt-get install pandoc
```

**Linux (Red Hat/CentOS):**
```bash
sudo yum install pandoc
```

설치 확인:
```bash
pandoc --version
```

## 사용 방법

### Claude Code에서 자동 활성화

이 스킬은 자동으로 발견되며 문맥에 따라 활성화됩니다. GitHub 마크다운을 Word로 변환하고 싶을 때 자연어로 요청하면 됩니다.

**예제 1: 단일 파일 변환**
```
"https://github.com/anthropics/claude-code/blob/main/README.md 이 문서를 Word로 변환해줘"
```

**예제 2: 여러 파일 변환**
```
"다음 GitHub 문서들을 모두 Word로 변환해주세요:
- https://github.com/user/repo/blob/main/docs/guide.md
- https://github.com/user/repo/blob/main/docs/api.md"
```

**예제 3: 특정 경로에 저장**
```
"이 GitHub 마크다운을 Word로 변환해서 ./downloads/ 폴더에 저장해줘:
https://github.com/example/project/blob/main/documentation.md"
```

### 독립 스크립트로 사용

Claude Code 없이도 Python 스크립트를 직접 실행할 수 있습니다:

```bash
# 기본 사용 (현재 디렉토리에 저장)
python .claude/skills/md-to-word/scripts/convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md

# 특정 경로에 저장
python .claude/skills/md-to-word/scripts/convert_md_to_docx.py https://github.com/user/repo/blob/main/README.md ./output/
```

## 지원하는 마크다운 요소

- ✅ 제목 (H1-H6)
- ✅ 텍스트 스타일 (볼드, 이탤릭, 인라인 코드)
- ✅ 목록 (순서 있는/없는)
- ✅ 링크 및 이미지
- ✅ 테이블 (표)
- ✅ 코드 블록 (문법 강조)
- ✅ 인용구 (Blockquote)
- ✅ 수평선 (Horizontal rule)

## 작동 원리

1. **URL 검증**: GitHub URL을 검증하고 raw URL로 변환
2. **다운로드**: WebFetch 또는 urllib를 사용하여 마크다운 다운로드
3. **임시 파일**: 다운로드한 콘텐츠를 임시 .md 파일로 저장
4. **변환**: Pandoc을 사용하여 DOCX로 변환
5. **저장**: 지정된 경로에 DOCX 파일 저장
6. **정리**: 임시 파일 삭제 및 완료 메시지 표시

## 문제 해결

### Pandoc이 설치되어 있지 않음

**증상:**
```
❌ Pandoc이 설치되어 있지 않습니다.
```

**해결:**
위의 "Pandoc 설치" 섹션을 참고하여 설치하세요.

### GitHub URL이 유효하지 않음

**증상:**
```
❌ HTTP 에러: 404 - Not Found
```

**해결:**
- URL이 올바른지 확인
- 파일이 실제로 존재하는지 확인
- public 저장소인지 확인 (private 저장소는 지원하지 않음)

### 변환 중 에러 발생

**증상:**
```
❌ Pandoc 변환 실패
```

**해결:**
- 마크다운 파일이 손상되지 않았는지 확인
- Pandoc 버전 확인 (`pandoc --version`)
- 마크다운에 특수한 HTML이나 확장 문법이 있는지 확인

## 제한사항

- ⚠️ **Private 저장소**: GitHub의 private 저장소는 인증이 필요하므로 현재 지원하지 않습니다.
- ⚠️ **파일 크기**: 매우 큰 파일(10MB 이상)은 처리 시간이 오래 걸릴 수 있습니다.
- ⚠️ **복잡한 HTML**: 마크다운에 포함된 복잡한 HTML이나 커스텀 확장 문법은 일부 변환되지 않을 수 있습니다.

## 고급 기능

### 커스텀 Word 스타일 템플릿 사용

특정 스타일을 적용하려면 Word 템플릿을 사용할 수 있습니다:

1. Word 템플릿 파일(`.docx`)을 `.claude/skills/md-to-word/templates/` 디렉토리에 저장
2. 스크립트 수정 또는 Claude에게 템플릿 사용을 요청

```bash
pandoc input.md --reference-doc=.claude/skills/md-to-word/templates/template.docx -o output.docx
```

## 참고 자료

- [Pandoc 공식 문서](https://pandoc.org/MANUAL.html)
- [Pandoc 설치 가이드](https://pandoc.org/installing.html)
- [GitHub Raw URL 가이드](https://docs.github.com/en/repositories/working-with-files/using-files/viewing-a-file)
- [마크다운 가이드](https://www.markdownguide.org/)

## 라이선스

이 스킬은 자유롭게 사용, 수정, 배포할 수 있습니다.

## 기여

버그 리포트나 기능 제안은 환영합니다!

---

**만든이:** Claude Code 사용자를 위한 커뮤니티 스킬
**버전:** 1.0.0
**마지막 업데이트:** 2025-11-29
