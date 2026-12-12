"""/catalogo and one page per broom type."""
from vsite.config import R3D, SITE, TODAY, TODAY_BR, esc
from vsite.content import CATALOG, GROUPS
from vsite.media import IMG, VIDS, figure, picture, video
from vsite.components import cat_card, fontes_html, guide_card, meter, phead, qa_html
from vsite.model import add, PAGES
from content.paginas_novas.vassouras_de_verdade import CATALOG_LINKS as REAL_LINKS



def build():
    cards = ''.join(cat_card(c) for c in CATALOG)
    filters = '<div class="cfilter" role="group" aria-label="Filtrar vassouras"><button type="button" class="chipbtn is-on" data-f="all" aria-pressed="true">Todas</button>' + ''.join(f'<button type="button" class="chipbtn" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in GROUPS.items()) + '<label class="cfilter__q"><span class="sr">Buscar no catálogo</span><input type="search" placeholder="Buscar: porcelanato, quintal, pet…" data-q></label></div>'
    cat_intro = (f'<p>{len(CATALOG)} tipos de vassoura, das que estão em toda casa brasileira às que varrem o outro lado do mundo. Cada ficha diz do que as cerdas são feitas, onde a vassoura funciona, onde evitar e como cuidar. A dureza é uma escala editorial, de muito macia a dura.</p>')
    cr = [('Início', '/'), ('Catálogo', '/catalogo')]
    vid_cat = video('lineup', 'Tipos de vassoura lado a lado.') if 'lineup' in VIDS else figure('lineup')
    main = phead(cr, 'Catálogo de vassouras', 'Todos os tipos de vassoura, com cerdas, piso, dureza e cuidados. Sem marcas, sem preço: o que cada vassoura é e para que serve.', f'Catálogo · {len(CATALOG)} tipos · atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>', field=True)
    main += f'<section class="section"><div class="wrap"><div class="cat-intro">{cat_intro}{vid_cat}</div>{filters}<ul class="ccards" data-cards>{cards}</ul><p class="cempty" data-empty hidden>Nenhuma vassoura com esse termo. <a href="/guias">Veja os guias</a>.</p></div></section>'
    main += ('<section class="section section--rule"><div class="wrap"><h2 class="h2">Comparação rápida</h2><div class="table-wrap"><table><caption>Os tipos do catálogo, lado a lado</caption><thead><tr><th scope="col">Vassoura</th><th scope="col">Cerdas</th><th scope="col">Melhor para</th><th scope="col">Evite</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row"><a href="/catalogo/{c["slug"]}">{esc(c["nome"])}</a></th><td data-label="Cerdas">{esc(c["cerdas"])}</td><td data-label="Melhor para">{esc(c["piso"])}</td><td data-label="Evite">{esc(c["evite"])}</td></tr>' for c in CATALOG)
             + '</tbody></table></div></div></section>')
    itemlist = {'@type': 'ItemList', '@id': SITE + '/catalogo#lista', 'name': 'Catálogo de vassouras', 'numberOfItems': len(CATALOG),
                'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/catalogo/{c["slug"]}', 'name': c['nome']} for i, c in enumerate(CATALOG)]}
    CAT_JS = '<script type="module">const b=[...document.querySelectorAll("[data-f]")],q=document.querySelector("[data-q]"),cs=[...document.querySelectorAll("[data-cards] .ccard")],e=document.querySelector("[data-empty]");let f="all";const n=s=>s.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();function run(){const t=n(q.value.trim());let v=0;for(const c of cs){const ok=(f==="all"||c.dataset.g===f)&&(!t||n(c.dataset.n).includes(t));c.hidden=!ok;v+=ok}e.hidden=v>0}b.forEach(x=>x.addEventListener("click",()=>{f=x.dataset.f;b.forEach(y=>{y.classList.toggle("is-on",y===x);y.setAttribute("aria-pressed",y===x)});run()}));q.addEventListener("input",run);const p=new URLSearchParams(location.search).get("q");if(p){q.value=p;run()}</script>'
    add('/catalogo', 'Catálogo de vassouras: todos os tipos, cerdas, piso e cuidados | vassoura.com.br',
        f'Catálogo com {len(CATALOG)} tipos de vassoura: pelo, nylon, piaçava, palha, vassourão, emborrachada, rodo, de teto, de galhos e vassouras do mundo. Cerdas, piso indicado, dureza e cuidados de cada uma.',
        main, 'Catálogo de vassouras', cr, kind='collection', img='lineup', extra_ld=[itemlist], scripts=CAT_JS, published=R3D,
        video_ld=['lineup'] if 'lineup' in VIDS else [])

    CAT_VID = {'vassoura-de-piacava': 'uso-quintal', 'vassoura-de-pelo': 'uso-porcelanato', 'vassoura-de-palha': 'fabrica-amarrando', 'vassoura-emborrachada': 'uso-pet', 'vassoura-de-gari': None}
    for i, c in enumerate(CATALOG):
        cr = [('Início', '/'), ('Catálogo', '/catalogo'), (c['nome'], '/catalogo/' + c['slug'])]
        facts = (f'<dl class="facts"><div><dt>Também chamada</dt><dd>{esc(c["aka"])}</dd></div>' + (f'<div><dt>Origem</dt><dd>{esc(c["pais"])}</dd></div>' if c.get('pais') else '') +
                 f'<div><dt>Cerdas</dt><dd>{esc(c["cerdas"])}</dd></div><div><dt>Dureza</dt><dd>{meter(c["dureza"])}</dd></div><div><dt>Melhor para</dt><dd>{esc(c["piso"])}</dd></div>'
                 f'<div><dt>Evite</dt><dd>{esc(c["evite"])}</dd></div><div><dt>Grupo</dt><dd>{GROUPS[c["grupo"]]}</dd></div></dl>')
        body = ''.join(f'<p>{esc(t)}</p>' for t in c['texto'])
        vk = CAT_VID.get(c['slug'])
        if vk and vk in VIDS: body += video(vk)
        body += f'<h2 id="cuidados">Cuidados</h2><p>{esc(c["cuidados"])}</p>'
        gal = [g for g in c['galeria'] if g in IMG and g != vk]
        if gal:
            body += '<h2 id="galeria">Galeria</h2><div class="gallery">' + ''.join(figure(g, sizes='(min-width: 900px) 330px, 50vw') for g in gal) + '</div>'
        if c.get('mundo'):
            body += f'<p>Mais sobre esta vassoura e o país dela, com fontes, em <a href="{c["mundo"]}">Vassouras pelo mundo</a>.</p>'
        if c['slug'] in REAL_LINKS:
            body += f'<p>Fotos e vídeos de verdade desta vassoura, de quem faz e de quem usa: <a href="/vassouras-de-verdade#{REAL_LINKS[c["slug"]]}">Vassouras de verdade pelo mundo</a>.</p>'
        if c['guias']:
            body += '<h2 id="guias">Guias relacionados</h2><ul>' + ''.join(f'<li><a href="/guias/{g}">{esc(guide_card(g)[0])}</a>: {esc(guide_card(g)[1])}</li>' for g in c['guias']) + '</ul>'
        body += fontes_html(c['fontes'])
        faq = [(f'Para que serve a {c["nome"].lower()}?' if not c['nome'].startswith(('Rodo','Mop','Kit','Besom','Vassourão','Walis','Edo','Chổi','Scopa')) else f'Para que serve: {c["nome"]}?', f'{c["resumo"]} Melhor para: {c["piso"]}. Evite: {c["evite"]}.'),
               (f'Como cuidar: {c["nome"]}?', c['cuidados'])]
        body += qa_html(faq)
        hero = f'<div class="item-hero">{picture(c["img"], c["nome"], sizes="(min-width: 900px) 520px, 100vw", eager=True)}<div>{facts}</div></div>'
        others = [CATALOG[(i + k) % len(CATALOG)] for k in range(1, 5)]
        more = '<section class="section section--rule"><div class="wrap"><h2 class="h2">Outras vassouras</h2><ul class="ccards ccards--4">' + ''.join(cat_card(o) for o in others) + '</ul><p><a class="more" href="/catalogo">Ver o catálogo completo</a></p></div></section>'
        main = phead(cr, c['nome'], c['resumo'], f'Catálogo · {GROUPS[c["grupo"]]}', field=False)
        main += f'<section class="section section--tight"><div class="wrap">{hero}</div></section><div class="doc doc--single"><article class="prose">{body}</article></div>{more}'
        # A broom type is a term in a reference catalog, not a product on sale: DefinedTerm, no offers/ratings.
        prod = {'@type': 'DefinedTerm', '@id': f'{SITE}/catalogo/{c["slug"]}#tipo', 'name': c['nome'], 'termCode': c['slug'],
                'description': c['resumo'] + ' ' + ' '.join(c['texto']), 'image': f'{SITE}/img/{c["img"]}-{IMG[c["img"]]["widths"][-1]}.webp',
                'alternateName': [a.strip() for a in c['aka'].split(',')], 'url': f'{SITE}/catalogo/{c["slug"]}',
                'inDefinedTermSet': {'@type': 'DefinedTermSet', '@id': f'{SITE}/catalogo#lista', 'name': 'Catálogo de vassouras', 'url': f'{SITE}/catalogo'}}
        add('/catalogo/' + c['slug'], f'{c["nome"]}: o que é, para que serve e como cuidar | vassoura.com.br',
            f'{c["nome"]} ({c["aka"]}): {c["resumo"]} Cerdas, piso indicado, o que evitar e cuidados.'[:300],
            main, c['nome'], cr, kind='item', img=c['img'], faq=faq, extra_ld=[prod], published=R3D, video_ld=[vk] if vk and vk in VIDS else [])
