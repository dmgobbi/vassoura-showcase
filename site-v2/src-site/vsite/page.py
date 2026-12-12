"""One page in, its files out: `page_html(p, assets)` -> (HTML, OG image path) and `page_md(p)` -> the Markdown twin.

This is the test surface for a single page. The site chrome (header, menu, footer, JSON-LD for the organization) lives
here too, because every page shares it. Site-wide files (sitemap, robots, llms.txt, /dados) are in vsite/site_files.py.
"""
import re, json
import markdownify
from vsite.config import NAV, NAV_MORE, ORG, SITE, TAG, esc
from vsite.media import IMG, VCAPS
from vsite.midia_externa import XV_JS
from vsite.og import og_image
from vsite.ia import ancestors
from vsite import redes

def is_here(path, u):
    if path == u or path.startswith(u + '/'): return True
    try: return u in ancestors(path)
    except SystemExit: return False      # pages outside the IA (the 404)
def link(n, u, path):
    cur = ' aria-current="page"' if is_here(path, u) else ''
    return f'<a href="{u}"{cur}>{n}</a>'
def more(label, items, path):
    here = any(is_here(path, u) for _, u in items)
    klass = 'mast__more is-here' if here else 'mast__more'
    inner = ''.join(link(n, u, path) for n, u in items)
    return f'<details class="{klass}"><summary>{esc(label)}</summary><div class="mast__drop">{inner}</div></details>'

def nav_html(path):
    links = ''.join(link(n, u, path) for n, u in NAV) + more('Mais', NAV_MORE, path)
    theme = (
        '<button type="button" class="mast__theme" aria-pressed="false" aria-label="Mudar para modo escuro">'
        '<svg class="mast__theme-icon mast__theme-icon--moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
        '<path d="M15.2 3.3a8.4 8.4 0 1 0 5.5 14.8A8.5 8.5 0 0 1 15.2 3.3z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'
        '<svg class="mast__theme-icon mast__theme-icon--sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
        '<circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/>'
        '<path d="M12 3.2v1.8M12 19v1.8M3.2 12h1.8M19 12h1.8M5.6 5.6l1.3 1.3M17.1 17.1l1.3 1.3M5.6 18.4l1.3-1.3M17.1 6.9l1.3-1.3" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
        '</button>'
    )
    btn = ('<button type="button" class="mast__btn" aria-expanded="false" aria-controls="menu-site" aria-label="Abrir o menu">'
           'Menu</button>')
    pane = (
        '<dialog id="menu-site" class="navpane" aria-label="Menu do site">'
        '<div class="navpane__bar"><p class="navpane__brand">vassoura.com.br</p>'
        '<button type="button" class="navpane__close">Fechar</button></div>'
        '<nav aria-label="Seções">'
        + ''.join(link(n, u, path) for n, u in NAV)
        + '<p class="navpane__h">Mais</p>'
        + ''.join(link(n, u, path) for n, u in NAV_MORE)
        + '</nav></dialog>'
    )
    return ('<header class="mast"><a class="wordmark" href="/" aria-label="vassoura.com.br, início">vassoura<span>.com.br</span></a>'
            f'<nav class="mast__nav" aria-label="Principal">{links}</nav>'
            f'<div class="mast__tools">{theme}{btn}</div></header>{pane}')

def foot_html(ilus_note=''):
    """Site footer. Optional illustration disclosure sits with the other fine print, visible at every width."""
    note = f'<p class="foot__small nota-ilus">{ilus_note}</p>' if ilus_note else ''
    return (
        '<footer class="foot"><div class="foot__inner">'
        '<p class="foot__mark">vassoura.com.br</p>'
        '<p class="foot__about">A referência brasileira em vassouras, em português.</p>'
        '<nav aria-label="Rodapé" class="foot__hubs">'
        '<a href="/guias">Guias</a><a href="/catalogo">Catálogo</a><a href="/vassouras-do-mundo">Mundo</a>'
        '<a href="/jogos">Jogos</a><a href="/laboratorio">Laboratório</a><a href="/perguntas">Perguntas</a><a href="/loja">Loja</a>'
        '<a href="/sobre">Sobre</a><a href="/privacidade">Privacidade</a></nav>'
        + redes.foot_links() +
        '<p class="foot__small foot__small--full">A data em cada página muda só quando o conteúdo dela muda. Nenhuma marca paga por avaliação, nota ou posição. Conteúdo sob CC BY 4.0.</p>'
        '<p class="foot__small foot__small--short">Nenhuma marca paga por posição. Conteúdo sob CC BY 4.0.</p>'
        + note +
        '</div></footer>'
    )

