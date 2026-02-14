# Claude Code Skills Collection

Claude Code에서 사용하는 스킬, 커맨드, 에이전트, 규칙 모음입니다.

## 설치 방법

```bash
# 전체 복사
git clone https://github.com/mintorain/claude-skills.git
cp -r claude-skills/commands/* ~/.claude/commands/
cp -r claude-skills/skills/* ~/.claude/skills/
cp -r claude-skills/agents/* ~/.claude/agents/
cp -r claude-skills/rules/* ~/.claude/rules/
```

## 구조

```
.
├── commands/          # 슬래시 커맨드 (/명령어)
│   ├── sc/            # SuperClaude 커맨드
│   ├── ai-chatbot-builder.md
│   ├── landing-page-builder.md
│   ├── figma-to-code.md
│   ├── automation-workflow-builder.md
│   ├── payment-integration.md
│   ├── plan.md
│   ├── build-fix.md
│   ├── code-review.md
│   ├── tdd.md
│   ├── e2e.md
│   └── ...
├── skills/            # 스킬 정의 (SKILL.md + references)
│   ├── auto-editor/
│   ├── content-optimizer/
│   ├── epub-generator/
│   ├── pdf-generator/
│   ├── neo-brutalist-design/
│   ├── security-review/
│   ├── tdd-workflow/
│   ├── footer-generator/
│   └── ...
├── agents/            # 서브에이전트 정의
│   ├── architect.md
│   ├── build-error-resolver.md
│   ├── code-reviewer.md
│   ├── planner.md
│   ├── security-reviewer.md
│   ├── tdd-guide.md
│   ├── e2e-runner.md
│   ├── epub-generator.md
│   ├── ai-writer.md
│   └── ...
└── rules/             # 글로벌 규칙
    ├── agents.md
    ├── coding-style.md
    ├── git-workflow.md
    ├── hooks.md
    ├── patterns.md
    ├── performance.md
    ├── security.md
    └── testing.md
```

## 커맨드 목록

### BSD 바이브코딩 스킬
| 커맨드 | 설명 |
|--------|------|
| `/ai-chatbot-builder` | Next.js AI 챗봇 구축 |
| `/landing-page-builder` | 랜딩페이지 생성 |
| `/figma-to-code` | Figma 디자인 → Next.js 변환 |
| `/automation-workflow-builder` | 자동화 워크플로우 구축 |
| `/payment-integration` | Toss/Stripe 결제 연동 |

### 개발 워크플로우
| 커맨드 | 설명 |
|--------|------|
| `/plan` | 구현 계획 생성 |
| `/tdd` | 테스트 주도 개발 |
| `/build-fix` | 빌드 오류 수정 |
| `/code-review` | 코드 리뷰 |
| `/e2e` | E2E 테스트 |
| `/refactor-clean` | 리팩토링 정리 |
| `/test-coverage` | 테스트 커버리지 |

### 출판/전자책
| 커맨드 | 설명 |
|--------|------|
| `/publish` | 마크다운 → EPUB/PDF 파이프라인 |
| `/generate-epub` | EPUB 빠른 생성 |
| `/convert` | 빠른 EPUB 변환 |
| `/analyze` | 전자책 적합성 분석 |

### SuperClaude (`/sc:*`)
| 커맨드 | 설명 |
|--------|------|
| `/sc:implement` | 기능 구현 |
| `/sc:design` | 시스템 설계 |
| `/sc:build` | 빌드/컴파일 |
| `/sc:test` | 테스트 실행 |
| `/sc:research` | 딥 리서치 |
| `/sc:help` | 전체 목록 |

---

*Last Updated: 2026-02-14*
