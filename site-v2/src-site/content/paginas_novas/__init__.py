"""Data-driven pages. One module per page (or a few related pages), each exporting PAGE = {...} or PAGES = [...].

Adding a page = adding a file here. Keys (all optional except the first eight):
  path, title, desc, h1, lead, crumb, img, html      # html may use {{fig:key|caption}}, {{vid:key|caption}}
  faq=[(q, a)], fontes=[(name, url)], kind='article'|'collection'|'page'|'guide',
  parent=('Jogos', '/jogos'), toc=True, scripts='<script ...>', meta='Página', order=100,
  foot='Curiosidades'|'Referência'|'Jogos'|...   # adds a footer link in that column
  guide_card=(title, text, img)                  # also list it on /guias (kind='guide')
  extra_ld=[{...schema.org...}], published='2026-11-29'
  head_html='<section>...'                      # replaces the standard page header (must contain the h1)
"""
