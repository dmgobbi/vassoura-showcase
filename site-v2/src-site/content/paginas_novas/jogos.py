"""/jogos: quizzes and browser games, the video tutorial and the 'vassouras online' research page.

The interactive parts live in static/js/jogos/*.js; the text in content/fragmentos/*.html.
"""
import os, collections
from vsite.config import SRC
from vsite.content import CATALOG, GROUPS
from vsite.charts import bars

FRAG = os.path.join(SRC, 'content', 'fragmentos')
def frag(name): return open(os.path.join(FRAG, name + '.html'), encoding='utf-8').read()
def js(*names, media=None):
    pre = f'<script>window.MEDIA_PREFIX = "{media}";</script>' if media else ''
    return pre + ''.join(f'<script src="/js/jogos/{n}.js" defer></script>' for n in names)

CAPS = {  # media/CREDITOS.md (round-5 package)
    'j5-piacava': 'Vassoura de piaçava, de fibra escura, num quintal.',
    'j5-edo-hoki': 'Edo hōki: sorgo achatado e costurado, cabo de bambu.',
    'j5-walis-tingting': 'Walis tingting, de nervuras de folha de coqueiro.',
    'j5-igbale': 'Igbale, feixe curto sem cabo, num pátio de terra.',
    'j5-phool-jhaadu': 'Phool jhaadu, de capim macio, num pátio indiano.',
    'j5-besom': 'Besom de galhos num jardim britânico.',
    'j5-take-boki': 'Take-boki, de galhos de bambu, num jardim de cascalho.',
    'j5-palha': 'Vassoura de palha de sorgo amarela numa casa brasileira.',
}
VCAPS = {
    'tut-passadas-curtas': 'Close da vassoura juntando poeira e fios no piso liso.',
    'tut-pa': 'A pá encostada no piso e o monte de migalhas entrando com passadas curtas.',
    'tut-teto': 'Vassoura de teto no canto alto. O que cai vai para o chão, varrido por último.',
    'tut-fundo-porta': 'A varrição começa no fundo do cômodo e vem na direção da porta.',
    'era-1920s': 'Não é filme de arquivo: terreiro brasileiro do começo do século 20, vassoura de palha.',
    'era-1950s': 'Não é filme de arquivo: cozinha dos anos 1950, piso xadrez, vassoura de sorgo achatada.',
    'era-1990s': 'Não é filme de arquivo: apartamento brasileiro dos anos 1990, TV de tubo, vassoura de nylon colorida.',
    'era-hoje': 'Uma varrição de hoje: porcelanato, cerdas macias, pá com borda de borracha.',
}

_n = collections.Counter(c['grupo'] for c in CATALOG)
GRUPOS = bars('Tipos no catálogo, por grupo', [(GROUPS[g], _n[g]) for g in GROUPS], '<a href="/catalogo">catálogo do vassoura.com.br</a>; contagem das fichas publicadas. Não é dado de mercado.',
              fmt=lambda v: str(v), head=('Grupo', 'Tipos'))

