---
name: md-to-word
description: "GitHub에서 마크다운 문서를 가져와 Word (DOCX) 형식으로 변환하여 로컬에 저장합니다. GitHub URL이나 raw URL을 제공하면 자동으로 다운로드하고 변환합니다."
---

# Markdown to Word 변환 스킬

이 스킬은 GitHub에 있는 마크다운(.md) 파일을 가져와서 Microsoft Word (.docx) 형식으로 변환하는 작업을 자동화합니다.

## 주요 기능

1. **GitHub URL 지원**
   - GitHub 저장소의 마크다운 파일 URL 자동 처리
   - 일반 GitHub URL과 raw URL 모두 지원
   - 예: `https://github.com/user/repo/blob/main/README.md`
   - 예: `https://raw.githubusercontent.com/user/repo/main/README.md`

2. **자동 변환**
   - 마크다운을 Word DOCX 형식으로 변환
   - Pandoc을 사용한 고품질 변환
   - 제목, 목록, 코드 블록, 표 등 마크다운 포맷팅 유지

3. **로컬 저장**
   - 변환된 파일을 현재 디렉토리 또는 지정된 위치에 저장
   - 파일명 자동 생성 (원본 마크다운 파일명 기반)

## 사용 시나리오

### 언제 이 스킬이 활성화되나요?

- GitHub의 README 파일을 Word로 변환하고 싶을 때
- GitHub 저장소의 문서를 DOCX 형식으로 다운로드하려 할 때
- 마크다운 문서를 Word에서 편집하거나 공유해야 할 때
- 기술 문서를 비개발자와 공유하기 위해 Word 형식이 필요할 때

### 사용 예제

**예제 1: GitHub README 변환**
```
사용자: "https://github.com/anthropics/claude-code/blob/main/README.md 이 문서를 Word로 변환해줘"
```

**예제 2: 여러 문서 변환**
```
사용자: "다음 GitHub 문서들을 모두 Word로 변환해주세요:
- https://github.com/user/repo/blob/main/docs/guide.md
- https://github.com/user/repo/blob/main/docs/api.md"
```

**예제 3: 특정 경로에 저장**
```
사용자: "이 GitHub 마크다운을 Word로 변환해서 ./downloads/ 폴더에 저장해줘:
https://github.com/example/project/blob/main/documentation.md"
```

## 작업 프로세스

스킬이 활성화되면 다음 단계로 진행합니다:

1. **URL 검증 및 변환**
   - 제공된 GitHub URL 확인
   - 일반 URL인 경우 raw URL로 자동 변환
   - 예: `github.com/.../blob/...` → `raw.githubusercontent.com/...`

2. **마크다운 다운로드**
   - WebFetch 도구를 사용하여 원본 마크다운 가져오기
   - 콘텐츠 검증

3. **임시 파일 생성**
   - 다운로드한 마크다운을 임시 .md 파일로 저장
   - 파일명: `temp_<원본파일명>.md`

4. **Word 변환**
   - Pandoc을 사용하여 DOCX 형식으로 변환
   - 명령: `pandoc input.md -o output.docx`
   - 변환 옵션 적용 (필요시 커스텀 스타일 템플릿 사용)

5. **파일 정리**
   - 변환된 DOCX 파일을 지정된 위치에 저장
   - 임시 마크다운 파일 삭제
   - 사용자에게 완료 메시지 및 저장 경로 안내

## 필수 도구

이 스킬을 사용하려면 다음이 필요합니다:

### Pandoc 설치
- **Windows**: `choco install pandoc` 또는 [공식 사이트](https://pandoc.org/installing.html)에서 설치
- **macOS**: `brew install pandoc`
- **Linux**: `sudo apt-get install pandoc` (Debian/Ubuntu) 또는 `sudo yum install pandoc` (Red Hat/CentOS)

설치 확인:
```bash
pandoc --version
```

## 고급 기능

### 커스텀 스타일 적용

Word 템플릿을 사용하여 특정 스타일을 적용할 수 있습니다:

```bash
pandoc input.md --reference-doc=template.docx -o output.docx
```

템플릿 파일을 `.claude/skills/md-to-word/templates/` 디렉토리에 저장하면 스킬이 자동으로 적용합니다.

### 지원하는 마크다운 요소

- 제목 (H1-H6)
- 볼드, 이탤릭, 코드
- 순서 있는/없는 목록
- 링크 및 이미지
- 표 (테이블)
- 코드 블록 (문법 강조)
- 인용구
- 수평선

## 문제 해결

### Pandoc이 설치되어 있지 않은 경우

스킬이 자동으로 감지하고 설치 안내를 제공합니다:

```
⚠️ Pandoc이 설치되어 있지 않습니다.
다음 명령으로 설치해주세요:
- Windows: choco install pandoc
- macOS: brew install pandoc
- Linux: sudo apt-get install pandoc
```

### GitHub URL이 유효하지 않은 경우

스킬이 URL 형식을 검증하고 올바른 형식을 안내합니다.

### 변환 실패 시

- 마크다운 파일이 손상되었거나 읽을 수 없는 경우 오류 메시지 표시
- Pandoc 변환 중 발생한 오류 로그 제공

## 참고 자료

- [Pandoc 공식 문서](https://pandoc.org/MANUAL.html)
- [GitHub Raw URL 가이드](https://docs.github.com/en/repositories/working-with-files/using-files/viewing-a-file)
- [마크다운 가이드](https://www.markdownguide.org/)

## 제한사항

- GitHub의 private 저장소는 인증이 필요하므로 public 저장소만 지원
- 매우 큰 파일(10MB 이상)은 처리 시간이 오래 걸릴 수 있음
- 복잡한 HTML 임베딩이나 커스텀 마크다운 확장은 일부 변환되지 않을 수 있음
