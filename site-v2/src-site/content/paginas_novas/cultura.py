"""/cultura: o catálogo da vassoura na cultura (cinema, TV, desenhos, HQ, livros, música, arte, acontecimentos, folclore,
anime, mangá e videogames), com uma página por categoria e um hub com filtros e busca.

Dados: content/cultura/catalogo.json, gerado pela pesquisa (cada item tem fonte que confirma o papel da vassoura).
Imagens e vídeos de terceiros seguem vsite/midia_externa.py (manifesto, créditos, capas clicáveis, remoção a pedido).
Itens que já têm imagem e vídeo em /vassouras-no-cinema não repetem a mídia: levam um link para lá.
"""
import html, json, os, unicodedata
from collections import Counter, OrderedDict
from vsite.charts import bars
esc = lambda s: html.escape(str(s), quote=True)
_D = json.load(open(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'cultura', 'catalogo.json')))
ITENS = _D['itens']
MINI = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'static', 'img', 'cultura-mini')
for _i in ITENS:
    if _i['mini'] and not os.path.exists(os.path.join(MINI, _i['id'] + '.webp')): raise SystemExit(f'cultura: falta static/img/cultura-mini/{_i["id"]}.webp')

CATS = OrderedDict([
    ('famosas', ('Vassouras famosas', 'Vassouras famosas da ficção e da vida real', 'A Nimbus 2000, a vassoura da Bruxa Má, a da Kiki e outras vassouras com nome e história.')),
    ('cinema', ('Cinema', 'Vassouras no cinema', 'Filmes em que a vassoura voa, varre ou dá nome à história.')),
    ('tv', ('TV e séries', 'Vassouras na TV', 'Séries, sitcoms e especiais de TV com vassoura.')),
    ('desenhos', ('Desenhos animados', 'Vassouras nos desenhos animados', 'Curtas e séries animadas com vassoura, de Looney Tunes a Hijitus.')),
    ('anime', ('Anime', 'Vassouras no anime', 'Bruxas, magia e vassouras na animação japonesa.')),
    ('manga', ('Mangá', 'Vassouras no mangá', 'Mangás em que a vassoura voa ou tem papel na história.')),
    ('quadrinhos', ('Quadrinhos e HQs', 'Vassouras nos quadrinhos', 'Tiras, gibis e webcomics com vassoura.')),
    ('livros', ('Livros e teatro', 'Vassouras nos livros', 'Romances, livros infantis, poemas e peças com vassoura.')),
    ('games', ('Videogames', 'Vassouras nos videogames', 'Jogos em que se voa, luta ou varre com vassoura.')),
    ('musica', ('Música', 'Vassouras na música', 'Blues, frevo, musicais, sinfonias e jingles com vassoura.')),
    ('arte', ('Arte', 'Vassouras na arte', 'Pinturas, gravuras, cartazes, fotografias e esculturas com vassoura.')),
    ('folclore', ('Folclore e religião', 'Vassouras no folclore e na religião', 'Bruxas, deuses, orixás, simpatias e crenças com vassoura pelo mundo.')),
    ('acontecimentos', ('Acontecimentos, festas e esporte', 'Vassouras na história, nas festas e no esporte', 'Política, campanhas, festas populares, esportes e fatos reais com vassoura.')),
])
ITENS = [i for i in ITENS if i['cat'] in CATS]
PRESENTES = [c for c in CATS if any(i['cat'] == c for i in ITENS)]
def _norm(s): return ''.join(ch for ch in unicodedata.normalize('NFKD', s.lower()) if not unicodedata.combining(ch))
def _ord(i): return (i['ano'] is None, i['ano'] or 0, _norm(i['titulo']))
def ano(i): return i.get('ano_txt') or (str(i['ano']) if i['ano'] is not None else 'Tradicional')
def anc(i): return f'/cultura/{i["cat"]}#{i["id"]}'
PAISES = Counter(i['pais'] for i in ITENS)
REGIOES = Counter(i['regiao'] for i in ITENS if i['regiao'])

NOTA = ('<p class="small">Imagens e vídeos pertencem aos seus donos e aparecem com crédito e link para a origem; os vídeos tocam no player oficial '
        'só quando você toca na capa. Quer que a gente tire alguma coisa? Escreva para <a href="mailto:contato@vassoura.com.br">contato@vassoura.com.br</a> e removemos.</p>')

