"""Adds the charts/maps of content/graficos.py to pages already registered (runs after all page sections)."""
from vsite.components import insert_after_h2
from vsite.model import PAGES
from content.graficos import INSERTS

def build():
    by = {p['path']: p for p in PAGES}
    for path, items in INSERTS.items():
        for hid, block in items:
            by[path]['main'] = insert_after_h2(by[path]['main'], hid, block)
