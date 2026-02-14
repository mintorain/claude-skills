---
name: cover-generator
description: |
  Generates book cover images for EPUB/PDF.
  Uses Python Pillow for high-quality cover generation.
  Falls back to ImageMagick if Python not available.
tools:
  - Read
  - Write
  - Bash
---

# Cover Generator

## Trigger
- User requests cover generation
- Pipeline needs cover for EPUB
- No cover image provided in config

## Method Selection

### Method 1: Python Script (Recommended)

Check if Python and Pillow are available:
```bash
python3 scripts/generate_cover.py --help
```

If available, use the Python script:
```bash
python3 scripts/generate_cover.py \
  -o cover.jpg \
  -t "Book Title" \
  -s "Subtitle" \
  -a "Author Name" \
  --style gradient \
  --json
```

Options:
| Option | Description |
|--------|-------------|
| `-o` | Output image path (required) |
| `-t` | Book title (required) |
| `-s` | Subtitle |
| `-a` | Author name |
| `--style` | Style preset |
| `--width` | Image width (default: 1600) |
| `--height` | Image height (default: 2400) |
| `--primary` | Primary color (hex) |
| `--secondary` | Secondary color (hex) |
| `--json` | Output result as JSON |

### Method 2: ImageMagick (Fallback)

```bash
# Check availability
which convert

# Create gradient background
convert -size 1600x2400 \
  gradient:"#667eea"-"#764ba2" \
  background.png

# Add title and author
convert background.png \
  -gravity north \
  -font "AppleSDGothicNeo-Bold" \
  -pointsize 100 \
  -fill white \
  -annotate +0+400 "Book Title" \
  -gravity south \
  -pointsize 40 \
  -annotate +0+200 "Author Name" \
  cover.jpg
```

## Style Presets

| Style | Colors | Description |
|-------|--------|-------------|
| `gradient` | Purple gradient | Default, elegant |
| `minimal` | White | Clean, simple |
| `dark` | Dark blue | Sophisticated |
| `light` | Light gray | Soft, modern |
| `ocean` | Blue gradient | Fresh, calm |
| `sunset` | Pink-orange | Vibrant, warm |
| `forest` | Green gradient | Natural, organic |

## Cover Specifications

### EPUB Cover
- Recommended: 1600×2400 pixels (2:3 ratio)
- Minimum: 625×1000 pixels
- Format: JPEG or PNG
- File size: < 2MB recommended

### PDF Cover
- A4: 2480×3508 pixels (210×297mm at 300dpi)
- Letter: 2550×3300 pixels (8.5×11in at 300dpi)

## Output

Python script output (JSON):
```json
{
  "success": true,
  "output": "output/cover.jpg",
  "width": 1600,
  "height": 2400,
  "size_kb": 245.3,
  "style": "gradient"
}
```

Report format:
```
═══════════════════════════════════════════════════════
  COVER GENERATED
═══════════════════════════════════════════════════════

  Output: output/cover.jpg
  Size: 1600×2400 (245 KB)
  Style: gradient
  Method: Python (Pillow)

  Preview: open output/cover.jpg

═══════════════════════════════════════════════════════
```

## Custom Colors

```bash
# Use custom colors
python3 scripts/generate_cover.py \
  -o cover.jpg \
  -t "My Book" \
  --primary "#ff6b6b" \
  --secondary "#4ecdc4"
```

## Fallback: Manual Instructions

If no tools available:
```
═══════════════════════════════════════════════════════
  COVER GENERATION - MANUAL OPTIONS
═══════════════════════════════════════════════════════

  No cover tools found. Options:

  1. Install Pillow (recommended):
     pip install Pillow

  2. Install ImageMagick:
     brew install imagemagick

  3. Use online tools:
     - Canva (canva.com)
     - DIY Book Covers (diybookcovers.com)

  Cover specifications:
    Size: 1600×2400 pixels (EPUB)
    Format: JPEG or PNG
    Max size: 2MB

═══════════════════════════════════════════════════════
```

## Integration

Called by publish-pipeline when:
- EPUB generation enabled
- No cover image specified in config
- `cover.generate: true` in config

## References
- See references/color-schemes.md for preset colors
- See references/typography.md for font recommendations
