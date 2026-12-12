"""/videos: os reels do vassoura.com.br (vídeos verticais curtos, com som e legenda). Dados em content/reels.py."""
from vsite.config import esc
from vsite.reels import REELS, REEL_META, mmss, reel_ld

def _card(r):
    m = REEL_META[r['slug']]
    return (f'<article class="reel" id="{r["slug"]}"><div class="reel__vid">'
            f'<video controls playsinline preload="none" poster="{m["poster"]}" width="{m["w"]}" height="{m["h"]}" aria-label="{esc(r["titulo"])}">'
            f'<source src="{m["mp4"]}" type="video/mp4">Seu navegador não toca vídeo. <a href="{m["mp4"]}">Baixe o MP4</a>.</video></div>'
            f'<h2 class="reel__t">{esc(r["titulo"])}</h2><p class="reel__d">{esc(r["texto"])} <span class="reel__dur">{mmss(m["dur"])}</span></p>'
            f'<details class="reel__txt"><summary>Texto do vídeo</summary><p>{esc(r["roteiro"])}</p></details></article>')

_total = sum(REEL_META[r['slug']]['dur'] for r in REELS)

HTML = ('<p>Sete vídeos curtos, em pé, do tamanho da tela do celular. As personagens são vassouras: a Dona Piaçá, a Vassourinha no primeiro dia de serviço, '
        'a piaçava e o nylon no ringue. Todos têm som e legenda na tela, e o texto completo de cada um fica logo abaixo do vídeo.</p>'
        f'<div class="reels">{"".join(_card(r) for r in REELS)}</div>'
        '<h2 id="de-verdade">O que é de verdade nos vídeos</h2>'
        '<p>As vassouras falam, mas os fatos são os do site. A piaçava é a fibra da palmeira <i>Attalea funifera</i>, do sul da Bahia. '
        'As vassourinhas de capim da tumba de Meketre, no Egito, são de cerca de 1981 a 1975 a.C., e a vassoura achatada é dos Shakers, do fim do século XVIII: '
        'a história inteira está na <a href="/historia-da-vassoura">História da vassoura</a>. A celulose é uma corrente de glicoses, e o carbono-12 tem seis prótons e seis nêutrons: '
        'o mergulho completo, com escala e fonte em cada nível, está no <a href="/zoom">zoom da vassoura</a>. Para escolher entre piaçava e nylon, veja o <a href="/guias">guia de cada piso</a>.</p>')

_SCRIPT = ('<script>(()=>{const vs=[...document.querySelectorAll(".reel video")];'
           'vs.forEach(v=>v.addEventListener("play",()=>vs.forEach(o=>{if(o!==v)o.pause()})))})()</script>')

PAGE = dict(path='/videos', crumb='Vídeos', img='des-vassoura-danca', order=32, toc=False, meta='Vídeos', foot='Brincar e ouvir', kind='collection',
            title='Vídeos do vassoura.com.br: sete vídeos curtos e cômicos com vassouras',
            h1='Vídeos',
            desc=f'Sete vídeos curtos com vassouras falantes ({mmss(_total)} no total): o robô aspirador, piaçava contra nylon, a entrevista de emprego, o MOP, o zoom até o átomo e como varrer através das eras.',
            lead='Vassouras com olhos, opinião e muito serviço. Vídeos curtos e cômicos, com som, para ver no celular.',
            html=HTML, scripts=_SCRIPT,
            faq=[('Os vídeos têm som?', 'Têm. Toque no vídeo para tocar com som; a legenda aparece na tela e o texto completo fica abaixo de cada um.'),
                 ('A vassoura fala mesmo?', 'Não. São personagens cômicos do vassoura.com.br; os fatos sobre vassoura estão nos guias e nas páginas de referência.')],
            fontes=[('Wikipédia: Attalea funifera', 'https://pt.wikipedia.org/wiki/Attalea_funifera'),
                    ('The Met: vassourinhas da tumba de Meketre', 'https://www.metmuseum.org/art/collection/search/562010'),
                    ('New York State Museum, The Shakers: The Broom Industry', 'https://exhibitions.nysm.nysed.gov/shakers/industry.html'),
                    ('Wikipédia: Celulose', 'https://pt.wikipedia.org/wiki/Celulose'),
                    ('Wikipédia: Carbono-12', 'https://pt.wikipedia.org/wiki/Carbono-12'),
                    ('Wikipédia: Próton', 'https://pt.wikipedia.org/wiki/Pr%C3%B3ton')],
            extra_ld=[{'@type': 'ItemList', 'name': 'Vídeos do vassoura.com.br', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': reel_ld(r, '/videos')} for i, r in enumerate(REELS)]}])
