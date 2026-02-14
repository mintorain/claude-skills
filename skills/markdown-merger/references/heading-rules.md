# Heading Level Adjustment Rules

## Purpose
When merging multiple files, each file's top-level heading becomes a chapter.
To maintain hierarchy, all headings are offset by a configurable amount.

## Default Behavior (offset = 1)

```
# File Title      →  ## Chapter N: File Title
## Section        →  ### Section
### Subsection    →  #### Subsection
#### Detail       →  ##### Detail
```

## Algorithm

```python
for each line in content:
    if line starts with '#':
        heading_level = count('#' at start)
        new_level = heading_level + offset
        if new_level > 6:
            new_level = 6  # Max heading level
        replace '#' count with new_level count
```

## Chapter Numbering Styles

### Numeric (default)
```
## Chapter 1: Introduction
## Chapter 2: Getting Started
## Chapter 3: Advanced Topics
```

### Korean
```
## 제1장: 소개
## 제2장: 시작하기
## 제3장: 고급 주제
```

### Roman
```
## Chapter I: Introduction
## Chapter II: Getting Started
## Chapter III: Advanced Topics
```

### None
```
## Introduction
## Getting Started
## Advanced Topics
```

## Special Cases

### No H1 in File
If file has no H1, use filename as chapter title:
```
file: getting-started.md
→ ## Chapter 2: Getting Started
```

### Multiple H1s
Only the first H1 becomes chapter title.
Subsequent H1s are treated as H2 (offset + 1):
```
# First Title    →  ## Chapter N: First Title
# Second Title   →  ### Second Title  (unusual, warn user)
```

### Frontmatter Title
If YAML frontmatter has `title:`, prefer it over H1:
```yaml
---
title: "Custom Chapter Title"
---
# This is ignored
```
→ `## Chapter N: Custom Chapter Title`
