"""/listas: catalogs of songs, films/TV, games and drawings (cartoons, comics, manuscripts) with brooms.

Text and links only: no images of copyrighted works. Each entry: (year, title, who/where, what the broom does, [(source name, url)], internal link or None).
"""
import html
from vsite.charts import bars
esc = lambda s: html.escape(s, quote=True)

WP = lambda t, lang='en': f'https://{lang}.wikipedia.org/wiki/{t}'

MUSICAS = [
    (1797, 'Der Zauberlehrling (O Aprendiz de Feiticeiro)', 'Goethe, balada, Alemanha', 'O aprendiz encanta uma vassoura para carregar água e não sabe pará-la. É o texto por trás de Dukas e de Fantasia.', [('Wikipedia, The Sorcerer\'s Apprentice', WP("The_Sorcerer's_Apprentice"))], None),
    (1897, 'L’Apprenti sorcier', 'Paul Dukas, França', 'Scherzo sinfônico, sem letra, com a vassoura encantada como personagem.', [('Wikipedia, The Sorcerer\'s Apprentice (Dukas)', WP('The_Sorcerer%27s_Apprentice_(Dukas)')), ('Boston Symphony Orchestra, nota de programa', 'https://www.bso.org/works/dukas-the-sorcerers-apprentice')], None),
    (1900, 'At an Ole Virginia Wedding', 'Maurice J. Steinberg, EUA', 'Peça que circulou como acompanhamento do rito de pular a vassoura no casamento.', [('National Museum of American History', 'https://americanhistory.si.edu/collections/object/nmah_663693')], None),
    (1909, 'Vassourinhas', 'Mathias da Rocha e Joana Batista Ramos (atribuição tradicional), Recife', 'Marcha nº 1 do Clube Carnavalesco Misto Vassourinhas, o frevo mais tocado do Carnaval pernambucano. A data e a autoria foram revistas por pesquisa de 2026.', [('Wikipedia, Vassourinhas', WP('Vassourinhas', 'pt')), ('Folha, documentos reveem a história do frevo (17/02/2026)', 'https://www1.folha.uol.com.br/cotidiano/2026/02/documentos-reveem-historia-do-frevo-mais-popular-do-carnaval-pernambucano.shtml')], '/musicas-sobre-vassouras#brasil'),
    (1960, 'Varre, varre, vassourinha', 'Maugeri Neto, jingle da campanha de Jânio Quadros', 'A vassoura como símbolo de limpeza política. Teve versão nova em 1982.', [('Wikipedia, Varre, varre, vassourinha…', WP('Varre,_varre,_vassourinha...', 'pt')), ('Memorial da Democracia, áudio do jingle', 'https://memorialdademocracia.com.br/ajax_audio_extra_item/1296')], '/vassoura-na-cultura'),
    (1964, 'Step in Time', 'Mary Poppins, Disney', 'Entra com ressalva: a letra fala do passo dos limpadores de chaminé; vassouras e escovas estão na coreografia.', [('Wikipedia, Step in Time', WP('Step_in_Time'))], None),
    (1997, 'Dança da Vassoura', 'Molejo, álbum Brincadeira de Criança', 'Pagode que transformou em hit a brincadeira de festa em que quem fica sem par dança com a vassoura.', [('Spotify, Dança da Vassoura, Molejo', 'https://open.spotify.com/track/0qxgRfvFPzhIQ15Y7QfHe1')], '/musicas-sobre-vassouras#brasil'),
    (None, 'Green Broom (Roud 379)', 'Balada tradicional inglesa e irlandesa', 'Um rapaz é mandado cortar giesta (green broom) e vender vassouras; a canção fala da planta e do utensílio.', [('Mainly Norfolk, Green Broom', 'https://mainlynorfolk.info/watersons/songs/greenbroom.html'), ('Wikisource, Green Broom', 'https://en.wikisource.org/wiki/A_Book_of_Nursery_Songs_and_Rhymes/Green_Broom')], '/musicas-sobre-vassouras#mundo'),
    (None, 'Buy Broom Besoms', 'Tradicional do norte da Inglaterra e da Escócia', 'Pregão de vendedor de besom, a vassoura de giesta.', [('Mudcat, Buy Broom Besoms', 'https://mudcat.org/thread.cfm?threadid=18830')], '/musicas-sobre-vassouras#mundo'),
    (2026, 'vassoura.com.br', 'Canção-título do vassoura.com.br', 'Pop brasileiro que começa com «Vassoura ponto com ponto bê erre». Para ouvir com a letra.', [], '/musicas-sobre-vassouras#vassoura-com-br'),
    (2026, 'Hino da Vassoura, Forró da Vassoura e Varrendo a Casa', 'vassoura.com.br', 'Um frevo, um forró e um lo-fi novos, só sobre vassoura.', [], '/musicas-sobre-vassouras#as-nossas'),
]
FILMES = [
    (1906, 'La Fée Carabosse ou le Poignard fatal', 'Georges Méliès, França', 'A bruxa Carabosse persegue um trovador voando numa vassoura: uma das primeiras vassouras voadoras do cinema.', [('Wikipedia, The Witch (1906 film)', WP('The_Witch_(1906_film)'))], '/vassouras-no-cinema'),
    (1913, 'A Noite de Natal', 'Ladislas Starewitch, Rússia', 'O diabo e a bruxa Solokha voam numa vassoura; o diabo rouba a lua.', [('Delia Enyedi, Screenwritten Spells (2020)', 'https://dramatica.ro/index.php/j/article/download/39/31/63')], '/vassouras-no-cinema'),
    (1922, 'Häxan', 'Benjamin Christensen, Suécia e Dinamarca', 'Cerca de 75 bruxas filmadas em separado sobrevoam uma aldeia em vassouras.', [('TCM, Insider Info: Häxan', 'https://www.tcm.com/articles/cinematic-insights/185010/insider-info-haxan-1922')], '/vassouras-no-cinema'),
    (1939, 'O Mágico de Oz', 'MGM, EUA', 'A Bruxa Má do Oeste escreve no céu de vassoura, e a vassoura dela vira a prova que o Mágico exige.', [('Wikipedia, The Wizard of Oz (1939 film)', WP('The_Wizard_of_Oz_(1939_film)'))], '/vassouras-no-cinema'),
    (1940, 'Fantasia: O Aprendiz de Feiticeiro', 'Disney, EUA', 'A vassoura encantada carrega baldes, é partida a machado e se multiplica.', [('Walt Disney Family Museum, The Sorcerer\'s Apprentice', 'https://www.waltdisney.org/blog/fantasia-eight-parts-sorcerers-apprentice')], '/vassouras-no-cinema'),
    (1971, 'Se Minha Cama Voasse', 'Disney, EUA', 'A aprendiz de bruxa de Angela Lansbury treina voo de vassoura.', [('Wikipedia, Bedknobs and Broomsticks', WP('Bedknobs_and_Broomsticks'))], '/vassouras-no-cinema'),
    (1989, 'O Serviço de Entregas da Kiki', 'Hayao Miyazaki, Studio Ghibli, Japão', 'Uma bruxa de 13 anos faz entregas voando de vassoura e, no fim, voa numa vassoura comum de varrer.', [('Studio Ghibli, Kiki\'s Delivery Service', 'https://studioghibli.jp/films/kikis-delivery-service/')], '/vassouras-no-cinema'),
    (1993, 'Abracadabra', 'Disney, EUA', 'Sem as vassouras, as irmãs Sanderson voam numa vassoura comum, num esfregão e num aspirador de pó.', [('D23, 13 Bewitching Props from Hocus Pocus', 'https://d23.com/hocus-pocus-archives-items/')], '/vassouras-no-cinema'),
    (1994, 'Castelo Rá-Tim-Bum', 'TV Cultura, Brasil', 'Entra pela bruxa, não pela vassoura: Morgana, de Rosi Campos, tem 5.999 anos e prefere contar histórias a fazer bruxaria.', [('Folha de S.Paulo, Conheça os bruxos do Castelo Rá-Tim-Bum (07/05/1994)', 'https://www1.folha.uol.com.br/fsp/1994/5/07/folhinha/4.html')], '/vassouras-no-cinema'),
    (2001, 'Harry Potter e a Pedra Filosofal', 'Warner Bros., Reino Unido e EUA', 'Harry ganha uma Nimbus 2000; a vassoura é transporte e equipamento do quadribol.', [('Harry Potter (Wizarding World), Broomstick', 'https://www.harrypotter.com/fact-file/objects/broomstick')], '/vassouras-voadoras'),
]
JOGOS = [
    (1991, 'Cotton: Fantastic Night Dreams', 'Success e Sega, Japão (fliperama)', 'Tiro de rolagem em que a bruxinha Cotton atravessa as fases montada na vassoura.', [('Wikipedia, Cotton: Fantastic Night Dreams', WP('Cotton_(video_game)'))], None),
    (2003, 'Harry Potter: Quidditch World Cup', 'EA, vários consoles', 'Jogo de esporte só de quadribol, todo jogado de vassoura.', [('Wikipedia, Harry Potter: Quidditch World Cup', WP('Harry_Potter:_Quidditch_World_Cup'))], '/vassouras-voadoras'),
    (2015, 'Viscera Cleanup Detail', 'RuneStorm, PC', 'Simulador de faxina numa estação espacial; uma atualização acrescentou uma vassoura para juntar os cartuchos do chão.', [('Wikipedia, Viscera Cleanup Detail', WP('Viscera_Cleanup_Detail'))], None),
    (2023, 'Hogwarts Legacy', 'Avalanche Software e Warner Bros. Games', 'Voo de vassoura como transporte e corridas; as vassouras do jogo aparecem até nas buscas de “melhor vassoura”.', [('Wikipedia, Hogwarts Legacy', WP('Hogwarts_Legacy'))], '/o-que-o-mundo-pergunta'),
    (2023, 'Mika and the Witch’s Mountain', 'Chibig, Espanha', 'Uma aprendiz de bruxa entrega encomendas numa ilha montada na vassoura e ganha vassouras novas pelo caminho.', [('Wikipedia, Mika and the Witch\'s Mountain', WP('Mika_and_the_Witch%27s_Mountain'))], None),
    (2024, 'Harry Potter: Quidditch Champions', 'Unbroken Studios e Warner Bros. Games', 'Quadribol competitivo de vassoura, lançado em 3 de setembro de 2024.', [('Wikipedia, Harry Potter: Quidditch Champions', WP('Harry_Potter:_Quidditch_Champions'))], '/vassouras-voadoras'),
    (2026, 'Varre a poeira, Memória e De que país é?', 'vassoura.com.br', 'Três joguinhos no navegador: juntar a sujeira na pá, achar os pares e adivinhar o país de cada vassoura.', [], '/jogos'),
]
DESENHOS = [
    (1451, 'Le Champion des Dames', 'Martin Le Franc, manuscrito, França', 'A imagem mais antiga datável de uma bruxa numa vassoura, na margem do manuscrito.', [('Guinness World Records, Oldest depiction of a witch on a broomstick', 'https://www.guinnessworldrecords.com/world-records/722313-oldest-depiction-of-a-witch-on-a-broomstick'), ('The Conversation, Can witches fly?', 'https://theconversation.com/can-witches-fly-a-historian-unpacks-the-medieval-invention-and-skepticism-of-the-witch-on-a-broomstick-222472')], '/vassouras-voadoras'),
    (1940, 'Fantasia', 'Disney, animação', 'O aprendiz Mickey e as vassouras que carregam baldes.', [('Walt Disney Family Museum', 'https://www.waltdisney.org/blog/fantasia-eight-parts-sorcerers-apprentice')], '/vassouras-nos-desenhos-animados'),
    (1952, 'Trick or Treat', 'Disney, curta', 'A bruxa Hazel ajuda os sobrinhos do Pato Donald; a vassoura dela se chama Belzebu.', [('Wikipedia, Trick or Treat (1952 film)', WP('Trick_or_Treat_(1952_film)'))], '/vassouras-nos-desenhos-animados'),
    (1954, 'Bewitched Bunny', 'Looney Tunes, Chuck Jones', 'A Witch Hazel da Warner tenta cozinhar o Pernalonga.', [('Wikipedia, Witch Hazel (Looney Tunes)', WP('Witch_Hazel_(Looney_Tunes)'))], '/vassouras-nos-desenhos-animados'),
    (1961, 'Maga Patalójika', 'Carl Barks, quadrinhos Disney', 'A feiticeira do Vesúvio que quer a moedinha número 1; voar de vassoura entrou nas histórias posteriores.', [('Wikipédia, Maga Patalójika', WP('Maga_Patal%C3%B3jika', 'pt'))], '/vassouras-nos-quadrinhos'),
    (1970, 'Broom-Hilda', 'Russell Myers, tira de jornal, EUA', 'Uma bruxa de 1.500 anos cujo nome já é trocadilho com vassoura (broom).', [('Wikipedia, Broom-Hilda', WP('Broom-Hilda'))], '/vassouras-nos-quadrinhos'),
    (1989, 'O Serviço de Entregas da Kiki', 'Studio Ghibli, animação', 'Talvez o desenho em que a vassoura é mais “de verdade”: no resgate, Kiki voa numa vassoura comum emprestada.', [('Studio Ghibli', 'https://studioghibli.jp/films/kikis-delivery-service/')], '/vassouras-nos-desenhos-animados'),
    (None, 'Bruxa Viviane', 'Turma da Mônica, Emerson B. Abreu', 'Antagonista da Magali, com o gato Bóris; uma das bruxas do universo de Mauricio de Sousa.', [('Guia dos Quadrinhos, Bruxa Viviane', 'https://guiadosquadrinhos.com/personagem/bruxa-viviane-(viviane-)/32652')], '/vassouras-nos-quadrinhos'),
    (2012, 'Room on the Broom', 'Magic Light Pictures, TV britânica', 'A vassoura da bruxa vai lotando de passageiros até quebrar.', [('Wikipedia, Room on the Broom (film)', WP('Room_on_the_Broom_(film)'))], '/vassouras-nos-desenhos-animados'),
]

