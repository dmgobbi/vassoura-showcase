"""/loja: brooms and everything for sweeping, in real stores, through affiliate links (issue #48).

Data: content/loja/produtos.json (every product page opened and checked on its `visto` date) and
content/loja/programs.json (the public affiliate IDs). Links: vsite/afiliados.py. The page never links a store
directly: each "Comprar" points to /ir/<id>, the Worker's click-counting redirect (deploy/worker.tpl.js).

Looks like a marketplace (search bar, category rail, dense grid, a detail sheet), with these house rules:
- no prices (they change during the day and the right one is the store's at checkout), no stars, no "mais vendido",
  no discounts or urgency;
- the order is stated on the page: brooms first, then rodos, pás, mops and the rest; inside a kind the maker's own
  brand before reseller kits; nobody pays for position;
- one quiet disclosure in the page footer (afiliados.AVISO + the Amazon Associates sentence); every buy link is
  rel="sponsored"; the store name shows on each card ("na Amazon");
- photos: Mercado Livre products show the listing's own picture, hotlinked from mlstatic.com as the store serves it
  (`foto` in produtos.json). Amazon allows product images only through its API (PA-API/Creators API), and the
  Magalu affiliate program gives no image feed, so those products show our own studio photo of the product type
  (static/img/loja/, made with an image generator). The page says so once, and the detail sheet repeats it for that photo.
The other pages only link here (the quiz results, the clinic, each catalog type), so they keep no affiliate links.
"""
import collections, json, re
from vsite.config import SITE, TODAY, esc
from vsite.components import phead, qa_html
from vsite.model import add, PAGES
from vsite import afiliados

LOJAS = {'amazon': 'Amazon', 'magalu': 'Magalu', 'mercadolivre': 'Mercado Livre'}
NA = {'amazon': 'na Amazon', 'magalu': 'no Magalu', 'mercadolivre': 'no Mercado Livre'}
CATS = collections.OrderedDict([
    ('vassouras', 'Vassouras'), ('rodos', 'Rodos'), ('pas', 'Pás'), ('mops', 'Mops'), ('kits', 'Kits'),
    ('refis', 'Refis'), ('cabos', 'Cabos'), ('organizadores', 'Suportes'), ('espanadores', 'Espanadores')])
PISOS = collections.OrderedDict([
    ('porcelanato', ('Porcelanato, laminado ou madeira', 'liso')), ('ceramica', ('Cerâmica', 'ceramica')),
    ('externo', ('Quintal, cimento ou calçada', 'externo')), ('tapete', ('Tapete', 'tapete'))])
USOS = collections.OrderedDict([
    ('dia-a-dia', 'Dia a dia'), ('poeira-fina', 'Poeira fina'), ('pet', 'Pelo de pet e cabelo'), ('quintal', 'Folhas e terra'),
    ('agua', 'Água e lavar'), ('cantos', 'Cantos e alto'), ('area-grande', 'Área grande'), ('guardar', 'Guardar'), ('reposicao', 'Peça de reposição')])
PISO_NOMES = {'porcelanato': 'porcelanato', 'ceramica': 'cerâmica', 'externo': 'área externa', 'tapete': 'tapete'}

# Clinic problem -> what helps, as a /loja filter (the clinic page gets a link under each card).
CLINICA = {
    'cerdas-soltando': ('?cat=organizadores', 'Suportes para guardar pendurada'),
    'vassoura-torta': ('?cat=organizadores', 'Suportes para guardar pendurada'),
    'cabelo-enrolado': ('?uso=pet', 'Vassouras emborrachadas e varredora'),
    'linha-de-poeira': ('?cat=pas', 'Pás de borda rente ao chão'),
    'levanta-poeira': ('?tipo=vassoura-de-pelo', 'Vassouras de pelo'),
    'cabo-quebrado': ('?cat=cabos', 'Cabos de rosca'),
}