VID_JS = ('<script>(()=>{const c=navigator.connection,r=matchMedia("(prefers-reduced-motion: reduce)").matches||!!(c&&(c.saveData||/(^|-)2g$/.test(c.effectiveType||""))),vs=[...document.querySelectorAll("video.lazyvid")];if(!vs.length)return;const load=v=>{if(v.dataset.l)return;v.dataset.l=1;v.querySelectorAll("source[data-src]").forEach(s=>s.src=s.dataset.src);v.load()};'
          'if(r){vs.forEach(v=>{v.controls=true;v.preload="none";v.querySelectorAll("source[data-src]").forEach(s=>s.src=s.dataset.src)});return}'
          'const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){load(v);v.play().catch(()=>{})}else if(v.dataset.l)v.pause()}),{rootMargin:"200px"});'
          'vs.forEach(v=>{if(v.hasAttribute("data-eager")){addEventListener("load",()=>setTimeout(()=>io.observe(v),300))}else io.observe(v)})})()</script>')

ORG_LD = {'@type': 'Organization', '@id': SITE + '/#org', 'name': ORG, 'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': SITE + '/apple-touch-icon.png', 'width': 180, 'height': 180},
          'description': TAG, **({'sameAs': redes.URLS} if redes.URLS else {}), 'publishingPrinciples': SITE + '/sobre#metodo', 'ethicsPolicy': SITE + '/para-marcas', 'knowsAbout': ['vassoura', 'piaçava', 'sorgo-vassoura', 'limpeza doméstica', 'cerdas', 'vassouras do mundo'], 'areaServed': 'BR'}