J = ('Jogos', '/jogos')
PAGES = [
    dict(path='/jogos', kind='collection', crumb='Jogos', img='j5-edo-hoki', order=10, foot='Brincar e ouvir', toc=False, meta='Jogos',
         title='Jogos, quizzes e tutoriais de vassoura', h1='Jogos, quizzes e tutoriais',
         desc='Quizzes, joguinhos, tutoriais em vídeo e um mapa de onde as vassouras aparecem no mundo e na internet.',
         lead='A enciclopédia também brinca: qual vassoura você seria, qual serve para a sua casa, e três joguinhos no navegador.',
         html=frag('jogos-hub').replace('{{CATALOGO_GRUPOS}}', GRUPOS)),
    dict(path='/jogos/qual-vassoura-voce-seria', parent=J, crumb='Qual vassoura você seria?', img='j5-edo-hoki', order=11, toc=False, meta='Quiz',
         title='Qual vassoura você seria? Quiz', h1='Qual vassoura você seria?',
         desc='Quiz de personalidade no espírito do chapéu seletor: oito perguntas e, no fim, um tipo do catálogo de vassoura.com.br.',
         lead='Responda oito perguntas. No fim, o catálogo te aponta um tipo, com humor e sem laudo.',
         html=frag('qual-vassoura-voce-seria'), scripts=js('catalogo-r5', 'quiz-seria', media='/img/')),
    dict(path='/jogos/vassoura-ideal', parent=J, crumb='Vassoura ideal', img='j5-piacava', order=12, toc=False, meta='Quiz',
         title='Qual a vassoura ideal para você? Quiz', h1='Qual a vassoura ideal para você?',
         desc='Quiz prático: diga o piso, a casa e a sujeira, e receba um tipo do catálogo, sem ranking de marcas.',
         lead='Cinco perguntas objetivas e uma sugestão alinhada aos guias do site.',
         html=frag('vassoura-ideal'), scripts=js('catalogo-r5', 'quiz-ideal', media='/img/')),
    dict(path='/jogos/varre-poeira', parent=J, crumb='Varre a poeira', img='pa-e-vassoura-poeira', order=13, toc=False, meta='Jogo',
         title='Varre a poeira: o jogo da pá', h1='Varre a poeira',
         desc='Minijogo no navegador: arraste a vassoura, junte a sujeira na pá e bata o tempo. Três cômodos.',
         lead='A pá espera. A sujeira não vai sozinha.', html=frag('varre-poeira'), scripts=js('varre-poeira')),
    dict(path='/jogos/memoria', parent=J, crumb='Memória', img='j5-walis-tingting', order=14, toc=False, meta='Jogo',
         title='Memória das vassouras: jogo da memória', h1='Memória das vassouras',
         desc='Jogo da memória com oito tipos do catálogo: piaçava, edo hōki, walis tingting, igbale e outras.',
         lead='Vire as cartas. Nem toda vassoura é um feixe amarelo de palha.', html=frag('memoria'), scripts=js('catalogo-r5', 'memoria', media='/img/')),
    dict(path='/jogos/de-onde-e-essa-vassoura', parent=J, crumb='De que país é?', img='j5-igbale', order=15, toc=False, meta='Jogo',
         title='De que país é esta vassoura? Jogo', h1='De que país é esta vassoura?',
         desc='Jogo de adivinhar o país a partir do tipo: walis tingting, edo hōki, igbale, phool jhaadu e outras do catálogo.',
         lead='Olhe a forma. Leia a pista. O mapa já está no catálogo; aqui é para testar o olho.', html=frag('de-onde-e-essa-vassoura'), scripts=js('catalogo-r5', 'paises', media='/img/')),
    dict(path='/guias/como-usar-uma-vassoura', parent=('Guias', '/guias'), crumb='Como usar uma vassoura', kind='guide', img='uso-porcelanato', order=16, toc=False, meta='Guia em vídeo',
         guide_card=('Como usar uma vassoura, em vídeo', 'Passadas curtas, a pá, o teto e a porta, e como se varria há 100 anos, nos anos 1950 e 1990.', 'uso-porcelanato'),
         title='Como usar uma vassoura: tutorial em vídeo', h1='Como usar uma vassoura',
         desc='Passo a passo em clipes curtos (passadas, pá, teto, fundo da sala) e ilustrações de como se varria há 100 anos, nos anos 1950, nos anos 1990 e hoje.',
         lead='A técnica de hoje, em vídeo. E ilustrações, não arquivo, de outras décadas.',
         html=frag('como-usar-uma-vassoura').replace('poster=""', 'poster="/vid/tut-passadas-curtas.webp"'), scripts=js('tutorial', media='/vid/')),
    dict(path='/vassouras-online', crumb='Vassouras online', img='j5-besom', order=17, foot='Referência', meta='Pesquisa',
         title='Vassouras online: onde elas aparecem no mundo e na internet', h1='Vassouras online',
         desc='Mapa e pesquisa: casa, rua, ritos de ano-novo, curling, museus e acervos como o Wikimedia Commons. Só entra o que tem fonte ou ficha no catálogo.',
         lead='Onde a vassoura aparece: no chão, no rito, no gelo e nos acervos da internet.', html=frag('vassouras-online'), scripts=js('mapa')),
]