def item_html(i):
    meta = ' · '.join(x for x in (ano(i), esc(i['pais']), esc(i['sub'])) if x)
    fs = ' · '.join(f'<a href="{esc(u)}" rel="nofollow noopener">{esc(n)}</a>' for n, u in i['fontes'])
    h = f'<section class="cult" id="{i["id"]}"><h2>{esc(i["titulo"])}</h2><p class="cult__meta">{meta}</p>'
    if i['img']: h += f'{{{{xi:{i["img"]}|{esc(i["titulo"])}}}}}'
    h += f'<p>{esc(i["desc"])}</p>'
    if i['vid']: h += f'{{{{xv:{i["vid"]}}}}}'
    if i['cinema']: h += f'<p class="clist__s">Imagem e vídeo desta entrada: <a href="{i["cinema"]}">Vassouras no cinema, na TV e na animação</a>.</p>'
    if fs: h += f'<p class="clist__s">Fonte: {fs}</p>'
    return h + '</section>'

def card(i):
    lab = CATS[i['cat']][0]
    img = (f'<img src="/img/cultura-mini/{i["id"]}.webp" alt="" width="360" height="270" loading="lazy" decoding="async">' if i['mini'] else
           f'<span class="cucard__ph" aria-hidden="true">{esc(lab[:1])}</span>')
    q = _norm(' '.join([i['titulo'], i['pais'], i['sub'], lab, i['desc'], ano(i)]))
    return (f'<li class="cucard" data-cat="{i["cat"]}" data-pais="{esc(i["pais"])}" data-q="{esc(q)}"><a href="{anc(i)}">{img}'
            f'<span class="cucard__b"><span class="cucard__k">{esc(lab)} · {ano(i)}</span><span class="cucard__t">{esc(i["titulo"])}</span>'
            f'<span class="cucard__p">{esc(i["pais"])}</span></span></a></li>')

JS = ('<script>(()=>{const r=document.querySelector("[data-cult]");if(!r)return;const cs=[...r.querySelectorAll(".cucard")],q=r.querySelector("[data-q]"),'
      'p=r.querySelector("[data-pais]"),n=r.querySelector("[data-n]"),bs=[...r.querySelectorAll("[data-c]")],e=r.querySelector("[data-vazio]");let c="";'
      'const f=s=>s.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();'
      'const go=()=>{const t=f(q.value.trim()).split(/\\s+/).filter(Boolean),pv=p.value;let k=0;for(const x of cs){const ok=(!c||x.dataset.cat===c)&&(!pv||x.dataset.pais===pv)&&t.every(w=>x.dataset.q.includes(w));x.hidden=!ok;if(ok)k++}'
      'n.textContent=k+" de "+cs.length+" entradas";e.hidden=k>0};'
      'bs.forEach(b=>b.addEventListener("click",()=>{c=b.dataset.c;bs.forEach(o=>o.setAttribute("aria-pressed",o===b?"true":"false"));go()}));'
      'q.addEventListener("input",go);p.addEventListener("change",go);'
      'r.querySelector("[data-limpa]").addEventListener("click",()=>{q.value="";p.value="";c="";bs.forEach((o,j)=>o.setAttribute("aria-pressed",j?"false":"true"));go()});'
      'const h=new URLSearchParams(location.search);if(h.get("q")){q.value=h.get("q")}if(h.get("cat")){const b=bs.find(o=>o.dataset.c===h.get("cat"));if(b)b.click()}go()})()</script>')

