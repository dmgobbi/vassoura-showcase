# Vassoura

A Brazilian Portuguese reference site about brooms, with buying guides, a catalogue of broom types from around the world, history, culture, charts and small browser games. Every page is produced by a single Python build script from plain content modules, with no web framework.

**Live:** https://vassoura.com.br

## Structure

```
site-v2/src-site/
  build.py        entry point: builds every page, then checks the output
  vsite/          the generator (page model, rendering, SEO, search index, charts, media, link checks)
  vsite/sections/ one module per part of the site; each registers its pages
  content/        page text, catalogue data, FAQs, sources and HTML fragments
  static/         JavaScript, fonts, images and short videos copied into the output as is
  zoom/           source of the three.js scene behind /zoom, bundled with esbuild
  extra.css, loja.css
```

Each page also gets a Markdown version, Open Graph image and JSON-LD, and the build writes the sitemap, robots.txt and a client-side search index. It fails on any broken internal link.

## Stack

- Python 3 with Pillow, fontTools and markdownify
- Plain JavaScript in the browser, with three.js for the 3D scene
- Charts rendered as HTML and SVG at build time
