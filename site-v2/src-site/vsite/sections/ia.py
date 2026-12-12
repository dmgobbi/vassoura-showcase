"""Information architecture pass (runs after every page section): hub breadcrumbs, hub indexes, moved links.

Data in content/arquitetura.py. For each page:
- its hub is the HUBS entry whose prefix it has, or that lists it; the build fails if there is none;
- the breadcrumb (visible trail and JSON-LD) becomes Início / [parent hub /] hub / page, with a short page label;
- links to a REDIRECTS source are rewritten to the target, so no page links through a 301.
Each hub page gets a "Tudo em <hub>" card grid with the pages of its hub that it does not link yet, so every page
is reachable from its hub.
"""
import re
from content.arquitetura import HUBS, REDIRECTS, INDEX_TITLE
from vsite.ia import hub_of, trail
from vsite.components import crumbs_html
from vsite.config import esc
from vsite.media import picture, IMG
from vsite.model import PAGES


def _linked(main):
    return {u.split('#')[0] for u in re.findall(r'href="(/[^"#?]*)', main)}


def _card(p):
    t = p['crumbs'][-1][0] if p['crumbs'] else p['h1']
    im = p['img'] if p['img'] in IMG else 'lineup'
    return (f'<li class="gcard"><a href="{p["path"]}">{picture(im, "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}'
            f'<span class="gcard__t">{esc(t)}</span></a><p>{esc(p["desc"])}</p></li>')


def build():
    by = {p['path']: p for p in PAGES}
    for src in REDIRECTS:
        if src in by: raise SystemExit(f'ia: {src} is redirected but still built')
    for p in PAGES:
        for a, b in REDIRECTS.items():
            p['main'] = re.sub(rf'href="{re.escape(a)}(?=["#?])', f'href="{b}', p['main'])
        if p['path'] == '/': continue
        own = p['crumbs'][-1][0] if p['crumbs'] else p['h1']
        new = trail(p['path'], own.split(': ')[0])      # crumbs are short labels: "Cabo de vassoura", not the whole title
        if new != p['crumbs']:
            p['crumbs'] = new
            p['main'] = re.sub(r'<nav class="crumbs" aria-label="Você está aqui">.*?</nav>', lambda m: crumbs_html(new), p['main'], count=1, flags=re.S)
    for h, (label, _, _, _) in HUBS.items():
        hp = by[h]; have = _linked(hp['main'])
        kids = [p for p in PAGES if p['path'] != h and hub_of(p['path']) == h and p['path'] not in have]
        if not kids: continue
        hid = 'h-tudo'
        sec = (f'<section class="section section--rule" aria-labelledby="{hid}"><div class="wrap"><h2 id="{hid}" class="h2">'
               f'{esc(INDEX_TITLE.format(label=label))}</h2><ul class="gcards">' + ''.join(_card(p) for p in kids) + '</ul></div></section>')
        hp['main'] = hp['main'] + sec
    # every page reachable from its hub
    for p in PAGES:
        h = hub_of(p['path'])
        if h and p['path'] not in _linked(by[h]['main']): raise SystemExit(f'ia: {p["path"]} is not linked from its hub {h}')
