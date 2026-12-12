"""Home page (re-skinned original index) + final link remaps."""
import re
from vsite.config import ORIG, TAG, TODAY, esc
from vsite.content import CATALOG, MUNDO_ANCHORS, N_IDI, WORLD
from vsite.media import IMG, VIDS, figure, picture, video
from vsite.components import cat_card, extract_faq, fix_links
from vsite.model import add, PAGES
from vsite.legacy_patches import GLOBAL_PATCH
from vsite.search import inject_index


def build():
    s = open(f'{ORIG}/index.html', encoding='utf-8').read()
    i = s.find('<main id="conteudo">') + 20; j = s.find('</main>'); h = fix_links(s[i:j])
    for a, b in GLOBAL_PATCH: h = re.sub(a, b, h)
    # search index: titles, body, games, songs, zoom, videos; matching is in static/js/busca.js
    h = inject_index(h, PAGES)
    # cinematic hero (design v3, docs/adr/0007): an art-directed full-bleed picture behind the copy on wide screens,
    # a band above the copy on portrait screens (extra.css, "phone hero"); decorative, so alt="". The illustration note lives once at the end of the page.
    def _bg():
        if 'hero-cine' not in IMG: return ''
        # phones use the same landscape picture, cropped by CSS into a band above the copy (the broom stays whole)
        d = IMG['hero-cine']
        ss = lambda k, mm, ext: ', '.join(f'/img/{k}-{w}.{ext} {w}w' for w in mm['widths'])
        return ('<picture class="hero__bg">'
                f'<source type="image/avif" srcset="{ss("hero-cine", d, "avif")}" sizes="100vw">'
                f'<source type="image/webp" srcset="{ss("hero-cine", d, "webp")}" sizes="100vw">'
                f'<img src="/img/hero-cine-{d["widths"][-1]}.webp" width="{d["w"]}" height="{d["h"]}" alt="" fetchpriority="high" decoding="async"></picture>')
    hero_media = _bg() if 'hero-cine' in IMG else (f'<div class="hero__media">{video("hero", "Vassoura em pé sobre fundo amarelo.", eager=True) if "hero" in VIDS else figure("hero", eager=True)}'
                  '<p class="hero__note">Veja todos os tipos no <a href="/catalogo">catálogo de vassouras</a>.</p></div>')
    h = re.sub(r'<div class="hero__label">.*?</section>', hero_media + '</section>', h, count=1, flags=re.S)
    if 'hero-cine' in IMG: h = h.replace('<section class="hero" aria-labelledby="h-hero">', '<section class="hero hero--cine" aria-labelledby="h-hero">', 1)
    ZBAND = ('<section class="zband" aria-labelledby="h-zoom"><div class="wrap zband__in"><div><h2 id="h-zoom" class="zband__t">Do cabo ao quantum</h2>'
             '<p class="zband__p">Uma vassoura de piaçava, aproximada 35 ordens de grandeza, sem cortes. Da cerda à célula, da celulose ao átomo de carbono, do próton ao comprimento de Planck.</p>'
             '<a class="zx__btn" href="/zoom">Explorar o zoom</a></div>'
             '<ol class="zband__steps"><li><span>Vassoura</span><b>1,5 m</b></li><li><span>Cerda de piaçava</span><b>1 mm</b></li><li><span>Microfibrila de celulose</span><b>3 nm</b></li><li><span>Átomo de carbono</span><b>0,15 nm</b></li><li><span>Próton</span><b>0,84 fm</b></li><li><span>Comprimento de Planck</span><b>1,6 × 10⁻³⁵ m</b></li></ol></div></section>')
    h = h.replace(hero_media + '</section>', hero_media + '</section>' + ZBAND, 1)
    assert 'h-zoom' in h
    home_cat = ('<section class="section section--rule" aria-labelledby="h-cat"><div class="wrap"><div class="section__head"><h2 id="h-cat" class="h2">Catálogo de vassouras</h2><p class="section__note">'
                f'{len(CATALOG)} tipos, com cerdas, piso, dureza e cuidados.</p></div><ul class="ccards ccards--4">' + ''.join(cat_card(c) for c in CATALOG[:8]) + '</ul><p><a class="btn" href="/catalogo">Ver o catálogo completo</a></p></div></section>')
    h = h.replace('<section id="perguntas"', home_cat + '<section id="perguntas"', 1)
    h = re.sub(r'<li><h3><a href="/mais-vendidas">Mais vendidas e laboratório</a></h3><p>.*?</p></li>', '<li><h3><a href="/catalogo">Catálogo e método</a></h3><p>O <a href="/catalogo">catálogo</a> com todos os tipos de vassoura e um <a href="/laboratorio">método de teste aberto</a> para comparar qualquer vassoura em casa.</p></li>', h, flags=re.S)
    h = h.replace('Anúncios e patrocínios vão existir, sempre sinalizados e separados do conteúdo.', 'Anúncios e patrocínios são sempre sinalizados e separados do conteúdo.')
    vids_home = [k for k in ('uso-quintal', 'uso-porcelanato', 'fabrica-amarrando', 'uso-pet', 'close-piacava', 'fabrica-piacava-feixes') if k in VIDS][:3]
    if vids_home:
        h = h.replace('<section class="figures"', '<section class="section" aria-labelledby="h-vid"><div class="wrap"><div class="section__head"><h2 id="h-vid" class="h2">Vassoura em ação</h2><p class="section__note">Quintal, porcelanato e fibra natural.</p></div><div class="gallery gallery--video">' + ''.join(video(k) for k in vids_home) + '</div><p><a class="more" href="/galeria">Ver a galeria</a></p></div></section><section class="figures"', 1)
    _SHORT = {'BR':'Vassoura de piaçava','US':'Broom e vassoura achatada','MX':'Escoba de mijo','GB':'Besom','DE':'Besen','IT':'Scopa di saggina','SE':'Kvast','RU':'Vénik e metlá','JP':'Hōki','CN':'Sàozhou','KR':'Bitjaru','VN':'Chổi đót','PH':'Walis tingting','IN':'Jhaadu','NG':'Igbale','MA':'Vassoura de palma'}
    _codes = ''.join(f'<li><a href="/mundo/{w["slug"]}"><span class="codes__code">{w["code"]}</span><span class="codes__name">{esc(_SHORT[w["code"]])}</span><span class="codes__country">{esc(w["nome"])}</span></a></li>' for w in WORLD)
    h = re.sub(r'<section class="section" aria-labelledby="h-mundo">.*?</section>', '<section class="section" aria-labelledby="h-mundo"><div class="wrap"><div class="section__head"><h2 id="h-mundo" class="h2">Vassouras pelo mundo</h2><p class="section__note">16 países, cada um com as suas fontes.</p></div><ul class="codes">' + _codes + '</ul><p><a class="more" href="/vassouras-do-mundo">Ver todos os países</a></p></div></section>', h, count=1, flags=re.S)
    _hw = ''.join(f'<li class="gcard"><a href="/mundo/{w["slug"]}">{picture(w["img"], "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{esc(w["nome"])}</span></a><p>{esc(w["resumo"])}</p></li>' for w in WORLD if w['slug'] in ('japao','india','china','nigeria'))
    home_world = ('<section class="section" aria-labelledby="h-explora"><div class="wrap"><div class="section__head"><h2 id="h-explora" class="h2">Para explorar</h2><p class="section__note">História, tela, crenças e ciência.</p></div><ul class="gcards">'
      + ''.join(f'<li class="gcard"><a href="{u}">{picture(im, "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{t}</span></a><p>{d}</p></li>' for u, im, t, d in [
        ('/historia-da-vassoura', 'museu-vassoura-antiga', 'História da vassoura', 'Da tumba egípcia de c. 1980 a.C. à vassoura de nylon.'),
        ('/vassouras-no-cinema', 'cinema-generico', 'Vassouras no cinema e na TV', 'De Méliès em 1906 ao Castelo Rá-Tim-Bum e a Harry Potter.'),
        ('/supersticoes-com-vassoura', 'vassoura-sal-porta', 'Superstições com vassoura', 'A vassoura atrás da porta no Brasil, na América Latina e no Japão.'),
        ('/laboratorio', 'lab-microscopio', 'Laboratório da vassoura', 'Poeira, pontas de cerda e flexão, vistas de perto.')]) + '</ul>'
      + '<div class="gallery gallery--video">' + ''.join(video(k) for k in ('lab-luz-poeira', 'macro-nylon-pontas', 'edo-hoki-loja') if k in VIDS) + '</div></div></section>')
    h = h.replace('<section class="section section--ink" aria-labelledby="h-marcas">', home_world + '<section class="section section--ink" aria-labelledby="h-marcas">', 1)
    home_cur = ('<section class="section section--rule" aria-labelledby="h-cur"><div class="wrap"><div class="section__head"><h2 id="h-cur" class="h2">Curiosidades de vassoura</h2><p class="section__note">Ciência, recordes, números e um aviso: não coma vassoura.</p></div><ul class="gcards">'
      + ''.join(f'<li class="gcard"><a href="{u}">{picture(im, "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{t}</span></a><p>{d}</p></li>' for u, im, t, d in [
        ('/do-big-bang-a-vassoura', 'bb-vassoura-estrelas', 'Do Big Bang à vassoura', 'O carbono das estrelas que virou cerda, numa história em rolagem.'),
        ('/quantas-calorias-tem-uma-vassoura', 'cal-prato', 'Quantas calorias tem uma vassoura?', 'Cerca de 416 kcal por 100 g no laboratório, quase zero no corpo.'),
        ('/quem-varre-a-grande-muralha', 'muralha-varrendo', 'Quem varre a Grande Muralha?', 'Em Badaling, uma vassoura dura dez e poucos dias.'),
        ('/recordes-de-vassoura', 'rec-vassoura-gigante', 'Recordes de vassoura', 'A maior vassoura do mundo tem 32,65 metros.'),
        ('/mapa-das-vassouras', 'mapa-globo', 'Mapa das vassouras', 'Toque num país e veja como se varre lá.'),
        ('/vassoura-passo-a-passo', 'fab-montagem', 'Passo a passo animado', 'A vassoura se montando enquanto você rola a página.'),
        ('/quantas-vassouras-existem', 'fab-estoque', 'Quantas vassouras existem?', 'Ninguém contou. O que dá para contar, com fontes.'),
        ('/vassoura-em-outros-idiomas', 'cn-plastico', f'A vassoura em {N_IDI} idiomas', 'De besem a zulu, com a pergunta: tem vassoura em todo país?')] if im in IMG) + '</ul>'
      + '<div class="gallery gallery--video">' + ''.join(video(k) for k in ('bb-supernova', 'muralha-varrendo', 'br-neon') if k in VIDS) + '</div></div></section>')
    h = h.replace('<section class="section" aria-labelledby="h-explora">', home_cur + '<section class="section" aria-labelledby="h-explora">', 1)

    h = h.replace('<section class="section section--ink" aria-labelledby="h-marcas">', '<section class="section section--rule" aria-labelledby="h-cult"><div class="wrap split-media"><div><h2 id="h-cult" class="h2">A vassoura na cultura</h2><p>Do frevo Vassourinhas, hino do Carnaval do Recife, à vassourinha de Jânio Quadros em 1960, passando pela bruxa do manuscrito de 1451 e pela vassoura atrás da porta.</p><a class="btn" href="/vassoura-na-cultura">Ler a história</a></div>' + figure('atras-da-porta', sizes='(min-width: 900px) 480px, 100vw') + '</div></section><section class="section section--ink" aria-labelledby="h-marcas">', 1)
    # ---- song after the zoom band (no top rule: it sits right after the dark zband)
    from vsite.audio import player
    from content.audio import MUSICAS
    home_song = ('<section class="section" aria-labelledby="h-musica"><div class="wrap home-song"><div><h2 id="h-musica" class="h2">A música do site</h2>'
                 '<p>Começa assim: «Vassoura ponto com ponto bê erre». A canção vassoura.com.br tem refrão para cantar varrendo, e ainda vem acompanhada de um frevo, um forró, um lo-fi e de oito monólogos da própria vassoura.</p>'
                 '<p><a class="btn" href="/musicas-sobre-vassouras">Músicas sobre vassouras</a> <a class="more" href="/voz-da-vassoura">Ouça a voz da vassoura</a></p></div>'
                 + player(MUSICAS[0]).replace('class="audio"', 'class="audio audio--hero"', 1) + '</div></section>')
    h = h.replace('<section class="section section--rule" aria-labelledby="h-cat">', home_song + '<section class="section section--rule" aria-labelledby="h-cat">', 1)
    assert 'h-musica' in h
    from vsite import redes
    h = h + redes.home_block()
    PAGES.insert(0, dict(path='/', title='vassoura.com.br: a referência brasileira em vassouras', desc=TAG, main=h, h1='A referência brasileira em vassouras.', crumbs=[('Início', '/')], kind='home', img='hero',
                         faq=extract_faq(h), date=TODAY, published='2026-11-24', extra_ld=[], scripts='', md=True, video_ld=['hero'] if 'hero' in VIDS else []))

    for _p in PAGES:
        for _a, _u in MUNDO_ANCHORS.items(): _p['main'] = _p['main'].replace('/vassouras-do-mundo' + _a + '"', _u + '"')
