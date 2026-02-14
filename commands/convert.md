---
name: convert
description: Quick convert markdown to EPUB without AI features
---

# /convert Command

Fast path from markdown to EPUB.

## Usage

```
/convert document.md                    # Single file → EPUB
/convert *.md -o book.epub              # Multiple files
/convert chapter1.md chapter2.md        # Explicit list
```

## Arguments

| Argument | Description |
|----------|-------------|
| `files` | Markdown file(s) to convert |
| `-o, --output` | Output EPUB path |
| `-t, --title` | Book title |
| `-a, --author` | Author name |
| `--preset` | Style preset (ebook/novel/presentation) |

## Example

```
User: /convert intro.md chapter1.md chapter2.md -t "My Book" -a "Author"

→ Merges 3 files
→ Generates EPUB with title "My Book"

Output: my-book.epub (125 KB)
```

## Notes

- No AI editing or optimization
- For quick previews and already-polished content
- Use /publish for full pipeline with AI features
