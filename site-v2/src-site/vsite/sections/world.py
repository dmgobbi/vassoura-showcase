"""/mundo/<pais> pages and the /vassouras-do-mundo hub."""
import re
from vsite.config import R3D, SITE, TODAY, TODAY_BR, esc
from vsite.content import CATALOG, REGIOES, WORLD
from vsite.media import CAPS, VIDS, figure, fill_figs, picture, video
from vsite.components import cat_card, fontes_html, insert_after_h2, phead, qa_html, toc_html
from vsite.model import add, PAGES
from content.paginas_novas.vassouras_de_verdade import MUNDO_LINKS



def build():
    # exec'd inside build.py (shares globals) — world pages + hub
    PREP = {'brasil':'no','estados-unidos':'nos','mexico':'no','reino-unido':'no','alemanha':'na','italia':'na','suecia':'na','russia':'na','japao':'no','china':'na',
            'coreia-do-sul':'na','vietna':'no','filipinas':'nas','india':'na','nigeria':'na','marrocos':'no'}
    CATI = {c['slug']: c for c in CATALOG}
    def vids_in(h): return [k for k in re.findall(r'\{\{vid:([a-z0-9-]+)\|', h) if k in VIDS]
    for w in WORLD:
        s = w['slug']; pth = '/mundo/' + s; prep = PREP[s]
        cr = [('Início', '/'), ('Vassouras pelo mundo', '/vassouras-do-mundo'), (w['nome'], pth)]
        facts = (f'<dl class="facts"><div><dt>Região</dt><dd>{REGIOES[w["regiao"]]}</dd></div><div><dt>Como se chama</dt><dd>{esc(w["nomes"])}</dd></div>'
                 f'<div><dt>Materiais</dt><dd>{esc(w["materiais"])}</dd></div><div><dt>Cabo</dt><dd>{esc(w["cabo"])}</dd></div></dl>')
        whtml = w['html']
        vl = vids_in(whtml)
        body = fill_figs(whtml)
        if w.get('vid') and w['vid'] in VIDS and w['vid'] not in vl:
            body = insert_after_h2(body, re.findall(r'<h2 id="([^"]+)"', body)[0], video(w['vid'])) if '<h2 id=' in body else body + video(w['vid'])
            vl.append(w['vid'])
        if s in MUNDO_LINKS:
            body += f'<p>Quer ver de verdade? Fotos e vídeos reais, de quem faz e de quem usa, em <a href="/vassouras-de-verdade#{MUNDO_LINKS[s]}">Vassouras de verdade pelo mundo</a>.</p>'
        cats = [CATI[c] for c in w['catalogo'] if c in CATI]
        if cats:
            body += '<h2 id="catalogo">No catálogo</h2><ul class="ccards ccards--4">' + ''.join(cat_card(c, sizes='(min-width: 900px) 220px, 50vw') for c in cats) + '</ul>'
        art = body + qa_html(w['faq']) + fontes_html(w['fontes'])
        hero = f'<div class="item-hero">{picture(w["img"], CAPS.get(w["img"]), sizes="(min-width: 900px) 520px, 100vw", eager=True)}<div>{facts}</div></div>'
        i = WORLD.index(w); nb = [WORLD[(i + k) % len(WORLD)] for k in (1, 2, 3, 4)]
        more = ('<section class="section section--rule"><div class="wrap"><h2 class="h2">Outros países</h2><ul class="gcards">' +
                ''.join(f'<li class="gcard"><a href="/mundo/{o["slug"]}">{picture(o["img"], "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{esc(o["nome"])}</span></a><p>{esc(o["resumo"])}</p></li>' for o in nb) +
                '</ul><p><a class="more" href="/vassouras-do-mundo">Todos os países</a></p></div></section>')
        h1 = f'A vassoura {prep} {w["nome"]}'
        main = phead(cr, h1, w['resumo'], f'Vassouras pelo mundo · {REGIOES[w["regiao"]]} · atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>')
        toc = toc_html(art, 'Nesta página')
        main += f'<section class="section section--tight"><div class="wrap">{hero}</div></section><div class="doc{"" if toc else " doc--single"}">{toc}<article class="prose">{art}</article></div>{more}'
        place = {'@type': 'Country', 'name': w['nome'], 'identifier': w['code']}
        add(pth, f'Vassoura {prep} {w["nome"]}: nomes, materiais e costumes | vassoura.com.br',
            f'Como é a vassoura {prep} {w["nome"]}: {w["nomes_curto"] if w.get("nomes_curto") else w["nomes"]}. {w["resumo"]}'[:300],
            main, h1, cr, kind='article', img=w['img'], faq=w['faq'], published=R3D, video_ld=vl)

    # hub
    cr = [('Início', '/'), ('Vassouras pelo mundo', '/vassouras-do-mundo')]
    main = phead(cr, 'Vassouras pelo mundo', 'Como se varre em cada país: os nomes, as fibras, o cabo curto ou longo e as crenças. Com fontes em cada página.',
                 f'{len(WORLD)} países · atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>', field=True)
    intro = ('<p>A vassoura existe em toda parte, mas muda de forma. No Brasil, ela tem cabo longo e rosca universal; na Índia e na Nigéria, é um feixe curto, sem cabo; no Japão, há uma para cada lugar da casa. '
             'As fibras também contam a geografia: piaçava na Bahia, sorgo nos Estados Unidos, na Itália e no México, bambu na China e no Japão, nervuras de palmeira na África Ocidental e nas Filipinas.</p>'
             '<p>Cada página traz os nomes locais, os materiais, o tamanho do cabo, os costumes e as fontes. Para a comparação direta, veja <a href="/brasil-e-o-mundo">O Brasil e o mundo</a>; para as buscas de cada país, <a href="/o-que-o-mundo-pergunta">O que o mundo pergunta</a>. E para ver as vassouras de verdade, em fotos e vídeos reais, <a href="/vassouras-de-verdade">Vassouras de verdade pelo mundo</a>.</p>')
    main += f'<section class="section"><div class="wrap"><div class="cat-intro"><div>{intro}</div>{video("templo-japones") if "templo-japones" in VIDS else figure("templo-japones")}</div>'
    for rk, rn in REGIOES.items():
        ws = [w for w in WORLD if w['regiao'] == rk]
        main += f'<h2 class="h2 h2--gal" id="{rk}">{rn}</h2><ul class="gcards">' + ''.join(
            f'<li class="gcard"><a href="/mundo/{w["slug"]}">{picture(w["img"], "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{esc(w["nome"])}</span></a><p>{esc(w["resumo"])}</p></li>' for w in ws) + '</ul>'
    main += '</div></section>'
    main += ('<section class="section section--rule"><div class="wrap"><h2 class="h2" id="tabela">Lado a lado</h2><div class="table-wrap"><table><caption>A vassoura em cada país</caption><thead><tr><th scope="col">País</th><th scope="col">Como se chama</th><th scope="col">Materiais</th><th scope="col">Cabo</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row"><a href="/mundo/{w["slug"]}">{esc(w["nome"])}</a></th><td data-label="Como se chama">{esc(w["nomes"])}</td><td data-label="Materiais">{esc(w["materiais"])}</td><td data-label="Cabo">{esc(w["cabo"])}</td></tr>' for w in WORLD)
             + '</tbody></table></div><p>Veja também o <a href="/catalogo">catálogo de vassouras</a>, com as vassouras do mundo em fichas, e o guia <a href="/guias/vassoura-de-cabo-curto-ou-longo">cabo curto ou longo</a>.</p></div></section>')
    il = {'@type': 'ItemList', 'name': 'Vassouras pelo mundo', 'numberOfItems': len(WORLD), 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/mundo/{w["slug"]}', 'name': f'A vassoura {PREP[w["slug"]]} {w["nome"]}'} for i, w in enumerate(WORLD)]}
    add('/vassouras-do-mundo', 'Vassouras pelo mundo: como se varre em cada país | vassoura.com.br',
        'As vassouras de 16 países, com fontes: Japão, China, Índia, Coreia, Vietnã, Filipinas, Estados Unidos, México, Reino Unido, Itália, Alemanha, Suécia, Rússia, Nigéria, Marrocos e Brasil. Nomes, fibras, cabo e costumes.',
        main, 'Vassouras pelo mundo', cr, kind='collection', img='templo-japones', extra_ld=[il], video_ld=['templo-japones'] if 'templo-japones' in VIDS else [])
