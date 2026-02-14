---
name: neo-brutalist-design
description: Apply sophisticated Neo-Brutalist design system inspired by NpxMagicDoc. Use when creating UI components, styling websites, or when user mentions brutalist, neo-brutalist, bold design, hard shadows, or colorful modern web design. Supports Tailwind CSS and vanilla CSS.
---

# Neo-Brutalist Design System

A sophisticated, modern take on Brutalist web design featuring bold typography, hard shadows, vibrant colors, and playful interactions.

## Design Philosophy

Neo-Brutalism combines:
- **Raw, honest aesthetics** - No hidden shadows or subtle gradients
- **Bold color blocking** - Vibrant, confident color choices
- **Hard-edged shadows** - Offset box-shadows instead of blurred
- **Playful interactions** - Spring animations and dramatic hover effects
- **Large typography** - Headlines that demand attention

## Color Palette

```css
:root {
  --color-lime: #c3ff00;      /* Primary accent - section highlights */
  --color-pink: #ff90e8;      /* Secondary accent - buttons, emphasis */
  --color-blue: #05acff;      /* Tertiary accent - CTAs, links */
  --color-yellow: #ffda2d;    /* Background - hero sections */
  --color-background: #FAFAF9;
  --color-surface: #FFFFFF;
  --color-text: #0A0A0A;
  --color-border: #000000;
}
```

### Tailwind Arbitrary Values
```html
bg-[#c3ff00]  <!-- lime -->
bg-[#ff90e8]  <!-- pink -->
bg-[#05acff]  <!-- blue -->
bg-[#ffda2d]  <!-- yellow -->
```

## Shadow System

Hard offset shadows are the signature of Neo-Brutalism:

```css
--shadow-brutal-sm: 2px 2px 0 #000;
--shadow-brutal: 4px 4px 0 #000;
--shadow-brutal-md: 6px 6px 0 #000;
--shadow-brutal-lg: 8px 8px 0 #000;
--shadow-brutal-xl: 12px 12px 0 #000;
--shadow-brutal-2xl: 16px 16px 0 #000;
```

### Tailwind Usage
```html
shadow-[4px_4px_0_#000]
shadow-[8px_8px_0_#000]
shadow-[12px_12px_0_#000]
```

## Typography Scale

Use `clamp()` for fluid, responsive typography:

```css
/* Hero title - dramatic, attention-grabbing */
.hero-title {
  font-size: clamp(3.5rem, 15vw, 8rem);
  line-height: 0.8;
  letter-spacing: -4px;
  font-weight: 800;
}

/* Section title */
.section-title {
  font-size: clamp(2rem, 8vw, 4rem);
  line-height: 1.1;
  letter-spacing: -2px;
}

/* Standard headings */
h1 { font-size: clamp(2.5rem, 8vw, 4.5rem); letter-spacing: -2px; }
h2 { font-size: clamp(1.75rem, 5vw, 2.5rem); letter-spacing: -1px; }
h3 { font-size: clamp(1.25rem, 3vw, 1.75rem); }
```

### Tailwind Typography
```html
<!-- Hero title -->
<h1 class="text-[clamp(3.5rem,15vw,8rem)] leading-[0.8] tracking-[-4px] font-extrabold">

<!-- Section title -->
<h2 class="text-4xl lg:text-5xl font-extrabold leading-tight">
```

## Border System

Always use solid, black borders:

```css
border: 2px solid #000;   /* Light elements */
border: 4px solid #000;   /* Prominent elements */
```

### Tailwind
```html
border-2 border-black
border-4 border-black
```

## Component Patterns

### 1. Glass-Morphism Header

```html
<header class="sticky top-0 z-50 bg-[#ffda2d]/90 backdrop-blur-md border-b-4 border-black">
  <nav class="max-w-6xl mx-auto px-6 lg:px-10 py-4 flex items-center justify-between">
    <a href="/" class="font-heading text-2xl font-extrabold tracking-wider">
      BRAND
    </a>
    <div class="flex items-center gap-6">
      <a href="/blog" class="font-bold uppercase tracking-wide text-sm hover:underline underline-offset-4">
        Blog
      </a>
    </div>
  </nav>
</header>
```

### 2. Hero Section with Badge + Large Title

