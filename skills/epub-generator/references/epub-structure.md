# EPUB 3.0 Structure Reference

## File Organization

```
book.epub (ZIP archive)
│
├── mimetype                    # REQUIRED: First file, uncompressed
│   Content: "application/epub+zip"
│
├── META-INF/                   # REQUIRED: Container info
│   └── container.xml           # Points to OPF file
│
└── OEBPS/                      # Content directory (name can vary)
    ├── content.opf             # REQUIRED: Package document
    ├── toc.ncx                 # Navigation (EPUB 2 fallback)
    ├── nav.xhtml               # REQUIRED: EPUB 3 navigation
    ├── style.css               # Stylesheet
    │
    ├── cover.xhtml             # Cover page
    ├── cover.jpg               # Cover image
    ├── title.xhtml             # Title page
    ├── copyright.xhtml         # Copyright page
    │
    ├── chapter001.xhtml        # Content files
    ├── chapter002.xhtml
    ├── ...
    │
    └── images/                 # Image assets
        ├── figure1.png
        └── diagram.svg
```

## Required Files

### 1. mimetype
- **Must be first file in ZIP**
- **Must be uncompressed** (stored, not deflated)
- Content: exactly `application/epub+zip`
- No trailing newline, no BOM

### 2. META-INF/container.xml
```xml
<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf"
              media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
```

### 3. content.opf (Package Document)
See references/content-opf.md for full details.

### 4. nav.xhtml (EPUB 3 Navigation)
```xhtml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops">
<head>
  <title>Table of Contents</title>
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>Table of Contents</h1>
    <ol>
      <li><a href="chapter001.xhtml">Chapter 1</a></li>
      <li><a href="chapter002.xhtml">Chapter 2</a></li>
    </ol>
  </nav>
</body>
</html>
```

## Media Types

| Extension | Media Type |
|-----------|------------|
| .xhtml | application/xhtml+xml |
| .css | text/css |
| .jpg/.jpeg | image/jpeg |
| .png | image/png |
| .gif | image/gif |
| .svg | image/svg+xml |
| .ttf | font/ttf |
| .woff | font/woff |
| .woff2 | font/woff2 |
| .ncx | application/x-dtbncx+xml |

## ZIP Packaging Rules

1. **mimetype first**: Must be the first entry in the ZIP
2. **mimetype uncompressed**: Use `zip -0` for mimetype only
3. **Other files compressed**: Use `zip -9` for best compression
4. **No extra fields**: Use `zip -X` to exclude extra file attributes

### Correct packaging command:
```bash
cd epub_folder
zip -X0 ../book.epub mimetype
zip -rX9 ../book.epub META-INF OEBPS
```

## Validation

Use EPUBCheck for validation:
```bash
java -jar epubcheck.jar book.epub
```

Common errors:
- mimetype not first or compressed
- Missing required metadata
- Invalid XHTML syntax
- Broken internal links
- Missing manifest entries
