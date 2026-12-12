"""Round-4 topic pages (curiosidades, ciência, mercado...)."""
import re
from vsite.config import TODAY, TODAY_BR
from vsite.content import P4, WORLD_R4, WORLD_VIDS
from vsite.media import CAPS, VCAPS
from vsite.widgets import IDI_HTML, MAPA_HTML, R4_JS
from vsite.model import add, article, PAGES
def build():
    # ---- captions for r4 media
    for _p in P4.values():
        for _k, _c in re.findall(r'\{\{fig:([a-z0-9-]+)\|([^}]*)\}\}', _p['html']): CAPS.setdefault(_k, _c)
        for _k, _c in re.findall(r'\{\{vid:([a-z0-9-]+)\|([^}]*)\}\}', _p['html']): VCAPS.setdefault(_k, _c)
    for _s, (_k, _c) in WORLD_R4.items(): CAPS.setdefault(_k, _c)
    CAPS.setdefault('vn-long-ga', 'Espanadores de penas coloridas e vassouras de capim numa loja vietnamita.')

    # ---- pages
    for s, p in P4.items():
        static = p.get('story') or p.get('build') or p.get('mapa')
        article('/' + s, p, [('Início', '/'), (p['crumb'], '/' + s)], f'Atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>',
                toc=not static, scripts=R4_JS, widgets={'IDIOMAS': IDI_HTML, 'MAPA': MAPA_HTML})
    for _s, (_k, _c) in WORLD_VIDS.items(): VCAPS.setdefault(_k, _c)
