"""Long-form reference pages (NEWP + cultura)."""
from vsite.config import R3D
from vsite.content import NEWP, P3
from vsite.components import meta_line
from vsite.model import add, article, PAGES



def build():
    LABEL = ('<figure class="label label--page" aria-label="Etiqueta de eficiência de varrição do vassoura.com.br"><div class="label__head"><p class="label__brand">vassoura.com.br</p><p class="label__title">Eficiência de varrição</p></div>'
     '<div class="label__scale"><p class="label__ends"><span>Mais eficiente</span></p><ol class="label__bars">' + ''.join(f'<li class="label__bar label__bar--{c}" style="--w:{46+9*i}%"><span>{c.upper()}</span></li>' for i, c in enumerate('abcdefg')) +
     '</ol><p class="label__ends"><span>Menos eficiente</span></p></div><dl class="label__rows"><div><dt>Poeira fina</dt><dd>% recolhida</dd></div><div><dt>Grãos</dt><dd>% recolhida</dd></div><div><dt>Cabelo e pelo</dt><dd>% recolhida</dd></div><div><dt>Piso áspero</dt><dd>% recolhida</dd></div></dl>'
     '<figcaption class="label__foot">Modelo da etiqueta, ainda sem nenhuma vassoura avaliada.</figcaption></figure>')
    for s, p in NEWP.items():
        kind = 'article' if s in ('vassoura-na-cultura', 'o-que-o-brasil-pesquisa', 'laboratorio') or s in P3 else 'page'
        article('/' + s, p, [('Início', '/'), (p['crumb'], '/' + s)], meta_line('Página'), kind=kind, published=R3D if s in P3 else '2026-11-24',
                side=LABEL if p.get('label') else '', field=p.get('field', False))
