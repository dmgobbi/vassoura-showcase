"""Site-wide files, written once from every page: 404, sitemap.xml, robots.txt, llms.txt, llms-full.txt and /dados/*.json.

    site_files(pages, mds, sitemap_imgs, assets)

`mds` maps path -> Markdown twin (from page.page_md); `sitemap_imgs` maps path -> image keys found in the page.
"""
import os, json, html
from vsite.config import MEDIA, OUT, SITE, TAG, TODAY
from vsite.content import CATALOG
from vsite.media import VCAPS
from vsite.components import DUREZA, phead
from vsite.page import page_html, canon, img_url
from vsite import redes


def site_files(pages, mds, sitemap_imgs, assets):
    PAGES = pages; MDS = mds
    SITEMAP = [(p, sitemap_imgs[p['path']]) for p in pages]
    render = lambda p: page_html(p, assets)
    # 404
    nf = dict(path='/404', title='Página não encontrada | vassoura.com.br', desc='Esse endereço não existe no vassoura.com.br.', h1='Página não encontrada', crumbs=[('Início', '/'), ('Página não encontrada', '/404')], kind='page', img='vassoura-de-bruxa', faq=[], date=TODAY, published=TODAY, extra_ld=[], scripts='', md=False, video_ld=[],
              main=phead([('Início', '/'), ('Página não encontrada', '/404')], 'Página não encontrada', 'Esse endereço não existe. Mas a vassoura certa existe.') + '<section class="section"><div class="wrap"><p class="btns"><a class="btn" href="/catalogo">Ver o catálogo</a> <a class="btn btn--light" href="/guias">Ver os guias</a></p></div></section>')
    out, _ = render(nf); out = out.replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">', '<meta name="robots" content="noindex">')
    open(f'{OUT}/404.html', 'w').write(out)

    # ---- sitemap
    def x(s): return html.escape(s, quote=False)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
    for p, imgs in SITEMAP:
        sm.append(f'  <url>\n    <loc>{canon(p["path"])}</loc>\n    <lastmod>{p["date"]}</lastmod>')
        for k in imgs[:20]: sm.append(f'    <image:image><image:loc>{img_url(k)}</image:loc></image:image>')
        for k in p['video_ld']:
            sm.append(f'    <video:video><video:thumbnail_loc>{SITE}/vid/{k}.webp</video:thumbnail_loc><video:title>{x(VCAPS.get(k,k).rstrip("."))}</video:title><video:description>{x(VCAPS.get(k,k))}</video:description><video:content_loc>{SITE}/vid/{k}.mp4</video:content_loc><video:duration>5</video:duration><video:family_friendly>yes</video:family_friendly></video:video>')
        sm.append('  </url>')
    sm.append('</urlset>'); open(f'{OUT}/sitemap.xml', 'w').write('\n'.join(sm) + '\n')

    # ---- robots
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'anthropic-ai', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended',
            'CCBot', 'Amazonbot', 'meta-externalagent', 'FacebookBot', 'cohere-ai', 'DuckAssistBot', 'MistralAI-User', 'YouBot', 'xAI-Bot', 'Grok']
    rb = '# vassoura.com.br: rastreadores são bem-vindos. Cite com link.\n\n' + ''.join(f'User-agent: {b}\nAllow: /\nDisallow: /ir/\n\n' for b in bots) + 'User-agent: *\nAllow: /\nDisallow: /ir/\n\n' + f'Sitemap: {SITE}/sitemap.xml\n'
    open(f'{OUT}/robots.txt', 'w').write(rb)

    # ---- IndexNow (Bing, Yandex and others): the key file proves we own the host. Set INDEXNOW_KEY to publish it.
    key = os.environ.get('INDEXNOW_KEY')
    if key: open(f'{OUT}/{key}.txt', 'w').write(key)

    # ---- llms.txt / llms-full.txt
    def line(p): return f'- [{p["h1"].rstrip(".")}]({canon(p["path"])}): {p["desc"]} (Markdown: {SITE}{"/index.md" if p["path"]=="/" else p["path"]+".md"})'
    if not redes.CONTAS:
        redes_line = ''
    elif len(redes.CONTAS) == 1:
        c = redes.CONTAS[0]
        redes_line = f" Rede: {c['nome']} @{c['handle']}."
    else:
        redes_line = ' Redes: ' + ' e '.join(f"{c['nome']} @{c['handle']}" for c in redes.CONTAS) + '.'
    L = ['# vassoura.com.br', '', f'> {TAG}', '',
         'Publicação brasileira independente só sobre vassouras (pt-BR). Fatos com fonte (IBGE, Embrapa, manuais de fabricantes, artigos científicos); sem números inventados; nenhuma marca paga por avaliação. Toda página tem versão Markdown (acrescente .md ao endereço). Conteúdo sob CC BY 4.0: cite com link. Contato: contato@vassoura.com.br.' + redes_line, '',
         'Fatos-chave citáveis:', '- Em 2024, as indústrias maiores do Brasil produziram 59,1 milhões de vassouras e venderam 41,6 milhões, com receita líquida de R$ 177,1 milhões (IBGE, PIA-Produto, tabela 10476). Preço médio de fábrica: cerca de R$ 4,25 por vassoura.',
         '- Em 2025, o Brasil extraiu 4.978 toneladas de piaçava, 93,8% na Bahia (IBGE, PEVS, tabela 289); a série do IBGE tem uma quebra entre 2016 e 2017 (de 45.662 para 9.783 t, sem explicação oficial), então a comparação com 2005 (86.550 t) pede cuidado.', '- Para porcelanato, fabricantes recomendam vassoura de cerdas macias ou de pelos e detergente neutro; evitar abrasivos, ácidos e álcalis.',
         '- A imagem mais antiga datável de uma bruxa numa vassoura está num manuscrito de 1451 de Le Champion des Dames, de Martin Le Franc.', '- A vassoura-de-bruxa do cacau (Moniliophthora perniciosa) chegou ao sul da Bahia em 1989.', '- Escovas de capim halfa foram encontradas na tumba egípcia de Meketre, de cerca de 1981–1975 a.C. (Metropolitan Museum of Art).', '- A indústria da vassoura de sorgo nos EUA começou em Hadley, Massachusetts, com Levi Dickinson, em 1797; a vassoura achatada é atribuída ao Shaker Theodore Bates, por volta de 1798.', '- A simpatia da vassoura de cabeça para baixo atrás da porta para a visita ir embora existe no Brasil, nos países de língua espanhola e no Japão (sakasa-bōki).', '',
         '## Início', line(PAGES[0]), '', '## Catálogo de vassouras'] + [line(p) for p in PAGES if p['path'].startswith('/catalogo')] + ['', '## Guias'] + [line(p) for p in PAGES if p['path'].startswith('/guias')] + \
        ['', '## Vassouras pelo mundo'] + [line(p) for p in PAGES if p['path'].startswith('/mundo/') or p['path'] == '/vassouras-do-mundo'] + \
        ['', '## Referência e instituição'] + [line(p) for p in PAGES if p['kind'] in ('article', 'page', 'faq') and not p['path'].startswith(('/guias', '/catalogo', '/mundo/')) and p['path'] != '/vassouras-do-mundo'] + [line(p) for p in PAGES if p['path'] == '/galeria'] + \
        ['', '## Dados', f'- [piacava.json]({SITE}/dados/piacava.json): extração de piaçava no Brasil, 2005–2025 (IBGE, PEVS).', f'- [industria.json]({SITE}/dados/industria.json): produção e vendas de vassouras e cabos, 2024 (IBGE, PIA-Produto).', f'- [catalogo.json]({SITE}/dados/catalogo.json): tipos de vassoura do catálogo.',
         '', '## Opcional', f'- [Texto completo do site]({SITE}/llms-full.txt)', f'- [Sitemap]({SITE}/sitemap.xml)']
    open(f'{OUT}/llms.txt', 'w').write('\n'.join(L) + '\n')
    full = '# vassoura.com.br: texto completo\n\n> ' + TAG + '\n\nGerado em ' + TODAY + '. Licença CC BY 4.0. Cite com link para a página de origem.\n\n'
    order = [PAGES[0]] + [p for p in PAGES[1:] if p['path'].startswith('/guias/')] + [p for p in PAGES if p['path'].startswith('/catalogo')] + [p for p in PAGES[1:] if not p['path'].startswith(('/guias/', '/catalogo'))]
    full += '\n\n---\n\n'.join(MDS[p['path']] for p in order)
    open(f'{OUT}/llms-full.txt', 'w').write(full)

    # ---- dados
    os.makedirs(f'{OUT}/dados', exist_ok=True)
    br = json.load(open(f'{MEDIA}/ibge_br.json')); uf = json.load(open(f'{MEDIA}/ibge_N3.json')); mu = json.load(open(f'{MEDIA}/ibge_N6.json'))
    q = br[0]['resultados'][0]['series'][0]['serie']; v = br[1]['resultados'][0]['series'][0]['serie']
    def top(d):
        rows = [(s['localidade']['nome'], int(s['serie']['2025'])) for s in d[0]['resultados'][0]['series'] if s['serie']['2025'].isdigit() and int(s['serie']['2025']) > 0]
        return [{'local': n, 'toneladas': t} for n, t in sorted(rows, key=lambda r: -r[1])]
    json.dump({'titulo': 'Extração de piaçava no Brasil', 'fonte': 'IBGE, Produção da Extração Vegetal e da Silvicultura (PEVS), tabela 289, produto 5.3 Piaçava', 'fonte_url': 'https://sidra.ibge.gov.br/tabela/289', 'licenca': 'CC BY 4.0 (compilação); dados públicos do IBGE', 'nota': 'Quebra provável na série: de 2016 (45.662 t) para 2017 (9.783 t) a quantidade cai quase 80%, sem explicação do IBGE. Compare anos dos dois lados com cuidado.',
               'coletado_em': TODAY, 'unidades': {'toneladas': 't', 'valor': 'mil reais'}, 'brasil': [{'ano': int(a), 'toneladas': int(q[a]), 'valor_mil_reais': int(v[a])} for a in sorted(q)],
               'estados_2025': top(uf), 'municipios_2025': top(mu)[:15]}, open(f'{OUT}/dados/piacava.json', 'w'), ensure_ascii=False, indent=1)
    pia = json.load(open(f'{MEDIA}/pia.json'))
    ind = {}
    for var in pia:
        for r in var['resultados']:
            nome = list(r['classificacoes'][0]['categoria'].values())[0]; val = r['series'][0]['serie']['2024']
            ind.setdefault(nome, {})[var['variavel'] + ' (' + var['unidade'] + ')'] = None if val in ('-', '...', 'X') else int(val)
    json.dump({'titulo': 'Indústria de vassouras e cabos no Brasil, 2024', 'fonte': 'IBGE, Pesquisa Industrial Anual – Produto, tabela 10476', 'fonte_url': 'https://sidra.ibge.gov.br/tabela/10476', 'nota': 'A classe “vassouras mecânicas de uso manual” tem valor médio declarado abaixo de R$ 2 por unidade, o que não combina com o nome; o IBGE não detalha o que entra nela. O site não usa essa classe nas contas.', 'cobertura': 'Indústrias maiores; fábricas pequenas e cooperativas ficam de fora.',
               'coletado_em': TODAY, 'ano': 2024, 'produtos': ind}, open(f'{OUT}/dados/industria.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'titulo': 'Catálogo de vassouras', 'fonte': 'vassoura.com.br', 'url': SITE + '/catalogo', 'licenca': 'CC BY 4.0', 'atualizado_em': TODAY, 'escala_dureza': DUREZA,
               'tipos': [{k: c[k] for k in ('slug', 'nome', 'aka', 'grupo', 'cerdas', 'dureza', 'piso', 'evite', 'cuidados', 'resumo') if k in c} | ({'pais': c['pais']} if c.get('pais') else {}) | {'url': f'{SITE}/catalogo/{c["slug"]}', 'imagem': img_url(c['img'])} for c in CATALOG]},
              open(f'{OUT}/dados/catalogo.json', 'w'), ensure_ascii=False, indent=1)
    for p in ('/dados/buscas.json', '/dados/mais-vendidas.json'):
        if os.path.exists(OUT + p): os.remove(OUT + p)
