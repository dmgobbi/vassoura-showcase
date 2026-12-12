"""The curated site data, computed once per build by `vsite.curation.site_data()` (pure; see that module).

Sections, components and media import the names below. Nothing here mutates the content modules.
"""
from vsite.curation import site_data, MUNDO_ANCHORS, WORLD_R4, WORLD_VIDS

DATA = site_data()
CATALOG, GROUPS = DATA.catalog, DATA.groups
WORLD, REGIOES = DATA.world, DATA.regions
NEWG, G3_ORDER = DATA.guides, DATA.guide_order
NEWP, P3, P4, N_IDI = DATA.pages, DATA.p3, DATA.p4, DATA.n_idi
FAQ3 = DATA.faq
CAPS3, VCAPS3 = DATA.caps, DATA.vcaps
__all__ = ['DATA', 'CATALOG', 'GROUPS', 'WORLD', 'REGIOES', 'NEWG', 'G3_ORDER', 'NEWP', 'P3', 'P4', 'N_IDI', 'FAQ3', 'CAPS3', 'VCAPS3',
           'MUNDO_ANCHORS', 'WORLD_R4', 'WORLD_VIDS']
