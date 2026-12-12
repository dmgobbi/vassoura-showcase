"""Search and answer-engine polish, applied once to PAGES after every section has been built (see build.py).

Kept in one place, away from the page templates, so it merges cleanly with the translation work:
  - a visible "atualizado em" date on every page that lacked one (PageDates in render.py keeps the real date);
  - brand clarity: home title/description ("vassoura" first), a first FAQ answer about what the site is,
    contact and entity details in the Organization JSON-LD, a Contato section and short FAQ on /sobre.
Nothing here states a fact that is not already on the site.
"""
import re
from vsite.config import SITE
from vsite.components import qa_html
from vsite import redes

EMAIL = 'contato@vassoura.com.br'
MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
HOME_TITLE = 'Vassoura: guias, tipos e curiosidades sobre vassouras | vassoura.com.br'
HOME_DESC = 'vassoura.com.br é uma publicação brasileira independente só sobre vassouras: guias, catálogo de vassouras, método de teste aberto, cultura e as vassouras do mundo.'
WHAT_Q = 'O que é o vassoura.com.br?'
WHAT_A = ('Uma publicação brasileira independente só sobre vassouras, em português: guias, catálogo de vassouras, método de teste aberto, cultura e as vassouras do mundo. '
          'Nenhuma marca paga por avaliação, nota ou posição. Contato: ' + EMAIL + '.')


def _br(iso):
    y, m, d = iso.split('-'); return f'{int(d)} de {MESES[int(m) - 1]} de {y}'

def _time(p): return f'<time datetime="{p["date"]}">{_br(p["date"])}</time>'

def visible_dates(pages):
    n = 0
    for p in pages:
        if p['path'] == '/' or re.search(r'[Aa]tualizad[oa] em <time', p['main']): continue
        m = re.search(r'<p class="phead__meta">(.*?)</p>', p['main'], re.S)
        if m:
            p['main'] = p['main'].replace(m.group(0), f'<p class="phead__meta">{m.group(1)} · atualizado em {_time(p)}</p>', 1); n += 1; continue
        m = re.search(r'(<h1\b[^>]*>.*?</h1><p class="lead">.*?</p>)', p['main'], re.S)
        if m:
            p['main'] = p['main'].replace(m.group(1), m.group(1) + f'<p class="phead__meta">Atualizado em {_time(p)}</p>', 1); n += 1
    return n

def home(p):
    p['title'] = HOME_TITLE; p['desc'] = HOME_DESC
    item = (f'<details class="faq__item" open><summary>{WHAT_Q}</summary><div class="faq__a"><p>{WHAT_A}</p><a class="more" href="/sobre">Sobre o site</a></div></details>')
    assert '<div class="faq"><details class="faq__item" open>' in p['main']
    p['main'] = p['main'].replace('<div class="faq"><details class="faq__item" open>', '<div class="faq">' + item + '<details class="faq__item">', 1)
    p['faq'] = [(WHAT_Q, WHAT_A)] + list(p['faq'])
    note = 'Cada resposta leva ao guia completo.</p>'
    assert note in p['main']
    p['main'] = p['main'].replace(note, 'Cada resposta leva ao guia completo. Atualizado em ' + _time(p) + '.</p>', 1)

def sobre(p):
    contas = ' e '.join(f'{c["nome"]} (@{c["handle"]})' for c in redes.CONTAS)
    faq = [(WHAT_Q, WHAT_A),
           ('Como falar com o vassoura.com.br?', f'Por e-mail, em {EMAIL}. É o mesmo endereço para correções, sugestões e pedidos de remoção de conteúdo.'),
           ('O vassoura.com.br vende vassouras?', 'Não. É uma publicação independente. A página Loja leva a produtos nas lojas Amazon, Mercado Livre e Magalu, e o site pode receber comissão por compras feitas pelos links, com aviso na página. Isso não muda nota, posição ou texto.')]
    if contas: faq.append(('Onde seguir o vassoura.com.br nas redes?', f'No {contas}. A página Redes mostra as publicações recentes.'))
    faq.append(('As imagens do site são fotografias?', 'Muitas são ilustrações, e cada página avisa quando as imagens são ilustrações.'))
    block = f'<h2 id="contato">Contato</h2><p>O vassoura.com.br é o nome da publicação e o endereço do site. Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a> para correções, sugestões, pedidos de remoção ou parcerias (veja <a href="/para-marcas">Para marcas</a>).</p>' + qa_html(faq)
    assert '</article>' in p['main']
    p['main'] = p['main'].replace('</article>', block + '</article>', 1)
    p['faq'] = faq

def org_ld():
    from vsite import page
    page.ORG_LD.update({'alternateName': ['vassoura', 'Vassoura.com.br'], 'email': EMAIL,
                        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': EMAIL, 'availableLanguage': 'pt-BR', 'areaServed': 'BR'},
                        'slogan': 'A referência brasileira em vassouras'})
    page.SITE_LD.update({'alternateName': ['vassoura', 'Vassoura.com.br']})

def seo_pass(pages):
    by = {p['path']: p for p in pages}
    home(by['/']); sobre(by['/sobre']); org_ld()
    print('seo: visible dates added on', visible_dates(pages), 'pages')
