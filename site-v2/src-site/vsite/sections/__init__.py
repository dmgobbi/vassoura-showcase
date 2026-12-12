"""Sections register pages in order; the order is the page order in sitemap/llms.txt.

legacy..home are the hand-built areas (each module documents its page); specs renders every
data-driven page in content/paginas_novas/ with the shared article() model.
"""
from vsite.sections import legacy, guides, pages, catalog, world, topics, gallery, home, specs, visuals, ia, interativos, loja
SECTIONS = [specs.register_cards, legacy.build, guides.build_articles, pages.build, catalog.build, guides.build_hub, world.build, topics.build, gallery.build, specs.build, loja.build, home.build, visuals.build, interativos.build, ia.build]