def hub():
    total = len(ITENS); nv = sum(1 for i in ITENS if i['vid'] or i['cinema']); ni = sum(1 for i in ITENS if i['img'])
    chips = '<button type="button" class="chipbtn" data-c="" aria-pressed="true">Tudo</button>' + ''.join(
        f'<button type="button" class="chipbtn" data-c="{c}" aria-pressed="false">{esc(CATS[c][0])}</button>' for c in PRESENTES)
    opts = '<option value="">Todos os países e culturas</option>' + ''.join(f'<option value="{esc(p)}">{esc(p)} ({n})</option>' for p, n in sorted(PAISES.items(), key=lambda x: _norm(x[0])))
    grid = '<ul class="cucards">' + ''.join(card(i) for i in sorted(ITENS, key=_ord)) + '</ul>'
    cats = '<ul class="list">' + ''.join(f'<li><a href="/cultura/{c}">{esc(CATS[c][0])}</a> ({sum(1 for i in ITENS if i["cat"] == c)})<p>{esc(CATS[c][2])}</p></li>' for c in PRESENTES) + '</ul>'
    return (f'<p>{total} aparições da vassoura na cultura, de {len(PAISES)} países e culturas: {ni} com imagem e {nv} com vídeo. '
            'Cada entrada tem a fonte que confirma o papel da vassoura. Filmes e séries mais famosos, com fotos e trailers, estão também em '
            '<a href="/vassouras-no-cinema">Vassouras no cinema</a>; listas só de texto, em <a href="/listas">Listas</a>.</p>' + NOTA
            + '<div class="cult-busca" data-cult><h2 id="buscar">Buscar no catálogo</h2>'
            '<div class="filtro"><label>Buscar por nome, país ou assunto<input type="search" data-q placeholder="Ex.: Japão, bruxa, frevo, curling" autocomplete="off"></label></div>'
            f'<div class="filtro"><label>País ou cultura<select data-pais>{opts}</select></label></div>'
            f'<div class="piso__chips" role="group" aria-label="Categoria">{chips}</div>'
            '<p class="filtro__n" data-n aria-live="polite"></p>'
            '<div data-vazio hidden><p>Nada com essa combinação. <button type="button" class="btn btn--ghost" data-limpa>Limpar filtros</button></p></div>'
            + grid + '</div>'
            + '<h2 id="categorias">Por categoria</h2>' + cats
            + '<h2 id="numeros">Em números</h2>'
            + bars('Entradas por categoria', [(CATS[c][0], sum(1 for i in ITENS if i['cat'] == c)) for c in PRESENTES], 'o catálogo desta página.', fmt=str, head=('Categoria', 'Entradas'))
            + bars('Entradas por região', sorted(REGIOES.items(), key=lambda x: -x[1]), 'o catálogo desta página.', fmt=str, head=('Região', 'Entradas'))
            + '<h2 id="creditos">Créditos</h2><p>Os créditos de cada imagem estão embaixo dela, na página da categoria. A lista completa de imagens hospedadas, com dono, origem e licença, fica em '
            '<a href="/vassouras-no-cinema#creditos">Créditos das imagens e dos vídeos</a>.</p>')

def item_list(c, its):
    return {'@type': 'ItemList', 'name': CATS[c][1], 'numberOfItems': len(its),
            'itemListElement': [{'@type': 'ListItem', 'position': k + 1, 'name': i['titulo'], 'url': f'https://vassoura.com.br{anc(i)}'} for k, i in enumerate(its)]}

H = ('Catálogo cultural', '/cultura')
PAGES = [dict(path='/cultura', kind='collection', crumb='Catálogo cultural', img='cinema-generico', order=38, foot='Curiosidades', toc=False, meta='Coleção',
              title=f'A vassoura na cultura: catálogo com {len(ITENS)} filmes, séries, desenhos, HQs, músicas, arte e folclore',
              h1='A vassoura na cultura: o catálogo',
              desc=f'Catálogo com {len(ITENS)} aparições da vassoura no cinema, na TV, em desenhos, quadrinhos, livros, música, arte, folclore e na história, com imagens, vídeos e fontes. Busque e filtre por categoria e país.',
              lead='Onde a vassoura aparece no mundo: telas, papel, música, museus, festas, religiões e manchetes. Busque por nome ou filtre por categoria e país.',
              html=hub(), scripts=JS)]
for n, c in enumerate(PRESENTES):
    its = sorted([i for i in ITENS if i['cat'] == c], key=_ord)
    lab, h1, lead = CATS[c]
    outras = '<h2 id="outras">Outras categorias</h2><ul class="list">' + ''.join(f'<li><a href="/cultura/{o}">{esc(CATS[o][0])}</a></li>' for o in PRESENTES if o != c) + '</ul>'
    paises = Counter(i['pais'] for i in its)
    body = (f'<p>{len(its)} entradas de {len(paises)} países e culturas, da mais antiga à mais nova. Todas estão também no <a href="/cultura">catálogo com busca</a>.</p>' + NOTA
            + ''.join(item_html(i) for i in its) + outras)
    PAGES.append(dict(path=f'/cultura/{c}', parent=H, crumb=lab, img='cinema-generico', order=60 + n, toc=True, meta='Catálogo',
                      title=f'{h1}: {len(its)} aparições ' + ('com imagens, vídeos e fontes' if any(i['img'] for i in its) and any(i['vid'] or i['cinema'] for i in its) else 'com fontes'), h1=h1, lead=lead,
                      desc=f'{h1}: {len(its)} entradas com ano, país, o que a vassoura faz, imagem, vídeo e fonte. ' + ', '.join(i['titulo'] for i in its[:4]) + '.',
                      html=body, extra_ld=[item_list(c, its)]))