```html
<section class="bg-[#ffda2d] border-b-4 border-black">
  <div class="max-w-6xl mx-auto px-6 lg:px-10 py-24 sm:py-36">
    <!-- Badge -->
    <div class="inline-block bg-black text-white px-5 py-2 font-extrabold mb-10 text-sm uppercase tracking-widest shadow-[6px_6px_0_#c3ff00]">
      BADGE TEXT
    </div>
    
    <!-- Large title with accent color -->
    <h1 class="font-extrabold leading-[0.8] tracking-[-4px] sm:tracking-[-6px] mb-12">
      <span class="block text-[clamp(3rem,12vw,7rem)]">MAIN TEXT.</span>
      <span class="block text-[clamp(3rem,12vw,7rem)] text-[#ff90e8]">ACCENT TEXT.</span>
    </h1>
    
    <!-- Rotated description box -->
    <p class="bg-[#c3ff00] border-4 border-black shadow-[8px_8px_0_#000] p-6 sm:p-8 text-lg sm:text-xl font-semibold max-w-2xl transform -rotate-1 mb-12">
      Description text goes here.
    </p>
  </div>
</section>
```

### 3. Section Title with Underline Decoration

```html
<h2 class="font-heading text-4xl lg:text-5xl font-extrabold relative inline-block leading-tight">
  Section Title
  <span class="absolute bottom-0 left-0 w-[110%] h-[35%] bg-[#c3ff00] -z-10 -rotate-2 -translate-x-[5%]"></span>
</h2>
```

### 4. Concept Card (Feynman Style)

```html
<div class="bg-white border-4 border-black shadow-[12px_12px_0_#000] p-8 lg:p-12 relative">
  <!-- Floating label -->
  <div class="absolute -top-4 left-8 px-4 py-1.5 border-4 border-black font-extrabold text-sm uppercase tracking-wide bg-[#ff90e8]">
    LABEL
  </div>
  <div class="mt-4">
    <h3 class="text-xl font-bold mb-4">Card Title</h3>
    <p>Card content with <span class="bg-[#c3ff00] px-1.5 font-bold">highlighted</span> text.</p>
  </div>
</div>
```

### 5. Step Block with Large Number

```html
<div class="bg-white border-4 border-black p-8 sm:p-10 relative hover:shadow-[12px_12px_0_#000] hover:-translate-x-1 hover:-translate-y-1 transition-all duration-200 ease-[cubic-bezier(0.175,0.885,0.32,1.275)] cursor-pointer">
  <!-- Large background number -->
  <span class="absolute -top-6 right-4 text-[8rem] font-extrabold text-transparent [-webkit-text-stroke:3px_#000] opacity-10 leading-none select-none pointer-events-none">
    01
  </span>
  
  <!-- Step badge -->
  <div class="inline-block px-4 py-1.5 border-2 border-black font-bold text-sm mb-4 bg-[#c3ff00]">
    STEP 01
  </div>
  
  <h3 class="text-xl font-bold mb-3 relative z-10">Step Title</h3>
  <p class="text-gray-700 relative z-10">Step description.</p>
</div>
```

### 6. Button Variants

```html
<!-- Primary (Yellow) -->
<button class="inline-flex items-center justify-center font-bold border-4 border-black px-6 py-3 bg-[#ffda2d] shadow-[6px_6px_0_#000] hover:shadow-[8px_8px_0_#000] hover:-translate-x-1 hover:-translate-y-1 active:shadow-[3px_3px_0_#000] active:translate-x-0 active:translate-y-0 transition-all">
  Primary Button
</button>

<!-- Secondary (Pink) -->
<button class="... bg-[#ff90e8]">Secondary</button>

<!-- Blue -->
<button class="... bg-[#05acff]">Blue</button>

<!-- Lime -->
<button class="... bg-[#c3ff00]">Lime</button>

<!-- Outline -->
<button class="... bg-white hover:bg-black hover:text-white">Outline</button>
```

### 7. Card with Hover Animation

```html
<div class="bg-white border-4 border-black shadow-[8px_8px_0_#000] hover:shadow-[12px_12px_0_#000] hover:-translate-x-1 hover:-translate-y-1 transition-all duration-200 ease-[cubic-bezier(0.175,0.885,0.32,1.275)] cursor-pointer">
  <div class="p-6">
    <h3 class="text-xl font-bold mb-2">Card Title</h3>
    <p class="text-gray-600">Card description.</p>
  </div>
</div>
```

### 8. Newsletter Section with Gradient