# Our studio photos (static/img/loja/<key>.webp), one per kind of product. Most specific first: id, then tipo, then category.
FOTO_ID = {
    'amz-condor-cerdas-cruzadas': 'vassoura-sem-cabo', 'amz-condor-uso-interno': 'vassoura-sem-cabo', 'amz-novica-original-sem-cabo': 'vassoura-sem-cabo',
    'amz-mor-sem-cabo': 'vassoura-sem-cabo', 'amz-cantoneira-nylon': 'vassoura-cantoneira', 'amz-istosim-rodo-articulado': 'rodo-pia',
    'amz-sanremo-rodo-pia': 'rodo-pia', 'amz-novica-clipa-escova': 'pa-escova', 'amz-flashlimp-refil-giratorio': 'refil-mop',
    'amz-novica-refil-espuma-sekito': 'refil-mop', 'amz-flashlimp-refil-mop-spray': 'refil-microfibra', 'amz-flashlimp-refil-vassoura-magica': 'refil-microfibra',
    'amz-espanador-extensivel-280': 'espanador-extensivel', 'mgl-bettanin-varredora-bt271': 'varredora', 'mgl-flashlimp-mop-7671': 'mop-esponja'}
FOTO_TIPO = {'vassoura-de-nylon': 'vassoura-nylon', 'vassoura-de-pelo': 'vassoura-pelo', 'vassoura-de-piacava': 'vassoura-piacava',
             'vassoura-de-gari': 'vassoura-gari', 'vassourao': 'vassoura-gari', 'vassoura-emborrachada': 'vassoura-borracha',
             'mop-spray': 'mop-spray', 'kit-vassoura-pa-e-rodo': 'kit'}
FOTO_CAT = {'vassouras': 'vassoura-nylon', 'rodos': 'rodo', 'pas': 'pa-cabo', 'mops': 'mop-giratorio', 'kits': 'kit', 'refis': 'refil-microfibra',
            'cabos': 'cabos', 'organizadores': 'suporte', 'espanadores': 'espanador-penas'}
CAT_ORDER = list(CATS)
NOREF = ' referrerpolicy="no-referrer"'
NOTA_FOTO = 'Imagem ilustrativa do tipo de produto, feita por nós. A foto do anúncio está na loja.'


def foto(p):
    """(src, from_store). Store photos only where the store's program allows it (see the module docstring)."""
    if p.get('foto'): return p['foto'], True
    return '/img/loja/' + (FOTO_ID.get(p['id']) or FOTO_TIPO.get(p['tipo']) or FOTO_CAT[p['cat']]) + '.webp', False


def ordered(P):
    """Brooms first, then rodos, pás, mops and the rest (CATS order). Inside a kind: the actual brooms before other
    sweepers (the carpet sweeper sits in Vassouras), then products sold under the maker's own brand, then alphabetical."""
    own = lambda p: 1 if ('Sem marca' in p['marca'] or 'revendedor' in p['marca']) else 0
    broom = lambda p: 0 if p['cat'] != 'vassouras' or p['nome'].lower().startswith('vassoura') else 1
    return sorted(P, key=lambda p: (CAT_ORDER.index(p['cat']), broom(p), own(p), p['nome'].lower()))


def br_date(d):
    d = d.split('-'); return f'{d[2]}/{d[1]}/{d[0]}'


def card(p):
    src, real = foto(p)
    pisos = ' · '.join(PISO_NOMES[x] for x in p['pisos'])
    n = ' '.join([p['nome'], p['marca'], p['nota'], CATS[p['cat']], LOJAS[p['loja']], ' '.join(USOS[u] for u in p['usos']), ' '.join(PISO_NOMES[x] for x in p['pisos']), p['tipo'] or ''])
    return (f'<li class="mk-card" id="p-{p["id"]}" data-id="{p["id"]}" data-cat="{p["cat"]}" data-pisos="{" ".join(p["pisos"])}" data-usos="{" ".join(p["usos"])}" data-tipo="{p["tipo"] or ""}" data-loja="{p["loja"]}" data-n="{esc(n.lower())}">'
            f'<button type="button" class="mk-card__open" data-open="{p["id"]}"><span class="mk-pic{" mk-pic--loja" if real else ""}">'
            f'<img src="{esc(src)}" alt="" width="320" height="320" loading="lazy" decoding="async"{NOREF if real else ""}></span>'
            f'<span class="mk-card__t">{esc(p["nome"])}</span></button>'
            f'<p class="mk-card__b">{esc(p["marca"])}</p>'
            + (f'<p class="mk-card__p">{esc(pisos[:1].upper() + pisos[1:])}</p>' if pisos else '')
            + f'<div class="mk-card__f"><span class="mk-store">{NA[p["loja"]]}</span>'
            f'<a class="mk-buy" href="/ir/{p["id"]}" rel="noopener noreferrer sponsored" target="_blank" data-loja="{p["loja"]}">Comprar<span class="sr"> {esc(p["nome"])} {NA[p["loja"]]} (abre a loja em outra aba)</span></a></div></li>')