def lista(items):
    out = '<ul class="clist">'
    for y, t, quem, oque, fontes, link in items:
        fs = ' · '.join(f'<a href="{esc(u)}" rel="noopener">{esc(n)}</a>' for n, u in fontes)
        out += (f'<li><p class="clist__t">{y if y else "Tradicional"} · <cite>{esc(t)}</cite></p><p class="clist__m">{esc(quem)}</p><p>{esc(oque)}</p>'
                + (f'<p class="clist__s">Fonte: {fs}</p>' if fs else '') + (f'<p class="clist__s"><a href="{link}">Leia mais no site</a></p>' if link else '') + '</li>')
    return out + '</ul>'

def decadas(items, title):
    from collections import Counter
    c = Counter(('antes de 1900' if y < 1900 else f'{y // 25 * 25}–{y // 25 * 25 + 24}') for y, *_ in items if y)
    order = sorted(c, key=lambda k: (k != 'antes de 1900', k))
    return bars(title, [(k, c[k]) for k in order], 'esta lista; contagem das entradas com data.', fmt=str, head=('Período', 'Entradas'))

def item_list(name, items, path):
    return {'@type': 'ItemList', 'name': name, 'numberOfItems': len(items), 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t + (f' ({y})' if y else '')} for i, (y, t, *_) in enumerate(items)]}

