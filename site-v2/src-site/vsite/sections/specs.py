"""Registers every page declared in content/paginas_novas/*.py through the shared article() page model."""
import importlib, pkgutil, re
import content.paginas_novas as PN
from vsite.config import TODAY
from vsite.components import meta_line, SPEC_GUIDES, GUIDE_ORDER
from vsite.media import picture, IMG
from vsite.model import article, PAGES

def load():
    from vsite.media import CAPS, VCAPS
    out = []
    for m in pkgutil.iter_modules(PN.__path__):
        mod = importlib.import_module(f'{PN.__name__}.{m.name}')
        CAPS.update(getattr(mod, 'CAPS', {})); VCAPS.update(getattr(mod, 'VCAPS', {}))
        out += [getattr(mod, 'PAGE')] if hasattr(mod, 'PAGE') else list(getattr(mod, 'PAGES', []))
    return sorted(out, key=lambda p: (p.get('order', 100), p['path']))

SPECS = load()

def register_cards():
    """Run before the /guias hub is built: spec guides get a card there."""
    for p in SPECS:
        if p.get('guide_card'):
            slug = p['path'].rsplit('/', 1)[1]
            SPEC_GUIDES[slug] = p['guide_card']
            if slug not in GUIDE_ORDER: GUIDE_ORDER.append(slug)

def build():
    for p in SPECS:
        p.setdefault('faq', []); p.setdefault('fontes', [])
        p['html'] = re.sub(r'\{\{img:([a-z0-9-]+)\}\}', lambda m: picture(m.group(1), '', sizes='(min-width: 900px) 330px, 50vw') if m.group(1) in IMG else '', p['html'])
        cr = [('Início', '/')] + ([p['parent']] if p.get('parent') else []) + [(p['crumb'], p['path'])]
        article(p['path'], p, cr, p.get('meta_html') or meta_line(p.get('meta', 'Página')), kind=p.get('kind', 'article'), published=p.get('published', TODAY),
                toc=p.get('toc', True), scripts=p.get('scripts', ''), after=p.get('after', ''), field=p.get('field', False), head=p.get('head_html'))
        PAGES[-1]['extra_ld'] = list(p.get('extra_ld', []))
        PAGES[-1]['foot'] = p.get('foot')
