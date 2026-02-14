---
name: reassemble
description: Reorganize scattered content into coherent manuscript
---

# /reassemble Command

Restructure disorganized content at section level.

## Usage

```
/reassemble *.md                   # Reassemble all files
/reassemble notes/ -o book.md      # Folder to single file
/reassemble --enhance              # Add transitions/intros
/reassemble --no-redistribute      # Keep appendix content in place
```

## Arguments

| Argument | Description |
|----------|-------------|
| `files` | Markdown files to reassemble |
| `-o, --output` | Output file path |
| `--enhance` | Generate chapter intros and transitions |
| `--no-redistribute` | Don't move appendix content |
| `--auto` | Auto-approve structure |

## Process

1. Decompose files into chunks (H2 sections)
2. Analyze each chunk (topic, role, keywords)
3. Detect duplicates and relationships
4. Propose new structure
5. Build reassembled document

## Example

```
User: /reassemble lectures/*.md -o course-book.md

═══════════════════════════════════════════════════════
  CONTENT REASSEMBLY
═══════════════════════════════════════════════════════

  Source: 12 files, 47 chunks

  Duplicates Found: 5
    • "Introduction" appears in 3 files
    • "Setup Guide" appears in 2 files

  Proposed Structure:
  ─────────────────────

  Chapter 1: Introduction
    • Merged from: lecture1.md, lecture5.md

  Chapter 2: Core Concepts
    • From: lecture2.md, lecture3.md
    • Needs transition: yes

  Chapter 3: Practical Application
    • From: lecture4.md, lecture6.md

  Appendix: Resources
    • From: lecture12.md

  Excluded: 5 duplicate chunks

  Apply? [Y/n/edit]
═══════════════════════════════════════════════════════
```

## When to Use

- Lecture notes → textbook conversion
- Multiple draft files → single manuscript
- Scattered notes → organized document
- Removing duplicate content

## Notes

- Uses content-reassembler skill
- More thorough than simple merge (section-level analysis)
- Can be combined with /publish --reassemble