NOTE = '<p class="small">Só texto e links: imagens de filmes, jogos e personagens pertencem aos estúdios e não aparecem aqui. Cada entrada traz a fonte que confirma o papel da vassoura.</p>'
L = ('Listas', '/listas')
LISTAS = [
    ('musicas-com-vassoura', 'Músicas com vassoura', 'Músicas com vassoura: do frevo Vassourinhas à Dança da Vassoura', 'Lista de músicas em que a vassoura é tema ou personagem: Vassourinhas, o jingle de 1960, Dança da Vassoura, Green Broom, Dukas e as músicas do vassoura.com.br.', 'A vassoura no Carnaval, na campanha, no pagode e na balada inglesa. Com ano, autor e fonte.', MUSICAS, 'bruxa-lua'),
    ('filmes-com-vassoura', 'Filmes e séries com vassoura', 'Filmes e séries com vassoura: de Méliès a Harry Potter', 'Lista de filmes e séries em que a vassoura tem papel: Méliès (1906), Häxan, O Mágico de Oz, Fantasia, Kiki, Abracadabra, Castelo Rá-Tim-Bum e Harry Potter.', 'Da vassoura voadora do cinema mudo ao quadribol. Em ordem, com fonte para cada uma.', FILMES, 'cinema-generico'),
    ('jogos-com-vassoura', 'Videogames com vassoura', 'Videogames com vassoura: quadribol, bruxinhas e faxina', 'Lista de videogames em que a vassoura voa, joga ou varre: Cotton, Quidditch World Cup, Viscera Cleanup Detail, Hogwarts Legacy, Mika and the Witch’s Mountain e Quidditch Champions.', 'A vassoura voa, joga quadribol e, de vez em quando, até varre. Com ano, estúdio e fonte.', JOGOS, 'voo-ceu'),
    ('desenhos-com-vassoura', 'Desenhos e quadrinhos com vassoura', 'Desenhos, quadrinhos e ilustrações com vassoura', 'Lista de desenhos animados, tiras, gibis e ilustrações com vassoura: do manuscrito de 1451 a Fantasia, Witch Hazel, Maga Patalójika, Broom-Hilda, Kiki e Room on the Broom.', 'Da margem de um manuscrito de 1451 à Turma da Mônica. Com ano, autor e fonte.', DESENHOS, 'hq-bruxa'),
]
PAGES = []
for i, (slug, crumb, title, desc, lead, items, img) in enumerate(LISTAS):
    dated = [x for x in items if x[0]]
    body = (f'<p>{len(items)} entradas, da mais antiga à mais nova.</p>' + NOTE + '<h2 id="lista">A lista</h2>' + lista(items)
            + '<h2 id="por-periodo">Por período</h2>' + decadas(dated, f'{crumb}: entradas por período')
            + '<h2 id="outras">Outras listas</h2><ul>' + ''.join(f'<li><a href="/listas/{s}">{c}</a></li>' for s, c, *_ in LISTAS if s != slug) + '</ul>')
    PAGES.append(dict(path='/listas/' + slug, parent=L, crumb=crumb, img=img, order=40 + i, title=title, desc=desc, h1=crumb, lead=lead, html=body, meta='Lista',
                      extra_ld=[item_list(crumb, items, '/listas/' + slug)]))
_hub = ('<p>Quatro listas com fonte para cada entrada: onde a vassoura aparece na música, no cinema e na TV, nos videogames e nos desenhos e quadrinhos.</p>' + NOTE
        + bars('Entradas por lista', [(c, len(it)) for _, c, _, _, _, it, _ in LISTAS], 'as listas desta página.', fmt=str, head=('Lista', 'Entradas'))
        + '<ul class="list">' + ''.join(f'<li><a href="/listas/{s}">{c}</a><p>{l}</p></li>' for s, c, _, _, l, _, _ in LISTAS) + '</ul>')
PAGES.insert(0, dict(path='/listas', kind='collection', crumb='Listas', img='liv-estante', order=39, foot='Brincar e ouvir', toc=False, meta='Coleção',
                     title='Listas de vassouras: músicas, filmes, jogos e desenhos', h1='Listas de vassouras',
                     desc='Listas com fonte: músicas com vassoura, filmes e séries com vassoura, videogames com vassoura e desenhos e quadrinhos com vassoura.',
                     lead='A vassoura na música, nas telas, nos videogames e no papel. Uma entrada por linha, cada uma com a sua fonte.', html=_hub))
