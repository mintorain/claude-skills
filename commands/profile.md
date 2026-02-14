---
name: profile
description: Manage publishing profiles
---

# /profile Command

List, view, and manage publishing profiles.

## Usage

```
/profile                           # List all profiles
/profile novel                     # View profile details
/profile --apply novel book.yaml   # Apply to config
```

## Arguments

| Argument | Description |
|----------|-------------|
| `name` | Profile name to view/apply |
| `--list` | List all available profiles |
| `--apply` | Apply profile to config file |
| `--save NAME` | Save current config as new profile |

## Built-in Profiles

| Profile | Description |
|---------|-------------|
| `ebook` | General ebook (default) |
| `novel` | Fiction/narrative, serif fonts, justified text |
| `technical` | Technical docs, code highlighting, strict analysis |
| `presentation` | Slides→ebook, bullet optimization |
| `academic` | Papers, citations, formal tone |
| `quick` | Fast preview, no AI features |

## Example: List Profiles

```
User: /profile

═══════════════════════════════════════════════════════
  AVAILABLE PROFILES
═══════════════════════════════════════════════════════

  Built-in:
    ebook         General ebook format (default)
    novel         Fiction and narrative works
    technical     Technical documentation
    presentation  Slides and lecture notes
    academic      Academic papers
    quick         Fast preview (no AI)

  User-defined:
    my-style      Custom style (saved 2025-01-02)

═══════════════════════════════════════════════════════
```

## Example: View Profile

```
User: /profile novel

═══════════════════════════════════════════════════════
  PROFILE: novel
═══════════════════════════════════════════════════════

  Description: Fiction and narrative works

  Settings:
    Output formats: epub
    Chapter numbering: none
    AI editing: disabled
    AI optimization: disabled

  Typography:
    Font: Georgia, serif
    Line height: 1.6
    Paragraph indent: yes
    Text align: justify

  Usage:
    /publish book.yaml --profile novel

═══════════════════════════════════════════════════════
```

## Example: Apply Profile

```
User: /profile --apply technical book.yaml

✅ Applied profile 'technical' to book.yaml

Changes:
  + analyze.min_score: 70
  + editing.enabled: true
  + output.formats: [epub, pdf, docx]
  + code.highlight: true
```

## Profile Locations

프로파일은 `scripts/pipeline.py`에 내장되어 있습니다:

```python
# pipeline.py의 PROFILES 딕셔너리
PROFILES = {
    "quick": {...},
    "standard": {...},
    "publishing": {...},
    "korean": {...},
    ...
}
```

## Notes

- 프로파일은 pipeline.py에 하드코딩되어 있음
- Use with /publish: `/publish book.yaml --profile novel`
- CLI: `python3 pipeline.py input.md -o output --profile quick`
