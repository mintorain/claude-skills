# XHTML Chapter Template

## Basic Chapter Template

```xhtml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      xml:lang="ko" lang="ko">
<head>
  <meta charset="UTF-8"/>
  <title>{{CHAPTER_TITLE}}</title>
  <link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
  <section epub:type="chapter" role="doc-chapter">
    {{CHAPTER_CONTENT}}
  </section>
</body>
</html>
```

## Markdown to XHTML Conversion

### Headings
```markdown
## Chapter Title
### Section
```
→
```xhtml
<h2>Chapter Title</h2>
<h3>Section</h3>
```

### Paragraphs
```markdown
This is a paragraph.

Another paragraph.
```
→
```xhtml
<p>This is a paragraph.</p>
<p>Another paragraph.</p>
```

### Lists
```markdown
- Item 1
- Item 2
  - Nested
```
→
```xhtml
<ul>
  <li>Item 1</li>
  <li>Item 2
    <ul>
      <li>Nested</li>
    </ul>
  </li>
</ul>
```

### Code Blocks
```markdown
```python
print("hello")
```
```
→
```xhtml
<pre><code class="language-python">print("hello")</code></pre>
```

### Inline Code
```markdown
Use `print()` function.
```
→
```xhtml
<p>Use <code>print()</code> function.</p>
```

### Bold/Italic
```markdown
**bold** and *italic*
```
→
```xhtml
<strong>bold</strong> and <em>italic</em>
```

### Links
```markdown
[Link text](url)
```
→
```xhtml
<a href="url">Link text</a>
```

### Images
```markdown
![Alt text](image.png)
```
→
```xhtml
<figure>
  <img src="images/image.png" alt="Alt text"/>
</figure>
```

### Blockquotes
```markdown
> Quote text
```
→
```xhtml
<blockquote>
  <p>Quote text</p>
</blockquote>
```

### Tables
```markdown
| A | B |
|---|---|
| 1 | 2 |
```
→
```xhtml
<table>
  <thead>
    <tr><th>A</th><th>B</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>2</td></tr>
  </tbody>
</table>
```

### Horizontal Rule
```markdown
---
```
→
```xhtml
<hr/>
```

## Special Pages

### Cover Page (cover.xhtml)
```xhtml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
  <title>Cover</title>
  <style>
    body { margin: 0; padding: 0; text-align: center; }
    img { max-width: 100%; max-height: 100%; }
  </style>
</head>
<body epub:type="cover">
  <img src="cover.jpg" alt="Book Cover"/>
</body>
</html>
```

### Copyright Page (copyright.xhtml)
```xhtml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops">
<head>
  <title>Copyright</title>
  <link rel="stylesheet" href="style.css"/>
</head>
<body epub:type="copyright-page">
  <section>
    <h1>{{TITLE}}</h1>
    <p>저자: {{AUTHOR}}</p>
    <p>출판사: {{PUBLISHER}}</p>
    <p>ISBN: {{ISBN}}</p>
    <p>발행일: {{DATE}}</p>
    <hr/>
    <p>{{COPYRIGHT_TEXT}}</p>
  </section>
</body>
</html>
```

## XHTML Requirements

1. **Well-formed XML**: All tags must be closed
2. **Lowercase tags**: Use `<p>` not `<P>`
3. **Quoted attributes**: `href="url"` not `href=url`
4. **Self-closing tags**: `<br/>`, `<hr/>`, `<img .../>`
5. **Entity encoding**: `&amp;`, `&lt;`, `&gt;`
6. **UTF-8 encoding**: Declare in XML prolog