```html
<section class="max-w-6xl mx-auto px-6 py-24">
  <div class="bg-gradient-to-br from-[#05acff] to-[#ff90e8] border-4 border-black shadow-[12px_12px_0_#000] p-8 sm:p-16">
    <h2 class="text-4xl lg:text-5xl font-extrabold mb-4">Newsletter</h2>
    <p class="text-xl mb-10 font-medium">Subscribe for updates.</p>
    <form class="flex flex-col sm:flex-row gap-4 max-w-xl">
      <input type="email" placeholder="Email" class="flex-1 px-6 py-4 border-4 border-black shadow-[4px_4px_0_#000] focus:shadow-[6px_6px_0_#000] focus:-translate-x-0.5 focus:-translate-y-0.5 transition-all outline-none">
      <button class="px-8 py-4 bg-[#ffda2d] border-4 border-black font-bold shadow-[6px_6px_0_#000] hover:shadow-[8px_8px_0_#000] hover:-translate-x-1 hover:-translate-y-1 transition-all">
        Subscribe
      </button>
    </form>
  </div>
</section>
```

### 9. Large Brand Footer

```html
<footer class="bg-black text-white border-t-4 border-black">
  <div class="max-w-6xl mx-auto px-6 lg:px-10 py-16 lg:py-24">
    <div class="flex flex-col lg:flex-row justify-between items-start lg:items-end gap-12">
      <!-- Large brand -->
      <div class="font-heading text-6xl lg:text-7xl font-extrabold leading-none">
        BRAND
      </div>
      
      <!-- Right side info -->
      <div class="text-right">
        <p class="text-gray-300 mb-4">Tagline goes here</p>
        <div class="flex gap-4 justify-end">
          <a href="#" class="bg-[#05acff] text-black px-5 py-2 border-4 border-white shadow-[4px_4px_0_#c3ff00] font-bold text-sm uppercase">
            Link 1
          </a>
          <a href="#" class="bg-[#ff90e8] text-black px-5 py-2 border-4 border-white shadow-[4px_4px_0_#fff] font-bold text-sm uppercase">
            Link 2
          </a>
        </div>
      </div>
    </div>
  </div>
</footer>
```

### 10. Language Switcher

```html
<div class="flex items-center border-4 border-black shadow-[4px_4px_0_#000]">
  <a href="#" class="px-4 py-1.5 font-bold text-sm bg-[#05acff] text-black">KO</a>
  <a href="/en" class="px-4 py-1.5 font-bold text-sm bg-white text-black border-l-4 border-black hover:bg-gray-100">EN</a>
</div>
```

## Animation Patterns

### Spring Easing (Recommended)
```css
transition: all 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275);
```

### Tailwind
```html
transition-all duration-200 ease-[cubic-bezier(0.175,0.885,0.32,1.275)]
```

### Hover Pattern (Cards, Buttons)
```css
:hover {
  transform: translate(-4px, -4px);
  box-shadow: 12px 12px 0 #000;
}

:active {
  transform: translate(0, 0);
  box-shadow: 4px 4px 0 #000;
}
```

## Utility Classes

```css
/* Text stroke for large numbers */
.text-stroke {
  -webkit-text-stroke: 3px #000;
  color: transparent;
}

/* Slight rotation for playfulness */
.rotate-slight { transform: rotate(-1deg); }
.rotate-slight-2 { transform: rotate(-2deg); }

/* Glass morphism */
.glass-morphism {
  background: rgba(255, 218, 45, 0.9);
  backdrop-filter: blur(10px);
}
```

## Best Practices

1. **Always use 4px borders** for prominent elements, 2px for subtle
2. **Match shadow size to element importance** - larger shadows = more important
3. **Use rotation sparingly** - only for callout boxes or decorative elements
4. **Keep hover effects consistent** - always translate + increase shadow
5. **Use the spring easing** for all interactive elements
6. **Highlighted text** should use inline `bg-[color] px-1.5 font-bold`
7. **Badges and labels** should be uppercase, tracking-wide, font-bold

## Reference Project

- NpxMagicDoc: https://goodlookingprokim.github.io/markdown-to-document-cli

## When to Apply This Skill

Use this design system when:
- Creating landing pages, blogs, or documentation sites
- User mentions "brutalist", "neo-brutalist", "bold", or "colorful" design
- Building component libraries with a modern, playful aesthetic
- Styling Astro, Next.js, or any Tailwind CSS project
