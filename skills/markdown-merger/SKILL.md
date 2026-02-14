---
name: markdown-merger
description: |
  Merges multiple markdown files into a single manuscript.
  Handles Obsidian syntax, heading level adjustment, and chapter numbering.
  Includes intelligent file reordering option (--reorder).
  Use when combining multiple .md files for ebook publication.
tools:
  - Read
  - Write
  - Glob
  - Grep
---

# Markdown Merger

## Trigger
- User wants to combine multiple markdown files
- Publishing pipeline needs merged manuscript

## Input
- List of markdown file paths, OR
- Folder path containing .md files, OR
- book.yaml config with `source.files` or `source.folder`

## Options

| Option | Description |
|--------|-------------|
| `--reorder` | Enable intelligent file ordering |
| `--graph` | Show dependency graph (with --reorder) |
| `--heading-offset N` | Heading level offset (default: 0) |
| `--numbering STYLE` | Chapter numbering style (numeric/korean/none) |
| `--chapter-order ORDER` | Chapter order: "keep", "auto", or "1,3,2,5,4" |
| `--show-chapters` | Show chapter list and exit (for interactive selection) |

## Process

### 0. Intelligent Reordering (if --reorder)

When `--reorder` option is enabled:

```
1. Read all files
2. Analyze dependencies:
   - Explicit references (links, embeds)
   - Implicit references (terminology, concepts)
   - Prerequisite knowledge indicators
3. Build dependency graph
4. Topological sort for optimal order
5. Show proposed order to user
6. Confirm or adjust
```

**Dependency Analysis:**
```
file_a.md: "See chapter on basics..."  → depends on basics.md
file_b.md: "[[intro]]"                 → depends on intro.md
file_c.md: "prerequisite: file_a"      → depends on file_a.md
```

**Graph Visualization (--graph):**
```
  ┌─────────────────┐
  │  01-intro.md    │
  └────────┬────────┘
           │
           ▼
  ┌─────────────────┐     ┌─────────────────┐
  │  02-basics.md   │────▶│  03-advanced.md │
  └─────────────────┘     └─────────────────┘
```

### 1. Collect Files
```
If files[] provided:
  → Use in order (or reorder if --reorder)
If folder provided:
  → Glob for *.md
  → Sort alphabetically (or by number prefix)
  → Reorder if --reorder enabled
```

### 2. Parse Each File
For each file:
1. Extract YAML frontmatter (if exists)
2. Get main content
3. Extract first heading as chapter title

### 3. Obsidian Syntax Conversion
**Auto-detection** (default): Analyzes content to detect Obsidian-specific patterns.
- If detected → Apply conversion
- If not detected → Skip conversion (faster processing)

Convert Obsidian-specific syntax to standard markdown:

| Obsidian | Standard |
|----------|----------|
| `[[link]]` | `[link](link.md)` |
| `![[embed]]` | Include file content |
| `==highlight==` | `<mark>highlight</mark>` |
| `> [!note]` | `> **Note:** ` |
| `%%comment%%` | (remove) |

### 3a. TOC Section Removal (Automatic)
Removes inline TOC sections from each file:
- `## 목차`, `## Table of Contents`, `## TOC`, `## 차례`
- Preserves EPUB navigation (nav.xhtml)

### 3b. Metadata Block Removal (Automatic)
Removes Obsidian-style metadata from content:
- `tags:`, `created:`, `updated:`, `source:`, `category:`, `author:`
- Both `---` delimited blocks and standalone lines

### 4. Heading Level Adjustment
Offset headings to create hierarchy:
- File's H1 → H2 (chapter title)
- File's H2 → H3
- etc.

```
# Original Title    →  ## Chapter N: Original Title
## Section          →  ### Section
```

### 5. Chapter Numbering
Add chapter numbers based on style:
- `numeric`: Chapter 1, Chapter 2...
- `korean`: 제1장, 제2장...
- `none`: No numbering

### 6. Merge Content
```markdown
---
title: "Book Title"
author: "Author Name"
---

## Chapter 1: First File Title

[content of first file]

---

## Chapter 2: Second File Title

[content of second file]
```

## Output
- Single merged markdown file
- Combined metadata in YAML frontmatter
- Report: file count, total characters, warnings

## Report Format

```
═══════════════════════════════════════════════════════
  MERGE COMPLETE
═══════════════════════════════════════════════════════

  Files: 5
  Order: [reordered / original]
  Total: 45,678 characters

  Chapters:
    1. intro.md (3,456자)
    2. basics.md (12,345자)
    3. advanced.md (15,678자)
    4. examples.md (8,901자)
    5. conclusion.md (5,298자)

  Output: output/manuscript.md

═══════════════════════════════════════════════════════
```

## References
- See references/obsidian-syntax.md for full conversion rules
- See references/heading-rules.md for level adjustment details
