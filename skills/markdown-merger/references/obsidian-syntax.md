# Obsidian Syntax Conversion Reference

## Wikilinks

### Internal Links
```
[[Page Name]]           → [Page Name](Page%20Name.md)
[[Page Name|Display]]   → [Display](Page%20Name.md)
[[Page Name#Section]]   → [Page Name](Page%20Name.md#Section)
```

### Embeds
```
![[image.png]]          → ![](images/image.png)
![[document.md]]        → (inline the document content)
![[document.md#Section]] → (inline specific section)
```

## Callouts
```markdown
> [!note]
> This is a note

→

> **Note**
> This is a note
```

Callout types to convert:
- `[!note]` → **Note**
- `[!warning]` → **Warning**
- `[!tip]` → **Tip**
- `[!important]` → **Important**
- `[!example]` → **Example**
- `[!quote]` → **Quote**
- `[!info]` → **Info**

## Highlights
```
==highlighted text==  →  <mark>highlighted text</mark>
```

## Comments
```
%%This is a comment%%  →  (remove entirely)
```

## Tags
```
#tag-name  →  (optionally collect for metadata, remove from content)
```

## Dataview Blocks
```
```dataview
TABLE file.name
FROM "folder"
```

→ (remove entirely, or replace with placeholder)
```

## Math
```
$inline math$           → (keep as-is for MathJax/KaTeX)
$$
display math
$$                      → (keep as-is)
```

## Mermaid Diagrams
```
```mermaid
graph LR
A --> B
```

→ (keep as-is, or convert to image if needed)
```
