"""Curation: raw content modules in, the final site data out.

    from vsite.curation import site_data
    d = site_data()          # SiteData: catalog, world, pages, guides, faq, ...

`site_data()` is pure. It copies what it reads from `content/` and returns new objects, so the content modules stay
exactly as written and importing them in any order gives the same result. Media availability (`has_image`,
`has_video`) is passed in, which is what makes it testable without the media tree (tests/test_curation.py).
The build calls it once, through `vsite.content` (the facade every section imports from).

What curation does, in order:
1. catalog = content.catalogo + content.catalogo_mundo; '#t-XX' world anchors become /mundo/<pais> links;
   newer round-4 photos replace a catalog image when the photo exists.
2. guides = content.guias + content.guias_mais.
3. pages = content.paginas + content.paginas_cultura (P3); /laboratorio gets the science intro and its own head.
4. world = content.mundo with round-4 photos; the photo it replaces moves into the article; extra figures and
   short videos per country.
5. /historia-da-vassoura gets the timeline additions from content.linha_do_tempo.
6. faq = content.faq + content.faq_curiosidades.
"""
import copy, dataclasses, os

MUNDO_ANCHORS = {'#t-JP': '/mundo/japao', '#t-PH': '/mundo/filipinas', '#t-VN': '/mundo/vietna', '#t-CN': '/mundo/china',
                 '#t-IT': '/mundo/italia', '#t-US': '/mundo/estados-unidos', '#t-BR': '/mundo/brasil'}
# catalog slug -> round-4 photo key
CAT_R4 = {'walis-tingting': 'cat2-walis-tingting', 'walis-tambo': 'cat2-walis-tambo', 'edo-hoki': 'cat2-edo-hoki', 'choi-dot': 'cat2-choi-dot',
          'scopa-di-saggina': 'cat2-scopa', 'besom': 'cat2-besom', 'vassoura-das-pradarias': 'cat2-pradarias', 'vassoura-shaker': 'cat2-shaker',
          'escoba-de-raiz': 'cat2-escoba-raiz', 'shuro-hoki': 'cat2-shuro-hoki', 'take-boki': 'cat2-take-boki', 'vassoura-de-bambu': 'cat2-bambu-cn',
          'bitjaru': 'cat2-bitjaru', 'phool-jhaadu': 'cat2-phool-jhaadu', 'igbale': 'cat2-igbale', 'vassoura-de-palma': 'cat2-palma-ma',
          'venik': 'cat2-venik', 'vassoura-de-galhos': 'cat2-galhos'}
# world slug -> (round-4 photo key, caption)
WORLD_R4 = {'brasil': ('br-neon', 'Vassouras de plástico de cerdas coloridas na porta de uma loja de bairro.'),
            'china': ('cn-plastico', 'Vassouras e pás de plástico coloridas numa loja de rua chinesa.'),
            'russia': ('ru-banya', 'Vénik de bétula com folhas sobre o banco de madeira de uma banya.'),
            'suecia': ('se-kvast', 'Vassoura de galhos de bétula e escova de crina num piso claro.'),
            'alemanha': ('de-besen', 'Vassoura de galhos pendurada na porta de uma casa de vinho alemã.'),
            'italia': ('it-saggina', 'Vassouras de sorgo encostadas num muro de pedra numa vila italiana.'),
            'filipinas': ('ph-tingting', 'Walis tingting varrendo folhas numa rua de bairro filipino ao amanhecer.'),
            'india': ('in-jhaadu', 'Jhaadu de capim e vassoura de nervura de coqueiro lado a lado num piso de pedra.'),
            'marrocos': ('ma-doum', 'Vassouras de palmeira doum e cestos numa banca de mercado em Marraquexe.')}
# world slug -> extra figure appended to the article: (photo key, caption)
WORLD_EXTRA_FIGS = {'vietna': ('vn-long-ga', 'Espanadores de penas coloridas e vassouras de capim numa loja vietnamita.'),
                    'china': ('cat2-bambu-cn', 'Vassoura de galhos de bambu ao lado de um carrinho de lixo numa avenida chinesa ao amanhecer.'),
                    'japao': ('cat2-shuro-hoki', 'Vassouras de fibra de palmeira shuro sobre um tatame.')}
# world slug -> short video appended to the article: (video key, caption)
WORLD_VIDS = {'brasil': ('br-neon', 'Vassouras de cerdas neon balançando na porta de uma loja de bairro.'),
              'filipinas': ('ph-tingting', 'Walis tingting varrendo folhas numa rua ao amanhecer.'),
              'russia': ('ru-banya', 'Vapor subindo em volta de um vénik de bétula numa banya.')}
LAB = dict(h1='Laboratório da vassoura', crumb='Laboratório',
           title='Laboratório da vassoura: a ciência das cerdas, da poeira e o método de teste',
           desc='A ciência da vassoura em imagens de perto: por que a vassoura levanta poeira, cerdas de ponta aberta e inteira, flexão, fibras naturais e sintéticas, a alavanca do cabo e o método aberto de teste com a etiqueta de A a G, ainda sem resultados publicados.',
           lead='Por que uma vassoura levanta poeira e outra não, o que muda na ponta da cerda e como analisaríamos uma vassoura. O método é aberto e ainda não tem resultados publicados.')


