# content.opf Reference

## Complete Example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf"
         version="3.0"
         unique-identifier="BookId"
         xml:lang="ko">

  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <!-- Required -->
    <dc:identifier id="BookId">urn:uuid:{{UUID}}</dc:identifier>
    <dc:title>{{TITLE}}</dc:title>
    <dc:language>ko</dc:language>
    <meta property="dcterms:modified">{{MODIFIED_DATE}}</meta>

    <!-- Recommended -->
    <dc:creator id="creator">{{AUTHOR}}</dc:creator>
    <meta refines="#creator" property="role" scheme="marc:relators">aut</meta>

    <!-- Optional -->
    <dc:publisher>{{PUBLISHER}}</dc:publisher>
    <dc:date>{{PUBLISH_DATE}}</dc:date>
    <dc:description>{{DESCRIPTION}}</dc:description>
    <dc:subject>{{SUBJECT}}</dc:subject>
    <dc:rights>{{COPYRIGHT}}</dc:rights>

    <!-- ISBN -->
    <dc:identifier id="isbn">urn:isbn:{{ISBN}}</dc:identifier>

    <!-- Cover image reference -->
    <meta name="cover" content="cover-image"/>
  </metadata>

  <manifest>
    <!-- Navigation -->
    <item id="nav" href="nav.xhtml"
          media-type="application/xhtml+xml" properties="nav"/>
    <item id="ncx" href="toc.ncx"
          media-type="application/x-dtbncx+xml"/>

    <!-- Stylesheet -->
    <item id="css" href="style.css" media-type="text/css"/>

    <!-- Cover -->
    <item id="cover" href="cover.xhtml"
          media-type="application/xhtml+xml"/>
    <item id="cover-image" href="cover.jpg"
          media-type="image/jpeg" properties="cover-image"/>

    <!-- Copyright -->
    <item id="copyright" href="copyright.xhtml"
          media-type="application/xhtml+xml"/>

    <!-- Chapters -->
    <item id="chapter001" href="chapter001.xhtml"
          media-type="application/xhtml+xml"/>
    <item id="chapter002" href="chapter002.xhtml"
          media-type="application/xhtml+xml"/>
    <!-- ... more chapters ... -->

    <!-- Images -->
    <item id="img001" href="images/figure1.png"
          media-type="image/png"/>
  </manifest>

  <spine toc="ncx">
    <itemref idref="cover" linear="no"/>
    <itemref idref="nav"/>
    <itemref idref="copyright"/>
    <itemref idref="chapter001"/>
    <itemref idref="chapter002"/>
    <!-- ... more chapters ... -->
  </spine>

</package>
```

## Metadata Elements

### Required (EPUB 3)
| Element | Description |
|---------|-------------|
| `dc:identifier` | Unique identifier (UUID or ISBN) |
| `dc:title` | Book title |
| `dc:language` | Language code (ko, en, etc.) |
| `dcterms:modified` | Last modified date (CCYY-MM-DDThh:mm:ssZ) |

### Recommended
| Element | Description |
|---------|-------------|
| `dc:creator` | Author name |
| `dc:publisher` | Publisher name |
| `dc:date` | Publication date |
| `dc:description` | Book description |

### Date Format
```xml
<meta property="dcterms:modified">2025-01-03T00:00:00Z</meta>
<dc:date>2025-01-03</dc:date>
```

## Manifest

Every file in OEBPS must be listed:

```xml
<item id="unique-id"
      href="relative/path/file.ext"
      media-type="mime/type"
      properties="optional-properties"/>
```

### Properties
| Property | Use |
|----------|-----|
| `nav` | Navigation document (required for one item) |
| `cover-image` | Cover image |
| `svg` | Contains SVG |
| `mathml` | Contains MathML |
| `scripted` | Contains JavaScript |

## Spine

Reading order:

```xml
<spine toc="ncx">
  <itemref idref="manifest-id" linear="yes|no"/>
</spine>
```

- `linear="yes"`: Primary reading order (default)
- `linear="no"`: Auxiliary content (cover, index)

## UUID Generation

For `dc:identifier`, use format:
```
urn:uuid:550e8400-e29b-41d4-a716-446655440000
```

Generate with:
```bash
uuidgen | tr '[:upper:]' '[:lower:]'
```

## toc.ncx (EPUB 2 Fallback)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{{UUID}}"/>
    <meta name="dtb:depth" content="1"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle>
    <text>{{TITLE}}</text>
  </docTitle>
  <navMap>
    <navPoint id="ch1" playOrder="1">
      <navLabel><text>Chapter 1</text></navLabel>
      <content src="chapter001.xhtml"/>
    </navPoint>
    <navPoint id="ch2" playOrder="2">
      <navLabel><text>Chapter 2</text></navLabel>
      <content src="chapter002.xhtml"/>
    </navPoint>
  </navMap>
</ncx>
```
