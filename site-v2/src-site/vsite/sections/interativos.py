"""Small interactive blocks for pages that were text only (runs after the page sections, before the IA pass).

Each block is complete HTML from the build (it reads fine without JavaScript); static/js/interativos.js only switches
what is shown. Data comes from the curated catalog, so nothing here is invented.

- comparar: on every /catalogo/<tipo> and /mundo/<pais> page, two broom types side by side (bristles, hardness, best
  floor, avoid), with a picker to swap the second one (the picker reads /dados/catalogo.json).
- piso: on the guides about choosing, "pick your floor" chips; each shows the types made for it and the ones to avoid.
- filtro: on the long reference lists (/perguntas, /glossario, /vassoura-em-outros-idiomas), a search box that
  narrows the list as you type.
"""
import re
from vsite.config import esc
from vsite.content import CATALOG, GROUPS
from vsite.components import meter, insert_after_h2
from vsite.model import PAGES

BY = {c['slug']: c for c in CATALOG}
# the default second broom for a comparison: the most useful contrast for each type
CONTRASTE = {'vassoura-de-pelo': 'vassoura-de-nylon', 'vassoura-de-nylon': 'vassoura-de-pelo', 'vassoura-de-piacava': 'vassourao',
             'vassourao': 'vassoura-de-piacava', 'vassoura-emborrachada': 'vassoura-de-pelo', 'mop-spray': 'vassoura-de-pelo',
             'rodo': 'vassoura-emborrachada', 'vassoura-de-palha': 'vassoura-de-nylon', 'vassoura-de-gari': 'vassourao',
             'vassoura-de-galhos': 'vassoura-de-piacava', 'kit-vassoura-pa-e-rodo': 'vassoura-de-nylon', 'vassourinha-de-mao': 'vassoura-de-pelo',
             'vassoura-de-teto': 'vassoura-de-pelo'}
WORLD_DEFAULT = 'vassoura-de-piacava'    # world types are compared with a Brazilian one
# countries whose own type has no catalog link back to the country page
MUNDO_TIPO = {'/mundo/reino-unido': 'besom', '/mundo/alemanha': 'vassoura-de-galhos', '/mundo/suecia': 'vassoura-de-galhos'}


def contraste(a):
    c = BY[a]
    if a in CONTRASTE: return CONTRASTE[a]
    if c['grupo'] == 'mundo': return 'vassoura-de-pelo' if c['dureza'] <= 2 else WORLD_DEFAULT
    return 'vassoura-de-nylon'


def _col(c, side):
    pais = f' · {esc(c["pais"])}' if c.get('pais') else ''
    return (f'<div class="cmp__col" data-side="{side}"><p class="cmp__name"><a href="/catalogo/{c["slug"]}">{esc(c["nome"])}</a>'
            f'<span class="cmp__g">{esc(GROUPS[c["grupo"]])}{pais}</span></p>'
            f'<dl><dt>Cerdas</dt><dd data-k="cerdas">{esc(c["cerdas"])}</dd><dt>Dureza</dt><dd data-k="dureza">{meter(c["dureza"])}</dd>'
            f'<dt>Melhor para</dt><dd data-k="piso">{esc(c["piso"])}</dd><dt>Evite</dt><dd data-k="evite">{esc(c["evite"])}</dd></dl></div>')


def comparar_html(a, b, title='Compare com outra vassoura'):
    opts = ''.join(f'<option value="{c["slug"]}"{" selected" if c["slug"] == b else ""}>{esc(c["nome"])}</option>' for c in CATALOG if c['slug'] != a)
    return (f'<section class="cmp" data-inter="comparar" aria-labelledby="h-cmp"><h2 id="h-cmp">{esc(title)}</h2>'
            f'<label class="cmp__pick">Comparar com <select data-cmp-b>{opts}</select></label>'
            f'<div class="cmp__grid" aria-live="polite">{_col(BY[a], "a")}{_col(BY[b], "b")}</div></section>')


PISOS = [  # (id, label, words in "piso" that make a type right for it, words in "evite" that rule it out)
    ('porcelanato', 'Porcelanato', ['porcelanato', 'piso liso'], ['porcelanato', 'piso liso', 'piso delicado', 'polido']),
    ('madeira', 'Madeira e laminado', ['madeira', 'laminado', 'vinílico'], ['madeira', 'piso liso', 'piso delicado']),
    ('ceramica', 'Cerâmica e cozinha', ['cerâmica', 'cozinha', 'área de serviço', 'banheiro'], ['piso liso', 'dentro de casa', 'piso interno']),
    ('quintal', 'Quintal e calçada', ['quintal', 'calçada', 'garagem', 'cimento', 'terreiro', 'rua'], ['quintal', 'área externa', 'terra', 'rua']),
    ('pet', 'Pelo de pet e tapete', ['tapete', 'carpete', 'pelo de'], ['tapete']),
    ('agua', 'Água no chão', ['puxar água'], ['água', 'molhad']),
]


def _short(nome):
    n = nome.replace('Vassoura de ', '').replace('Vassoura ', '')
    return n[0].lower() + n[1:]


