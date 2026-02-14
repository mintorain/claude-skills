---
name: analyze
description: Analyze markdown files for ebook readiness
---

# /analyze Command

Check if markdown content is ready for ebook conversion.

## Usage

```
/analyze document.md              # Analyze single file
/analyze *.md                     # Analyze multiple files
/analyze book.yaml                # Analyze from config
```

## Output

Returns quality score (0-100) with detailed breakdown:
- Structure score
- Content score
- Technical score
- Metadata score

Plus list of issues and suggestions.

## Example

```
User: /analyze chapter1.md chapter2.md

═══════════════════════════════════════════════════════
  EBOOK QUALITY REPORT
═══════════════════════════════════════════════════════

  Overall Score: 78/100  [████████░░] Good

  Issues:
  - 2 images missing alt text
  - Heading skip at line 45

  Suggestions:
  - Add author to frontmatter
  - Consider shorter paragraphs in section 3
═══════════════════════════════════════════════════════
```