@dataclasses.dataclass
class SiteData:
    catalog: list        # every broom type (Brazil + world), final images and /mundo links
    groups: list         # catalog groups
    world: list          # /mundo/<pais> entries, final images, figures and videos
    regions: list
    guides: dict         # slug -> guide spec (content.guias + content.guias_mais)
    guide_order: list
    pages: dict          # slug -> page spec (content.paginas + P3)
    p3: dict             # the round-3 culture pages, with the timeline additions
    p4: dict             # the round-4 curiosity pages
    n_idi: int           # how many languages /vassoura-em-outros-idiomas covers
    faq: list            # (question, answer) pairs for /perguntas
    caps: dict           # extra image captions
    vcaps: dict          # extra video captions


def raw_content():
    """The content modules, as written (deep-copied so curation can never change them)."""
    from content import catalogo, catalogo_mundo, guias, guias_mais, paginas, paginas_cultura, mundo, faq, legendas
    from content import paginas_curiosidades, faq_curiosidades, fontes_curiosidades, linha_do_tempo
    return copy.deepcopy(dict(
        catalog=catalogo.CATALOG, groups=catalogo.GROUPS, catalog_world=catalogo_mundo.EXTRA,
        guides=guias.G, guides_more=guias_mais.G3, guide_order=guias_mais.G3_ORDER,
        pages=paginas.P, p3=paginas_cultura.P3, lab_fontes=paginas_cultura.LAB_FONTES,
        world=mundo.WORLD, regions=mundo.REGIOES, faq=faq.FAQ3, faq_more=faq_curiosidades.FAQ4,
        caps=legendas.CAPS3, vcaps=legendas.VCAPS3, p4=paginas_curiosidades.P4, n_idi=paginas_curiosidades.N_IDI,
        sources=fontes_curiosidades.X4, timeline=linha_do_tempo.ADICOES, timeline_sources=linha_do_tempo.FONTES))


def _media_probes():
    from vsite import lock
    from vsite.config import CI, MEDIA
    from vsite.mediaproc import has_video
    r4 = f'{MEDIA}/r4/raw/'
    has_image = (lambda k: k in lock.get('img')) if CI else (lambda k: os.path.exists(r4 + k + '.webp'))
    return has_image, has_video


def site_data(raw=None, has_image=None, has_video=None) -> SiteData:
    if raw is None: raw = raw_content()
    else: raw = copy.deepcopy(raw)
    if has_image is None or has_video is None:
        hi, hv = _media_probes(); has_image = has_image or hi; has_video = has_video or hv
    caps = raw['caps']

    catalog = raw['catalog'] + raw['catalog_world']
    for c in catalog:
        if c.get('mundo', '').startswith('#'): c['mundo'] = MUNDO_ANCHORS[c['mundo']]
        k = CAT_R4.get(c['slug'])
        if k and has_image(k): c['img'] = k

    guides = dict(raw['guides']); guides.update(raw['guides_more'])

    p3 = raw['p3']; pages = raw['pages']
    lab = pages['laboratorio']
    lab['html'] = p3['_lab_science'] + lab['html']; lab['fontes'] = raw['lab_fontes'] + lab['fontes']
    lab.update(LAB)
    for k, v in p3.items():
        if not k.startswith('_'): pages[k] = v      # same objects: P3 and pages share each page dict

    for w in raw['world']:
        n = WORLD_R4.get(w['slug'])
        if n and has_image(n[0]):
            old = w['img']; w['img'] = n[0]
            # keep the replaced photo inside the article so nothing is lost
            if '{{fig:' + old + '|' not in w['html']:
                w['html'] = w['html'].replace('</p>', '</p>\n{{fig:' + old + '|' + (caps.get(old) or '') + '}}', 1)
        e = WORLD_EXTRA_FIGS.get(w['slug'])
        if e and has_image(e[0]): w['html'] += '\n{{fig:' + e[0] + '|' + e[1] + '}}'
    for w in raw['world']:
        v = WORLD_VIDS.get(w['slug'])
        if v and has_video(v[0]): w['html'] += '\n{{vid:' + v[0] + '|' + v[1] + '}}'

    # timeline: each addition goes right after the <li> that contains its marker
    hist = p3['historia-da-vassoura']; h = hist['html']
    for marker, items in raw['timeline']:
        i = h.find(marker); j = h.find('</li>', i) + 5
        h = h[:j] + ''.join(f'\n<li class="r4"><b>{y}</b> {t}</li>' for y, t in items) + h[j:]
    hist['html'] = h
    hist['fontes'] = hist['fontes'] + [raw['sources'][k] for k in raw['timeline_sources']]

    return SiteData(catalog=catalog, groups=raw['groups'], world=raw['world'], regions=raw['regions'], guides=guides,
                    guide_order=raw['guide_order'], pages=pages, p3=p3, p4=raw['p4'], n_idi=raw['n_idi'],
                    faq=raw['faq'] + raw['faq_more'], caps=caps, vcaps=raw['vcaps'])