SITE_LD = {'@type': 'WebSite', '@id': SITE + '/#site', 'name': ORG, 'url': SITE + '/', 'inLanguage': 'pt-BR', 'description': TAG, 'publisher': {'@id': SITE + '/#org'},
           'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE + '/?q={search_term_string}'}, 'query-input': 'required name=search_term_string'}}
def img_url(k): m = IMG[k]; return f'{SITE}/img/{k}-{m["widths"][-1]}.webp'
def video_obj(k, p):
    return {'@type': 'VideoObject', 'name': VCAPS.get(k, k).rstrip('.'), 'description': VCAPS.get(k, k) + ' Vídeo curto do vassoura.com.br.', 'thumbnailUrl': [f'{SITE}/vid/{k}.webp'],
            'contentUrl': f'{SITE}/vid/{k}.mp4', 'uploadDate': '2026-11-28T12:00:00-03:00', 'duration': 'PT5S', 'inLanguage': 'pt-BR', 'isFamilyFriendly': True, 'publisher': {'@id': SITE + '/#org'}}

def canon(p): return SITE + ('/' if p == '/' else p)
def jsonld(p, og):
    g = [ORG_LD, SITE_LD]
    url = canon(p['path'])
    if p['path'] != '/':
        g.append({'@type': 'BreadcrumbList', '@id': url + '#trilha', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': canon(u)} for i, (n, u) in enumerate(p['crumbs'])]})
    wp_type = {'collection': 'CollectionPage', 'faq': 'FAQPage', 'item': 'ItemPage'}.get(p['kind'], 'WebPage')
    wp = {'@type': wp_type, '@id': url + '#pagina', 'url': url, 'name': p['title'], 'description': p['desc'], 'inLanguage': 'pt-BR', 'isPartOf': {'@id': SITE + '/#site'},
          'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + og, 'width': 1200, 'height': 630}, 'dateModified': p['date'], 'datePublished': p['published']}
    if p['path'] != '/': wp['breadcrumb'] = {'@id': url + '#trilha'}
    if p['kind'] == 'faq' and p['faq']:
        wp['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]
    g.append(wp)
    if p['kind'] in ('guide', 'article'):
        g.append({'@type': 'Article', '@id': url + '#artigo', 'headline': p['h1'][:110], 'description': p['desc'], 'image': [SITE + og, img_url(p['img'])], 'datePublished': p['published'], 'dateModified': p['date'],
                  'author': {'@id': SITE + '/#org'}, 'publisher': {'@id': SITE + '/#org'}, 'mainEntityOfPage': {'@id': url + '#pagina'}, 'inLanguage': 'pt-BR', 'about': {'@type': 'Thing', 'name': 'Vassoura', 'sameAs': 'https://pt.wikipedia.org/wiki/Vassoura'}})
    if p['faq'] and p['kind'] != 'faq':
        g.append({'@type': 'FAQPage', '@id': url + '#perguntas', 'inLanguage': 'pt-BR', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]})
    g += p['extra_ld']
    g += [video_obj(k, p) for k in p['video_ld']]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')


THEME_BOOT = """<script>(function(){var t=null;try{t=localStorage.getItem("vassoura.tema")}catch(e){}if(t!=="light"&&t!=="dark")return;document.documentElement.setAttribute("data-theme",t);var c=t==="dark"?"#16140f":"#f6f4ef",m=document.querySelectorAll('meta[name="theme-color"]');if(m[0]){m[0].content=c;m[0].removeAttribute("media")}for(var i=1;i<m.length;i++)m[i].parentNode.removeChild(m[i])})();</script>"""

LABELS = {'guide': 'Guia', 'item': 'Catálogo', 'collection': 'Coleção', 'article': 'Referência', 'faq': 'Perguntas', 'page': 'vassoura.com.br', 'home': 'vassoura.com.br'}
def page_html(p, assets):
    """The full HTML of page `p` and its OG image path. `assets` comes from render.write_assets()."""
    slug = 'home' if p['path'] == '/' else p['path'].strip('/').replace('/', '--')
    og = og_image(slug, p['h1'].rstrip('.'), p['img'], LABELS[p['kind']])
    url = canon(p['path']); t = esc(p['title']); d = esc(p['desc'])
    mdp = '/index.md' if p['path'] == '/' else p['path'] + '.md'
    head = (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{t}</title>'
            f'<meta name="description" content="{d}"><link rel="canonical" href="{url}"><meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"><meta name="color-scheme" content="light dark"><meta name="theme-color" content="#f6f4ef" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#16140f" media="(prefers-color-scheme: dark)">'
            + THEME_BOOT +
            f'<meta property="og:type" content="{"article" if p["kind"] in ("guide","article") else "website"}"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="vassoura.com.br">'
            f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}{og}"><meta property="og:image:type" content="image/jpeg">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(p["h1"])}">'
            + (f'<meta property="article:modified_time" content="{p["date"]}T12:00:00-03:00"><meta property="article:published_time" content="{p["published"]}T12:00:00-03:00">' if p['kind'] in ('guide', 'article') else '') +
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{SITE}{og}"><meta name="twitter:image:alt" content="{esc(p["h1"])}">'
            f'<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
            + (f'<link rel="alternate" type="text/markdown" href="{mdp}" title="Esta página em Markdown">' if p.get('md', True) else '') + f'<link rel="sitemap" type="application/xml" href="/sitemap.xml">{redes.head_links()}<link rel="alternate" type="text/plain" href="/llms.txt" title="Resumo do site para assistentes">'
            f'<link rel="preload" href="/assets/unbounded-latin-wght-normal.D5afBTBx.woff2" as="font" type="font/woff2" crossorigin>'
            f'<script type="application/ld+json">{jsonld(p, og)}</script><link rel="stylesheet" href="{assets.css}"></head>')
    body = f'<body><a class="skip" href="#conteudo">Pular para o conteúdo</a>{nav_html(p["path"])}<main id="conteudo">{p["main"]}</main>{foot_html(p.get("ilus_note", ""))}{p["scripts"]}{assets.chao}{assets.viva}{assets.chrome}{assets.graf if 'class="chart' in p['main'] else ''}{assets.busca if p['path']=='/' else ''}{assets.inter if 'data-inter=' in p['main'] else ''}{VID_JS if "lazyvid" in p["main"] else ""}{XV_JS if 'class="xv"' in p["main"] else ""}</body></html>'
    return head + body, og

def page_md(p):
    """The Markdown twin of page `p` (/<path>.md, also in llms-full.txt)."""
    h = p['main']
    h = re.sub(r'<nav class="(crumbs|toc)".*?</nav>', '', h, flags=re.S)
    h = re.sub(r'<(script|form|style)\b.*?</\1>', '', h, flags=re.S)
    h = re.sub(r'<div class="cfilter".*?</div>', '', h, flags=re.S)
    h = re.sub(r'<figure class="label.*?</figure>', '', h, flags=re.S)
    h = re.sub(r'<video\b.*?</video>', '', h, flags=re.S)
    h = re.sub(r'<picture>.*?<img src="([^"]+)"[^>]*alt="([^"]*)"[^>]*></picture>', lambda m: f'<img src="{SITE}{m.group(1)}" alt="{m.group(2)}">', h, flags=re.S)
    h = re.sub(r'<picture class="[^"]*">.*?<img src="([^"]+)"[^>]*alt="([^"]*)"[^>]*></picture>', lambda m: (f'<img src="{SITE}{m.group(1)}" alt="{m.group(2)}">' if m.group(2) else ''), h, flags=re.S)
    h = re.sub(r'<p class="phead__meta">.*?</p>', '', h, flags=re.S)
    h = re.sub(r'<svg\b.*?</svg>', '', h, flags=re.S); h = re.sub(r'(<audio\b[^>]*>).*?(</audio>)', r'\1\2', h, flags=re.S)
    md = markdownify.markdownify(h, heading_style='ATX', bullets='-', strip=['span', 'svg'])
    md = re.sub(r'\]\((/[^)]*)\)', lambda m: f']({SITE}{m.group(1)})', md)
    md = re.sub(r'\n{3,}', '\n\n', md).strip()
    head = f'# {p["h1"]}\n\n> {p["desc"]}\n\nURL: {canon(p["path"])}  \nAtualizado em: {p["date"]}  \nFonte: vassoura.com.br, a referência brasileira em vassouras. Licença CC BY 4.0.\n\n'
    md = re.sub(r'^# .*\n', '', md, count=1) if md.startswith('# ') else md
    note = (p.get('ilus_note') or '').strip()
    if note:
        md = md.rstrip() + '\n\n' + note
    return head + md + '\n'