def piso_html(first='porcelanato'):
    home = [c for c in CATALOG if c['grupo'] != 'mundo']
    chips = ''; panels = ''
    for pid, label, good, bad in PISOS:
        use = [c for c in home if any(w in c['piso'].lower() for w in good) and not any(w in c['evite'].lower() for w in bad)
               and (c['dureza'] > 0 or pid == 'agua')]      # the squeegee only for water
        avoid = [c for c in home if any(w in c['evite'].lower() for w in bad)]
        on = pid == first
        chips += f'<button type="button" class="chipbtn{" is-on" if on else ""}" aria-pressed="{"true" if on else "false"}" data-piso="{pid}">{esc(label)}</button>'
        lis = ''.join(f'<li><a href="/catalogo/{c["slug"]}">{esc(c["nome"])}</a> {meter(c["dureza"])}</li>' for c in use)
        av = ', '.join(f'<a href="/catalogo/{c["slug"]}">{esc(_short(c["nome"]))}</a>' for c in avoid)
        panels += (f'<div class="piso__p" data-p="{pid}"{"" if on else " hidden"}><p class="piso__h">Para {esc(label.lower())}</p><ul class="piso__use">{lis}</ul>'
                   + (f'<p class="piso__no"><b>Evite:</b> {av}.</p>' if av else '') + '</div>')
    return (f'<section class="piso" data-inter="piso" aria-labelledby="h-piso"><h2 id="h-piso">Qual vassoura para o seu piso?</h2>'
            f'<div class="piso__chips" role="group" aria-label="Escolha o piso">{chips}</div><div aria-live="polite">{panels}</div></section>')


def filtro_html(target, label, what):
    return (f'<div class="filtro" data-inter="filtro" data-alvo="{target}"><label>{esc(label)} <input type="search" autocomplete="off" '
            f'placeholder="{esc(what)}"></label><p class="filtro__n" aria-live="polite"></p></div>')


PISO_TOP = {'/guias/como-escolher-vassoura': 'porcelanato', '/guias/tipos-de-vassoura': 'porcelanato', '/guias/vassoura-para-porcelanato': 'porcelanato'}
PISO_END = {'/guias/vassoura-boa-e-vassoura-ruim': 'porcelanato', '/guias/vassoura-de-pelo-ou-nylon': 'ceramica', '/guias/vassoura-que-nao-levanta-poeira': 'porcelanato',
            '/guias/quanto-custa-uma-vassoura': 'ceramica', '/guias/vassoura-mop-rodo-ou-robo': 'porcelanato', '/guias/vassoura-para-pelo-de-pet': 'pet',
            '/guias/kit-vassoura-pa-e-rodo': 'ceramica', '/guias/vassoura-emborrachada': 'pet', '/guias/vassoura-de-piacava': 'quintal',
            '/guias/como-varrer-a-casa': 'ceramica', '/guias/vassoura-de-cabo-curto-ou-longo': 'quintal'}
FILTROS = {'/perguntas': ('dl.qa', 'Procurar nas perguntas', 'ex.: porcelanato, cabo, pet'),
           '/glossario': ('dl.gloss__list', 'Procurar no glossário', 'ex.: cepo, rosca, piaçava'),
           '/vassoura-em-outros-idiomas': ('ul.idiomas', 'Procurar uma língua', 'ex.: japonês, tupi, hindi')}


def _before_faq(main, block):
    i = main.find('<section aria-labelledby="perguntas">')
    if i < 0: i = main.find('<section class="sources"')
    if i < 0: i = main.find('</article>')
    return main[:i] + block + main[i:]


def build():
    for p in PAGES:
        path = p['path']; m = p['main']
        if path.startswith('/catalogo/') and path[10:] in BY:
            a = path[10:]
            block = comparar_html(a, contraste(a))
            i = m.find('<div class="doc')
            m = m[:i] + f'<section class="section section--tight"><div class="wrap">{block}</div></section>' + m[i:]
        elif path.startswith('/mundo/'):
            local = [c for c in CATALOG if c.get('mundo') == path]
            if path == '/mundo/brasil': a, b = 'vassoura-de-pelo', 'vassoura-de-piacava'
            elif local or path in MUNDO_TIPO: a = local[0]['slug'] if local else MUNDO_TIPO[path]; b = contraste(a)
            else: continue
            m = _before_faq(m, comparar_html(a, b, 'Compare as vassouras daqui com as do Brasil' if path != '/mundo/brasil' else 'Compare duas vassouras brasileiras'))
        elif path in PISO_TOP:
            m = insert_after_h2(m, 'top', piso_html(PISO_TOP[path]))
        elif path in PISO_END:
            m = _before_faq(m, piso_html(PISO_END[path]))
        elif path in FILTROS:
            sel, label, what = FILTROS[path]
            tag = sel.split('.')[0]; cls = sel.split('.')[1]
            j = m.find(f'<{tag} class="{cls}"')
            if path == '/perguntas': j = m.find('<article class="prose">') + len('<article class="prose">')
            if j < 0: continue
            m = m[:j] + filtro_html(sel, label, what) + m[j:]
        else:
            continue
        p['main'] = m