def pill(group, key, label, img=''):
    pic = f'<img src="{img}" alt="" width="56" height="56" loading="lazy">' if img else ''
    on = key == ''
    return f'<button type="button" class="mk-pill{" is-on" if on else ""}" data-{group}="{key}" aria-pressed="{"true" if on else "false"}">{pic}<span>{esc(label)}</span></button>'


def build():
    P = ordered(afiliados.products())
    by_loja = collections.Counter(LOJAS[p['loja']] for p in P)
    lojas_txt = ', '.join(f'{n} {NA[k]}' for k, n in sorted(((k, sum(1 for p in P if p['loja'] == k)) for k in LOJAS), key=lambda x: -x[1]) if n)
    visto = max(p['visto'] for p in P); visto_br = br_date(visto)
    n_cat = collections.Counter(p['cat'] for p in P)
    cr = [('Início', '/'), ('Loja', '/loja')]
    from vsite.components import crumbs_html
    top = ('<header class="mk-top"><div class="wrap">' + crumbs_html(cr) +
           '<div class="mk-top__row"><h1 class="mk-h1">Loja <span>Vassoura</span></h1>'
           '<label class="mk-q"><span class="sr">Buscar na loja</span>'
           '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
           '<input type="search" placeholder="Buscar vassoura, rodo, mop, piaçava…" data-q autocomplete="off" enterkeyhint="search"></label></div>'
           f'<p class="mk-sub">{len(P)} produtos para varrer e limpar, de lojas que você conhece. A compra é feita na loja.</p></div></header>')
    rail = ('<nav class="mk-rail" aria-label="Categorias"><div class="wrap"><div class="mk-rail__in">' + pill('cat', '', 'Tudo', '/img/loja/kit.webp')
            + ''.join(pill('cat', k, v, f'/img/loja/{FOTO_CAT[k]}.webp') for k, v in CATS.items() if n_cat[k]) + '</div></div></nav>')
    group = lambda g, items, title: (f'<div class="mk-f" role="group" aria-labelledby="f-{g}"><h2 class="mk-f__h" id="f-{g}">{title}</h2>'
                                     f'<button type="button" class="mk-opt is-on" data-{g}="" aria-pressed="true">Todos</button>'
                                     + ''.join(f'<button type="button" class="mk-opt" data-{g}="{k}" aria-pressed="false">{esc(v)}</button>' for k, v in items) + '</div>')
    side = ('<details class="mk-side" data-side><summary class="mk-side__s">Filtros <span data-nf></span></summary><div class="mk-side__in">'
            + group('piso', [(k, v[0]) for k, v in PISOS.items()], 'Piso')
            + group('uso', USOS.items(), 'Para quê')
            + group('loja', [(k, LOJAS[k]) for k in LOJAS if by_loja[LOJAS[k]]], 'Loja')
            + '</div></details>')
    grid = f'<ul class="mk-grid" data-grid>{"".join(card(p) for p in P)}</ul>'
    vazio = ('<div class="lj-empty" data-empty hidden><p>Nada com essa combinação de filtros.</p>'
             '<p class="btns"><button type="button" class="btn" data-reset>Ver todos os produtos</button> <button type="button" class="btn btn--ghost" data-relax>Tirar só o último filtro</button></p></div>')
    head = ('<div class="mk-head"><h2 class="mk-head__t" data-title>Todos os produtos</h2><p class="mk-count" aria-live="polite" data-count></p></div>'
            '<p class="lj-tipo" data-tipo-row hidden></p>')
    data = {p['id']: {'n': p['nome'], 'b': p['marca'], 'd': p['nota'], 'c': CATS[p['cat']], 'l': NA[p['loja']], 's': LOJAS[p['loja']],
                      'p': [PISO_NOMES[x] for x in p['pisos']], 'u': [USOS[u] for u in p['usos']], 'v': br_date(p['visto']), 'dv': p['visto'],
                      'f': foto(p)[0], 'r': foto(p)[1]} for p in P}
    blob = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    sheet = ('<dialog class="mk-sheet" data-sheet aria-labelledby="mk-sheet-t"><div class="mk-sheet__in">'
             '<button type="button" class="mk-sheet__x" data-close aria-label="Fechar">×</button>'
             '<figure class="mk-sheet__pic"><img alt="" width="640" height="640" data-s-img><figcaption data-s-cap hidden>' + esc(NOTA_FOTO) + '</figcaption></figure>'
             '<div class="mk-sheet__txt"><p class="mk-sheet__k" data-s-k></p><h2 class="mk-sheet__t" id="mk-sheet-t" data-s-t></h2>'
             '<p class="mk-sheet__d" data-s-d></p><dl class="mk-sheet__dl"><dt>Pisos</dt><dd data-s-p></dd><dt>Bom para</dt><dd data-s-u></dd></dl>'
             '<a class="mk-buy mk-buy--big" rel="noopener noreferrer sponsored" target="_blank" data-s-buy>Comprar</a>'
             '<p class="mk-sheet__n">Preço, frete e entrega aparecem <span data-s-s></span>. Página conferida em <time data-s-v></time>.</p></div></div></dialog>'
             f'<script type="application/json" id="mk-data">{blob}</script>')
    foot = (f'<footer class="mk-foot"><p>{esc(afiliados.AVISO)} Como associado da Amazon, o vassoura.com.br ganha com compras qualificadas.</p>'
            '<p>Fotos: as dos produtos do Mercado Livre são as dos próprios anúncios; as demais são imagens ilustrativas feitas por nós, uma por tipo de produto. '
            'O vassoura.com.br não vende, não entrega e não vê o seu pedido. <a href="#como-escolhemos">Como esta loja é feita</a>.</p></footer>')
    escolha = (
        '<section class="section section--rule"><div class="wrap lj-ponte"><h2 class="h2">Não sabe qual escolher?</h2><ul class="lj-pontes">'
        '<li><a href="/jogos/vassoura-ideal"><b>Quiz da vassoura ideal</b><span>Cinco perguntas sobre piso, espaço e sujeira. O resultado abre aqui com o tipo certo.</span></a></li>'
        '<li><a href="/guias/clinica-da-vassoura"><b>Clínica da vassoura</b><span>Cerdas soltando, cabelo enrolado, a linha de poeira: o conserto e, quando precisa, a peça.</span></a></li>'
        '<li><a href="/catalogo"><b>Catálogo de vassouras</b><span>Cada tipo, com cerdas, piso e cuidados, sem marca. Cada ficha tem um atalho para a loja.</span></a></li>'
        '</ul></div></section>')
    como = (
        '<section class="section section--rule"><div class="wrap prose lj-como"><h2 class="h2" id="como-escolhemos">Como esta loja é feita</h2>'
        f'<p>São {len(P)} produtos: {lojas_txt}. Cada um foi aberto na própria loja em {visto_br} para conferir se a página existe, se é o produto descrito e se estava à venda.</p>'
        '<p><b>A ordem não é ranking.</b> As vassouras vêm primeiro, depois rodos, pás, mops, kits, refis, cabos, suportes e espanadores. Dentro de cada tipo, primeiro os vendidos com a marca de quem fabrica (entre as vassouras, a varredora de tapete fica por último), depois os kits e os sem marca informada, em ordem alfabética. Nenhuma loja ou marca paga por posição, e não usamos “mais vendido” nem nota de estrelas.</p>'
        '<p><b>Sem preço aqui.</b> O preço muda várias vezes por dia, ainda mais em promoção. O que vale é o da loja, na hora da compra.</p>'
        '<p><b>As fotos.</b> Nos produtos do Mercado Livre, a foto é a do anúncio, servida pelo próprio Mercado Livre. A Amazon só permite foto de produto pela ferramenta oficial dela, então nos produtos da Amazon e do Magalu a foto é uma imagem nossa do tipo de produto, não do modelo exato. A foto do anúncio está na loja.</p>'
        '<p>O piso e o uso de cada produto vêm do anúncio e dos nossos guias, como <a href="/guias/como-escolher-vassoura">Como escolher uma vassoura</a>.</p>'
        '</div></section>')
    faq = [('O vassoura.com.br vende vassouras?', 'Não. A loja reúne produtos de lojas como Amazon, Mercado Livre e Magalu. A compra, a entrega e a troca são com a loja.'),
           ('O que é um link de afiliado?', afiliados.AVISO),
           ('Por que não aparece o preço?', 'Porque ele muda várias vezes por dia. Um preço antigo na nossa página poderia enganar. O certo é o da loja, na hora.'),
           ('Como vocês escolheram estes produtos?', 'Pelo tipo de vassoura que cada piso pede, segundo os nossos guias, e por produtos de marcas que fabricam vassouras no Brasil. Cada página foi aberta e conferida; nenhuma marca pagou para entrar.')]
    main = (top + rail + f'<section class="mk"><div class="wrap mk-body">{side}<div class="mk-main">{head}{grid}{vazio}</div></div>'
            f'<div class="wrap">{foot}</div></section>{sheet}'
            f'{escolha}{como}<section class="section section--rule"><div class="wrap prose">{qa_html(faq)}</div></section>')
    itemlist = {'@type': 'ItemList', '@id': SITE + '/loja#produtos', 'name': 'Loja de vassouras', 'numberOfItems': len(P),
                'itemListOrder': 'https://schema.org/ItemListUnordered',
                'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p['nome']} for i, p in enumerate(P)]}
    add('/loja', 'Loja de vassouras: vassouras, rodos, pás, mops e suportes por piso e uso | vassoura.com.br',
        f'{len(P)} produtos para varrer e limpar na Amazon, no Mercado Livre e no Magalu: vassouras de pelo, nylon e piaçava, rodos, pás, mops, refis, cabos e suportes. Filtre por piso e uso.',
        main, 'Loja de vassouras', cr, kind='collection', img='lineup', faq=faq, extra_ld=[itemlist],
        scripts='<script src="/js/loja.js" defer></script>', published=TODAY)
    _tie_in(P)


def _tie_in(P):
    """Links from the editorial pages to /loja (internal links only; the affiliate links stay on /loja)."""
    tipos = collections.Counter(p['tipo'] for p in P if p['tipo'])
    by = {p['path']: p for p in PAGES}
    # quizzes: the result card gets "Ver na loja" for types the shop has
    for path in ('/jogos/vassoura-ideal', '/jogos/qual-vassoura-voce-seria'):
        if path in by:
            by[path]['scripts'] = f'<script>window.LOJA_TIPOS = {json.dumps(dict(tipos), separators=(",", ":"))};</script>' + by[path]['scripts']
    # catalog type pages: a strip under the hero
    for slug, n in tipos.items():
        p = by.get('/catalogo/' + slug)
        if not p: continue
        nome = p['h1']
        strip = (f'<section class="section section--tight"><div class="wrap"><p class="lj-strip"><span>Na loja: {n} {"opção" if n == 1 else "opções"} de {esc(nome.lower())}, com o piso e o uso de cada uma.</span>'
                 f' <a class="btn btn--ghost" href="/loja?tipo={slug}">Ver na loja</a></p></div></section>')
        p['main'] = p['main'].replace('<div class="doc doc--single">', strip + '<div class="doc doc--single">', 1)
    # catalog hub
    if '/catalogo' in by:
        by['/catalogo']['main'] = by['/catalogo']['main'].replace('<ul class="ccards" data-cards>',
            f'<p class="lj-strip"><span>Já sabe o tipo? A <a href="/loja">loja</a> tem {len(P)} produtos, filtrados por piso e uso.</span></p><ul class="ccards" data-cards>', 1)
    # clinic: under each card, what helps
    cl = by.get('/guias/clinica-da-vassoura')
    if cl:
        for cid, (q, label) in CLINICA.items():
            cl['main'] = re.sub(rf'(<section class="clin-card" id="{cid}".*?)(<button class="btn clin-btn")',
                                lambda m: m.group(1) + f'<p class="clin-loja"><a href="/loja{q}">Na loja: {esc(label)}</a></p>' + m.group(2),
                                cl['main'], count=1, flags=re.S)
