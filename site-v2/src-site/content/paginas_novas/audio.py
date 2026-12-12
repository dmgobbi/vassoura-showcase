"""Audio pages: /musicas-sobre-vassouras (research + our tracks) and /voz-da-vassoura (8 monologues)."""
import os, json
from html import escape as _e
from vsite.config import SRC
from vsite.audio import player, audio_ld, mmss, AUDIO
from content.audio import MUSICAS, VOZ

FRAG = os.path.join(SRC, 'content', 'fragmentos')
_txt = open(os.path.join(FRAG, 'musicas-sobre-vassouras.html'), encoding='utf-8').read()
_fontes = [tuple(x) for x in json.load(open(os.path.join(FRAG, 'musicas-sobre-vassouras.fontes.json'), encoding='utf-8'))]

_cat = json.load(open(os.path.join(SRC, 'content', 'cultura', 'catalogo.json'), encoding='utf-8'))
_reais = sorted((i for i in _cat['itens'] if i['cat'] == 'musica'), key=lambda i: (i['ano'] or 9999, i['titulo']))
_catalogo = ('<h2 id="catalogo">Mais músicas e óperas com vassoura</h2>'
             f'<p>Lista cronológica das {len(_reais)} entradas de música do <a href="/cultura/musica">catálogo de vassouras na cultura</a>, todas obras reais, cada uma com a fonte que consultamos. A descrição completa de cada uma está no catálogo. Não usamos letras nem trechos de gravações.</p><ul>'
             + ''.join('<li><strong>' + _e(i['titulo']) + '</strong> (' + _e(i['ano_txt'] or str(i['ano'] or 's.d.')) + ', ' + _e(i['pais']) + '). Fonte: '
                       + ', '.join(f'<a href="{_e(u, quote=True)}" rel="noopener">{_e(l)}</a>' for l, u in i['fontes'][:2]) + '.</li>' for i in _reais)
             + '</ul>')

_nossas = ('<h2 id="as-nossas">As músicas do vassoura.com.br</h2>'
           '<p>Cinco músicas com letra nova em português do Brasil, feitas para este site; não são gravações de artistas. Não são versões de “Vassourinhas”, do jingle de 1960 nem da “Dança da Vassoura”. A letra de cada uma está logo abaixo do player.</p>'
           '<p>A principal é a canção <strong>vassoura.com.br</strong>, uma música inteira, não uma vinheta: as primeiras palavras cantadas são «Vassoura ponto com ponto bê erre», e o domínio volta em todo refrão.</p>'
           + ''.join(f'<h3 id="{t["slug"]}">{t["nome"]}</h3><p>{t["texto"]}</p>' + player(t, open_text=(i == 0)) for i, t in enumerate(MUSICAS)))

_voz = ('<h2 id="personagem">A personagem</h2>'
        '<p>Uma vassoura de piaçava veterana, já de algumas casas, que resmunga e continua no serviço. Não é uma pessoa: é a vassoura, no tom cômico deste site. São oito monólogos curtos, em português do Brasil, com o texto completo de cada um logo abaixo do player.</p>'
        '<p>Spoiler: ela não gosta de ficar atrás da porta, desconfia do robô aspirador e não voa.</p>'
        '<h2 id="monologos">Os monólogos</h2>'
        + ''.join(f'<h3 id="{t["slug"][3:]}">{t["nome"]}</h3><p>{t["texto"]}</p>' + player(t, label='Texto do monólogo') for t in VOZ)
        + '<h2 id="ouvir-mais">Para ouvir e ler mais</h2><ul><li><a href="/musicas-sobre-vassouras">Músicas sobre vassouras</a>, com a canção vassoura.com.br.</li>'
          '<li><a href="/supersticoes-com-vassoura">Superstições com vassoura</a>: as crenças de verdade por trás do sermão.</li>'
          '<li><a href="/guias/como-varrer-a-casa">Como varrer a casa</a>: o conselho dela, com mais detalhe.</li></ul>')

_total_voz = sum(AUDIO[t['slug']]['dur'] for t in VOZ)

PAGES = [
    dict(path='/musicas-sobre-vassouras', crumb='Músicas sobre vassouras', img='bruxa-lua', order=30, foot='Brincar e ouvir',
         title='Músicas sobre vassouras: do frevo Vassourinhas à canção vassoura.com.br', h1='Músicas sobre vassouras',
         desc='A vassoura na música: o frevo Vassourinhas, o jingle de 1960, a Dança da Vassoura, Green Broom, Dukas e cinco músicas do vassoura.com.br para ouvir, com letra.',
         lead='A vassoura entra na música como hino de Carnaval, jingle de campanha, brincadeira de salão e ofício de quem vende vassoura. E aqui, como tema de cinco músicas nossas, para ouvir.',
         html=_txt.replace('{{NOSSAS}}', _nossas).replace('{{CATALOGO}}', _catalogo), fontes=_fontes,
         faq=[('Qual é a música mais famosa sobre vassoura no Brasil?', 'O frevo Vassourinhas, a Marcha nº 1 do Clube Carnavalesco Misto Vassourinhas, de Recife, tocado em todo Carnaval de Pernambuco.'),
              ('Qual era o jingle da vassourinha?', '“Varre, varre, vassourinha”, de Maugeri Neto, da campanha presidencial de Jânio Quadros em 1960.'),
              ('Como começa a música vassoura.com.br?', 'Com as palavras «Vassoura ponto com ponto bê erre». O domínio volta em todo refrão.')],
         extra_ld=[{'@type': 'MusicPlaylist', 'name': 'Músicas do vassoura.com.br', 'numTracks': len(MUSICAS), 'track': [audio_ld(t) for t in MUSICAS]}]),
    dict(path='/voz-da-vassoura', crumb='A voz da vassoura', img='atras-da-porta', order=31, foot='Brincar e ouvir',
         title='A voz da vassoura: oito monólogos de uma vassoura de piaçava', h1='A voz da vassoura',
         desc=f'Se a vassoura falasse: oito monólogos cômicos ({mmss(_total_voz)} no total) sobre ficar atrás da porta, o robô aspirador, a piaçava, superstições e o prego na parede, com o texto de cada um.',
         lead='Se a vassoura falasse, reclamaria do canto atrás da porta, cumprimentaria o robô aspirador com desconfiança e faria um sermão sobre superstição. Oito monólogos curtos de uma vassoura de piaçava com cabo de madeira, que fala de si no masculino, com voz de senhor resmungão.',
         html=_voz, faq=[('A vassoura fala mesmo?', 'Não. É um personagem cômico do vassoura.com.br; os fatos sobre vassoura estão nos guias e nas páginas de referência.')],
         extra_ld=[{'@type': 'ItemList', 'name': 'A voz da vassoura', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': audio_ld(t, 'AudioObject')} for i, t in enumerate(VOZ)]}]),
]
