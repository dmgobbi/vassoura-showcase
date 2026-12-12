"""/vassouras-de-verdade: 15 vassouras tradicionais do mundo com fotos e vídeos reais achados na internet.

Política de mídia (decisão do dono do site, 29/11/2026): imagens de outros sites podem ser copiadas e hospedadas aqui,
com crédito e link sob cada uma. Cada imagem está em content/midia-externa/vassouras-de-verdade.json (fonte, autor,
licença, data); os arquivos ficam em static/img/vassouras-de-verdade/. Para tirar uma imagem: apague a entrada do
manifesto e os arquivos <key>.webp e <key>-640.webp e rode o build (a página pula imagens fora do manifesto).
Vídeos: YouTube em modo youtube-nocookie, só carregam depois do toque (static/js/yt-facade.js). Só fotos reais.
"""
import os, json
from vsite.config import SRC, esc

MANIFEST = os.path.join(SRC, 'content', 'midia-externa', 'vassouras-de-verdade.json')
IMGS = {i['key']: i for i in json.load(open(MANIFEST, encoding='utf-8'))['images']}
PATH = '/vassouras-de-verdade'

E = [
 dict(id='piacava', h2='Brasil: vassoura de piaçava', onde='Brasil: sul da Bahia (e a Amazônia)',
      feita='A fibra dura que sai da base das folhas da piaçaveira (Attalea funifera, da Mata Atlântica baiana; Leopoldinia piassaba, da Amazônia).',
      uso='Quintal, calçada e garagem: chão áspero, folha e sujeira grossa.',
      txt=['É a vassoura que encara folha molhada, areia e o que o cachorro do vizinho deixou. A fibra é tirada das margens dos pecíolos da palmeira, aquela “barba” marrom na base das folhas, e é dura e flexível ao mesmo tempo. A piaçaveira baiana só existe na Mata Atlântica da Bahia.'],
      fun='O nome é tupi e já vem com manual de instruções: piaçaba quer dizer “instrumento de varrer”. Antes de virar vassoura, a fibra era disputada por navegadores para fazer cordas de amarrar navio.',
      imgs=[('br-piacava-vassoura', 'Vassoura de piaçava, modelo de quintal.'),
            ('br-piacava-palmeira', 'Piaçaveira (Attalea funifera) com um cacho de frutos, na Bahia.'),
            ('br-piacava-fibra', 'Feixe de fibra de piaçava (à esquerda), pronto para virar escova e vassoura.')],
      vids=[('Tv77bPLGqDI', 'Piaçava no estado da Bahia', 'ROSA BRASIL'), ('XDI8nZ706qQ', 'Fabricação da vassoura de piaçava', 'Vida no Sertão')],
      links=[('/catalogo/vassoura-de-piacava', 'Vassoura de piaçava no catálogo'), ('/mundo/brasil', 'A vassoura no Brasil')],
      fontes=[('Wikipédia, Piaçava', 'https://pt.wikipedia.org/wiki/Pia%C3%A7ava')]),
 dict(id='shuro', h2='Japão: shuro-bōki, a vassoura de palmeira', onde='Japão: Wakayama e o oeste do país',
      feita='Fibra da casca do tronco da palmeira shuro (Trachycarpus fortunei), apertada em “bolas” com fio de cobre e presa num cabo de bambu.',
      uso='Dentro de casa: tatame, assoalho e piso de madeira.',
      txt=['A fibra da shuro é fina, elástica e quase não apodrece na água; por isso também virava corda, rede de pesca e tawashi, a escovinha de esfregar. Na vassoura, ela varre como quem faz carinho: levanta pouca poeira e não junta estática, então o cabelo solta fácil das cerdas.',
           'O antigo vale de Nokami, hoje a cidade de Kimino, em Wakayama, faz shuro-bōki pelo menos desde o fim do período Edo. Em 2004 a vassoura virou artesanato tradicional reconhecido pela província.'],
      fun='A versão de luxo, o hon-onike-bōki, é feita com fios grossos escolhidos um a um, à mão, e dura de 15 a 20 anos com conserto. O ditado dos artesãos: “três numa vida bastam”. Quando gasta, a vassoura de dentro de casa vai varrer o quintal até o fim.',
      imgs=[('jp-shuro-fibra', 'A casca fibrosa do tronco da shuro: a matéria-prima da vassoura.'),
            ('jp-shuro-palmeira', 'Palmeiras shuro crescendo no meio de um bambuzal, no Japão.')],
      vids=[('qiwBfbyNbwU', 'O charme da shuro-bōki, contado por um artesão', 'わかやま観光 (Turismo de Wakayama)'),
            ('TE7FHrOQLZg', 'Como é feita uma shuro-bōki de 500 dólares', 'Process Maestro')],
      links=[('/catalogo/shuro-hoki', 'Shuro-hōki no catálogo'), ('/mundo/japao', 'A vassoura no Japão')],
      fontes=[('JTCO, 棕櫚箒 (shuro-bōki)', 'http://www.jtco.or.jp/kougeihinkan/?act=detail&c=15&id=370&p=30'),
              ('Takumi Meguri, 棕櫚箒', 'https://takumimeguri.localatlas.net/ja/crafts/kishu-shuro-hoki/'),
              ('Wikipédia (ja), シュロ', 'https://ja.wikipedia.org/wiki/%E3%82%B7%E3%83%A5%E3%83%AD')]),
 dict(id='zashiki', h2='Japão: zashiki-bōki e Edo-bōki, de sorgo (e a take-bōki, de bambu)', onde='Japão: Tóquio e Kantō, Matsumoto, Hamamatsu',
      feita='Panículas de hōki-morokoshi, o sorgo-vassoura, que no Japão também se chama takakibi. A take-bōki é de galhos de bambu.',
      uso='Zashiki-bōki: tatame e piso de dentro. Take-bōki: jardim, folhas e pátio de templo.',
      txt=['O sorgo só chegou à vassoura japonesa no fim do período Edo, nos anos 1800. Por isso a versão de sorgo ganhou os apelidos de Kantō-bōki, Edo-bōki e Tōkyō-bōki, enquanto Kyoto e o oeste continuaram fiéis à shuro até a Segunda Guerra. Matsumoto, em Nagano, também tem a sua tradição de vassoura de sorgo.',
           'A take-bōki, de bambu, é a que aparece varrendo folhas em templos, santuários e parques.'],
      fun='Segundo a Wikipédia japonesa, cerca de 70% das vassouras de sala e de jardim do Japão saem de uma cidade só: Hamamatsu, em Shizuoka.',
      imgs=[('jp-zashiki', 'Zashiki-bōki feitas à mão, à venda numa feira no Japão.'),
            ('jp-venda', 'Vassouras à venda numa loja no Japão.'),
            ('jp-take', 'Take-bōki, a vassoura de bambu, em Katori (Chiba).')],
      vids=[('IEi3aEuFS9c', 'Um artesão de Tóquio e a zashiki-bōki', 'Kyodo News'),
            ('GucKhVfbV4g', 'Edo-bōki: o trabalho que não dá para mecanizar', '日本の老舗')],
      links=[('/catalogo/edo-hoki', 'Edo-hōki no catálogo'), ('/catalogo/take-boki', 'Take-bōki no catálogo'), ('/mundo/japao', 'A vassoura no Japão')],
      fontes=[('Wikipédia (ja), 箒', 'https://ja.wikipedia.org/wiki/%E7%AE%92'), ('Wikipédia (ja), ホウキモロコシ', 'https://ja.wikipedia.org/wiki/%E3%83%9B%E3%82%A6%E3%82%AD%E3%83%A2%E3%83%AD%E3%82%B3%E3%82%B7')]),
 dict(id='jhadu', h2='Índia: jhadu, de capim ou de coqueiro', onde='Índia (e Nepal)',
      feita='Phool jhadu: flores secas do capim Thysanolaena maxima, o “capim-vassoura”. A versão dura é de nervuras das folhas do coqueiro.',
      uso='Phool jhadu: chão de dentro e poeira fina. De coqueiro: quintal, terra e folha seca.',
      txt=['Na Índia, a vassoura de todo dia é curta e sem cabo: varre-se curvado ou agachado. A phool jhadu (“vassoura de flor”) é macia e costuma vir com o cabo enrolado em plástico colorido. A de nervura de coqueiro, chamada choolu em Kerala, é dura e resolve terra e folha seca.',
           'O capim Thysanolaena cresce em encostas e, com as raízes emaranhadas, ainda ajuda a segurar o solo contra a erosão.'],
      fun='A jhadu é o símbolo eleitoral do Aam Aadmi Party, o “partido do homem comum”, que promete varrer a corrupção. E, no Nepal, as mulheres fazem cerca de 70% do trabalho de plantar e fabricar as vassouras de capim.',
      imgs=[('in-phool', 'Phool jhadu coloridas: capim seco e cabo enrolado em plástico.'),
            ('in-coco', 'Vassouras de nervura de coqueiro à venda na Índia.'),
            ('in-wellcome', 'Um varredor segurando uma jhadu, em pintura indiana do acervo da Wellcome Collection.')],
      vids=[('tBpdYEpOVGk', 'Phool jhadoo', 'Chhattisgarh Herbals'), ('2Shl36U7j6k', 'Vassoura de folha de coqueiro, do jeito de Kerala', 'E D Media')],
      links=[('/catalogo/phool-jhaadu', 'Phool jhaadu no catálogo'), ('/mundo/india', 'A vassoura na Índia')],
      fontes=[('Wikipedia, Thysanolaena', 'https://en.wikipedia.org/wiki/Thysanolaena'), ('Wikipedia, Aam Aadmi Party', 'https://en.wikipedia.org/wiki/Aam_Aadmi_Party')]),
 dict(id='africa', h2='Nigéria e Gana: a vassoura curta de palmeira e capim', onde='África Ocidental: Nigéria, Gana',
      feita='Nervuras de folha de palmeira ou capim seco, amarrados num feixe. Sem cabo.',
      uso='Casa, terreiro e quintal. Varre-se curvado.',
      txt=['Em iorubá ela é igbale; em igbo, azịza. Um feixe de nervuras de palmeira amarrado numa ponta com tira de pano, borracha ou couro, e pronto: sem cabo, sem rosca, sem desculpa. No norte da Nigéria também se vende muita vassoura de capim, como as alyiat do mercado de segunda-feira de Kakuri, em Kaduna.'],
      fun='Na Nigéria, a vassoura é símbolo de partido: é a marca do APC, que levou Muhammadu Buhari à presidência em 2015 com comícios de vassouras erguidas. A ideia é a mesma da Índia: varrer a corrupção.',
      imgs=[('af-alyiat', 'Alyiat, vassouras de capim, no mercado de segunda-feira de Kakuri, em Kaduna (Nigéria).'),
            ('af-gana', 'A vassoura tradicional de Gana, presente em quase toda casa, segundo o autor da foto.'),
            ('af-loja', 'Feixes de vassouras de nervura de palmeira numa loja na Nigéria.')],
      vids=[('DKpNoXU7CqY', 'Como fazer uma vassoura africana de varrer', 'The Ordinary Things'), ('lyvzMNZWiM0', 'Vivendo de vender vassouras tradicionais (Zimbábue)', '263Chat')],
      links=[('/catalogo/igbale', 'Igbale no catálogo'), ('/catalogo/vassoura-de-palma', 'Vassoura de palma no catálogo'), ('/mundo/nigeria', 'A vassoura na Nigéria')],
      fontes=[('Wikipedia, All Progressives Congress', 'https://en.wikipedia.org/wiki/All_Progressives_Congress')]),
 dict(id='shaker', h2='Estados Unidos: a vassoura achatada dos Shakers', onde='Estados Unidos: Nova Inglaterra e Nova York',
      feita='Sorgo-vassoura (broomcorn) apertado numa morsa de madeira e costurado em leque.',
      uso='Chão de dentro. O formato achatado entra nos cantos e junta mais sujeira por passada.',
      txt=['Até o fim do século 18, vassoura era um feixe redondo. Em 1797, o agricultor Levi Dickenson, de Hadley (Massachusetts), fez uma vassoura de sorgo para a esposa, a cidade inteira quis uma igual, e o sorgo virou a fibra americana.',
           'Em 1798, o shaker Theodore Bates prendeu o feixe numa morsa e costurou. Nasceu a vassoura achatada, que é basicamente a vassoura de palha que você tem em casa.'],
      fun='Os Shakers guardavam a vassoura pendurada num gancho na parede, para as cerdas não entortarem. Hoje restam só dois Shakers no mundo, na vila de Sabbathday Lake, no Maine (dado de novembro de 2026).',
      imgs=[('us-shaker', 'Vassouras e morsas na Hancock Shaker Village, em Massachusetts.'),
            ('us-morsa', 'A morsa de vassoura em ação: aperta o feixe para costurar achatado.'),
            ('us-parede', 'Vassoura shaker pendurada na parede, como manda a tradição.')],
      vids=[('JW15vGIejZU', 'Fazendo vassouras ao estilo shaker', 'CBC British Columbia'), ('RxKGbgtKj4c', 'Um modelo de vassoura de 150 anos: Shaker Authentic 1878', 'West Fork')],
      links=[('/catalogo/vassoura-shaker', 'Vassoura shaker no catálogo'), ('/catalogo/vassoura-de-palha', 'Vassoura de palha no catálogo'), ('/mundo/estados-unidos', 'A vassoura nos Estados Unidos')],
      fontes=[('Wikipedia, Broom', 'https://en.wikipedia.org/wiki/Broom'), ('Wikipedia, Shakers', 'https://en.wikipedia.org/wiki/Shakers')]),
 dict(id='besom', h2='Inglaterra: o besom, vassoura de gravetos', onde='Reino Unido (e boa parte da Europa)',
      feita='Cabeça de gravetos de bétula (ou urze, ou giesta) amarrados em volta de um cabo de aveleira.',
      uso='Jardim, gramado, folhas e quintal.',
      txt=['O besom é a vassoura de bruxa de verdade: feixe redondo de gravetos amarrado no cabo. A tradição pede cabeça de bétula e cabo de aveleira. A amarração era de vime partido e a trava, uma cavilha de madeira; hoje é arame e prego.',
           'Foi uma planta que deu nome ao objeto: a giesta, broom em inglês, era amarrada em besoms, e “broom besom” virou só broom.'],
      fun='Na Escócia e na Bulgária ainda há besoms empilhados na beira da floresta, para quem chegar primeiro abafar um começo de incêndio.',
      imgs=[('uk-betula', 'Feixes de bétula cortados para virar besom, num bosque inglês.'),
            ('uk-besom', 'Um besom de gravetos (foto na Alemanha, onde se chama Rutenbesen).')],
      vids=[('liQFjOMiaZk', 'Artesanato natural: fazendo um besom', 'Hampshire & Isle of Wight Wildlife Trust'),
            ('hTNU5RKNWlE', 'Besom de bétula, no País de Gales', 'AHNE Môn / Anglesey AONB')],
      links=[('/catalogo/besom', 'Besom no catálogo'), ('/mundo/reino-unido', 'A vassoura no Reino Unido'), ('/vassouras-voadoras', 'Vassouras voadoras')],
      fontes=[('Wikipedia, Besom', 'https://en.wikipedia.org/wiki/Besom')]),
 dict(id='popote', h2='México: escoba de popote (e a escobeta de raiz)', onde='México',
      feita='Popote, a palha dourada de uma gramínea (o nome vem do náuatle popotl). As escobetas de esfregar usam a raiz do zacatón.',
      uso='Varrer casa e pátio. A escobeta é para esfregar.',
      txt=['O dicionário da RAE define popote como uma palha “de caule mais curto e cor dourada, usada no México para fazer vassouras”. Uma senhora da comunidade mexicanera de Nayarit conta, num livro da Secretaria de Educação, que colhe as espigas amarelas de zacate em outubro e novembro, deixa secar e chamusca as pontas antes de varrer.',
           'Já o zacatón dá a raiz das escobetas e das escovas de esfregar.'],
      fun='No México, popote também é o canudinho de refrigerante: mesma palavra, mesma palha. E os astecas tinham um mês inteiro de varrição: Ochpaniztli, “a varrição dos caminhos”, o 11º mês do calendário.',
      imgs=[('mx-escobas', 'Vassouras de fibra natural, de perto, fotografadas no México.'),
            ('mx-mercado', 'Vassouras e espanadores no Mercado Michoacán, na Colonia Condesa, Cidade do México.'),
            ('mx-ochpaniztli', 'Ochpaniztli, o mês da varrição, no Códice Tovar (século 16).')],
      vids=[('13N3FNr6o7w', 'Escoba de popotillo', 'CONANP (áreas protegidas do México)'), ('_UZG3jaIPRQ', 'Assim se fazem as escobas de popotillo', 'Al Estilo Zacatecas')],
      links=[('/catalogo/escoba-de-raiz', 'Escoba de raíz no catálogo'), ('/mundo/mexico', 'A vassoura no México')],
      fontes=[('RAE, popote', 'https://dle.rae.es/popote'), ('RAE, zacatón', 'https://dle.rae.es/zacat%C3%B3n'), ('Gran Diccionario Náhuatl, popotl', 'https://gdn.iib.unam.mx/diccionario/popotl/60435'),
              ('SEP, In popot wan Lorenza (La escoba y Lorenza)', 'https://bdchamakes.sep.gob.mx/galaxias/pdf/be_semillas_00093.pdf'), ('Wikipedia, Ochpaniztli', 'https://en.wikipedia.org/wiki/Ochpaniztli')]),
 dict(id='walis', h2='Filipinas: walis tingting e walis tambo', onde='Filipinas',
      feita='Walis tingting: nervuras das folhas do coqueiro. Walis tambo: capim alto (tambo, talahib) da Cordilheira.',
      uso='Tingting: quintal, rua e folha seca. Tambo: dentro de casa.',
      txt=['Casa filipina que se preze tem as duas. A walis tingting é um feixe duro de nervuras de coqueiro; a walis tambo é macia, de capim, com cabo trançado. O grande centro de venda da tambo é Baguio, e ela também é chamada de “vassoura de Banaue”.'],
      fun='Na secagem do arroz na beira da estrada, em Bulacan, a walis tingting vira ferramenta agrícola: espalha e junta o palay, o arroz com casca, no asfalto quente.',
      imgs=[('ph-tingting', 'Walis tingting e pá de plástico.'),
            ('ph-carregando', 'Senhores levando walis tingting no ombro, em Bulacan.'),
            ('ph-palay', 'Agricultores secando palay com walis tingting em Angat, Bulacan.'),
            ('ph-tambo', 'Walis tambo à venda em Baguio.')],
      vids=[('9e_yqM_Wtw0', 'Como fazer walis tingting com folha de coqueiro', 'Vlog ni Neneng'), ('YpK33S-bWMo', 'Walis tambo em Batad (documentário)', 'Province Life TV')],
      links=[('/catalogo/walis-tingting', 'Walis tingting no catálogo'), ('/catalogo/walis-tambo', 'Walis tambo no catálogo'), ('/mundo/filipinas', 'A vassoura nas Filipinas')],
      fontes=[('Wikipedia (tl), Walis', 'https://tl.wikipedia.org/wiki/Walis')]),
 dict(id='bambu', h2='China: a vassoura de bambu da varrição de rua', onde='China (e Hong Kong, Taiwan)',
      feita='Galhos finos de bambu amarrados com arame num cabo.',
      uso='Rua, praça, pátio e folhas.',
      txt=['Quem varre rua em boa parte da Ásia usa uma vassoura grande de galhos de bambu: leve, barata e boa para folha e terra. O passo a passo do Baidu Jingyan é curto: tirar os galhos de um bambu grosso, esperar as folhas caírem e amarrar em gomos com arame.'],
      fun='O British Museum guarda uma vassoura de cana achada em Dunhuang, na província de Gansu, da dinastia Han (206 a.C. a 220 d.C.). São uns dois mil anos, e a amarração continua lá.',
      imgs=[('cn-bambu', 'Vassouras de bambu numa exposição no Central Market de Hong Kong.'),
            ('cn-han', 'Vassoura de cana da dinastia Han, achada em Dunhuang (Gansu), no British Museum.')],
      vids=[('LUg6twaHrDk', 'O fabricante de vassouras de bambu que não teme a concorrência (Taiwan)', 'Formosa English News')],
      links=[('/catalogo/vassoura-de-bambu', 'Vassoura de bambu no catálogo'), ('/mundo/china', 'A vassoura na China'), ('/quem-varre-a-grande-muralha', 'Quem varre a Grande Muralha')],
      fontes=[('Baidu Jingyan, como fazer uma vassoura de bambu', 'https://jingyan.baidu.com/article/fdffd1f8e80ef8b3e98ca1f0.html'),
              ('British Museum (via Wikimedia Commons), vassoura da dinastia Han', 'https://commons.wikimedia.org/wiki/File:Broom_Han_Dynasty_British_Museum_MAS.776.jpg')]),
 dict(id='choi-dot', h2='Vietnã: chổi đót', onde='Vietnã',
      feita='Panículas do capim đót, ou chít (Thysanolaena latifolia), cortadas ainda verdes e secas ao sol.',
      uso='Chão de dentro. Para a rua existe a chổi tre, de bambu.',
      txt=['Corta-se a panícula do đót quando ainda está nova, verde e sem flor, e seca-se ao sol. Uma boa chổi đót dura de 3 a 5 meses.',
           'A chổi rơm, de palha de arroz glutinoso (mais dura e dourada que a do arroz comum), está sumindo: com a colheitadeira no campo, a palha fica por lá e é queimada.'],
      fun='O capim da chổi đót é do mesmo gênero (Thysanolaena) do capim da phool jhadu indiana. Duas vassouras a milhares de quilômetros de distância, da mesma família de planta.',
      imgs=[('vn-hue', 'Vassoura no palácio Càn Thành, na Cidadela de Huế.'),
            ('vn-gari', 'Varredora com vassoura numa rua do Vietnã.')],
      vids=[('opxgvJBGewk', 'O ofício da chổi đót, em Nha Trang', 'AmazingNhaTrang'), ('avPAgcDYBMY', 'Como se faz a vassoura tradicional de casa', 'Bông May')],
      links=[('/catalogo/choi-dot', 'Chổi đót no catálogo'), ('/mundo/vietna', 'A vassoura no Vietnã')],
      fontes=[('Wikipédia (vi), Chổi', 'https://vi.wikipedia.org/wiki/Ch%E1%BB%95i')]),
 dict(id='venik', h2='Rússia: venik, golik e o venik da banya', onde='Rússia (e Ucrânia, Finlândia)',
      feita='Venik: feixe curto de sorgo ou de galhos. Golik: galhos sem folha. Venik de banya: ramos de bétula, carvalho ou eucalipto, com folhas.',
      uso='Venik e golik: varrer. Venik de banya: calor e massagem na sauna russa.',
      txt=['Venik é a vassoura curta, sem cabo. Se é de galhos pelados, sem folha nenhuma, tem nome próprio: golik.',
           'E existe o venik que não varre nada: o da banya, a sauna russa. Com ramos de bétula, carvalho ou eucalipto, ele bate de leve na pele e empurra o calor. Tem quem congele o venik no verão, com folha fresca, para descongelar na hora do banho.'],
      fun='O venik tinha fama dupla: era esconderijo do domovoi, o espírito da casa, e também amuleto. Em vez de ir para o lixo, o velho era queimado na Maslenitsa. Em Savran, na Ucrânia, há um venik de 6 metros, tido como o maior monumento de vassoura do mundo.',
      imgs=[('ru-venik', 'Venik russo: curto e sem cabo.'),
            ('ru-banya', 'Veniks de bétula para a banya.'),
            ('ru-moscou', 'Ferramentas de um zelador em Moscou.')],
      vids=[('Cl0yDKkJCGk', 'Como amarrar veniks de bétula para a banya', 'Step_to_step_')],
      links=[('/catalogo/venik', 'Venik no catálogo'), ('/mundo/russia', 'A vassoura na Rússia')],
      fontes=[('Wikipedia, Besom (seção Rússia e Ucrânia)', 'https://en.wikipedia.org/wiki/Besom'), ('Wikipédia (ru), Голик', 'https://ru.wikipedia.org/wiki/%D0%93%D0%BE%D0%BB%D0%B8%D0%BA'),
              ('Wikipedia, Banya (sauna)', 'https://en.wikipedia.org/wiki/Banya_(sauna)')]),
 dict(id='ssari', h2='Coreia: bitjaru e ssari-bi', onde='Coreia do Sul',
      feita='Ramos de ssari (Lespedeza, um arbusto de flor roxa) para a de quintal. Também palha, pelo e fibra sintética.',
      uso='Ssari-bi: pátio, quintal e neve. As macias, dentro de casa.',
      txt=['A ssari-bi é um leque duro de ramos de ssari, feito para o pátio de terra do hanok, a casa tradicional. Para dentro de casa há bitjaru de palha, de pelo e de fibra sintética.'],
      fun='Bitjaru era, no começo, só o cabo: a vassoura em si se chamava bi. Com o tempo, o nome do cabo engoliu a vassoura inteira. E a Wikipédia coreana avisa: vassoura dura na rua de madrugada é poluição sonora para a vizinhança.',
      imgs=[('kr-hanok', 'Vassouras empilhadas num hanok, a casa tradicional coreana.')],
      vids=[('tp4Lbjv9QIE', 'Fazendo uma ssari-bi, a vassoura de antigamente', 'e신선농장 (Hongcheon)'), ('iFqDr858V2E', 'A vassoura de flor de junco (série Memória de mil anos)', 'EBS Documentary')],
      links=[('/catalogo/bitjaru', 'Bitjaru no catálogo'), ('/mundo/coreia-do-sul', 'A vassoura na Coreia do Sul')],
      fontes=[('Wikipédia (ko), 비 (빗자루)', 'https://ko.wikipedia.org/wiki/%EB%B9%97%EC%9E%90%EB%A3%A8')]),
 dict(id='saggina', h2='Itália: scopa di saggina', onde='Itália',
      feita='Saggina, o sorgo-vassoura, seca, limpa e amarrada. Na Toscana, a vassoura também se chama granata.',
      uso='Casa e pátio. Na Sicília, até forno a lenha.',
      txt=['A scopa di saggina é a prima italiana da nossa vassoura de palha. Em Capannori, perto de Lucca, a TV local foi atrás do “último artesão das granate”; no Vêneto, um canal de ofícios antigos filmou a limpeza da saggina, a etapa antes de amarrar.'],
      fun='Na Sicília existe até vassoura própria para o forno a lenha, como a da foto abaixo. Pão e pizza agradecem.',
      imgs=[('it-forno', 'Vassoura siciliana para forno a lenha.')],
      vids=[('G5AQvKBRR64', 'Capannori, o último artesão das granate', 'NoiTv Lucca'), ('xIAhAv1neC8', 'A limpeza da saggina', 'Vecchi mestieri, Faustino Lorenzetto')],
      links=[('/catalogo/scopa-di-saggina', 'Scopa di saggina no catálogo'), ('/mundo/italia', 'A vassoura na Itália')],
      fontes=[('NoiTv Lucca, Capannori, l’ultimo artigiano delle granate', 'https://www.youtube.com/watch?v=G5AQvKBRR64')]),
 dict(id='mollah-hassan', h2='Irã: a aldeia que vive de tecer vassoura', onde='Irã: Khorasan do Norte',
      feita='Uma planta que lá chamam de painço (millet), cultivada, seca e tecida à mão.',
      uso='Varrer casa e pátio.',
      txt=['Na aldeia de Mollah Hassan, no condado de Maneh e Samalqan, no Khorasan do Norte, a vassoura de mão segue firme apesar das industriais. Planta-se, colhe-se, seca-se e tece-se à mão, do jeito dos avós.'],
      fun='Segundo a agência de notícias Mehr, que fotografou a aldeia, cerca de 70% dos moradores trabalham com vassoura.',
      imgs=[('ir-tecendo', 'Artesãos tecendo vassouras em Mollah Hassan.'),
            ('ir-campo', 'Trabalho com a planta da vassoura em Mollah Hassan.')],
      vids=[], links=[('/mapa-das-vassouras', 'Mapa das vassouras')],
      fontes=[('Mehr News Agency (via Wikimedia Commons), a arte de tecer vassouras em Mollah Hassan', 'https://commons.wikimedia.org/wiki/File:The_traditional_art_of_%22broom_weaving%22_in_the_village_of_Mollah_Hassan_19_Mehr.jpg')]),
]

# catálogo e páginas de país que ganham link para cá (âncora da seção)
CATALOG_LINKS = {}
MUNDO_LINKS = {}
for _e in E:
    for _h, _ in _e['links']:
        if _h.startswith('/catalogo/'): CATALOG_LINKS.setdefault(_h[10:], _e['id'])
        if _h.startswith('/mundo/'): MUNDO_LINKS.setdefault(_h[7:], _e['id'])


def _fig(k, cap):
    m = IMGS.get(k)
    if not m: return ''          # tirada do manifesto (pedido de remoção): some da página
    src = m['file']; ss = (f' srcset="{m["small"]} 640w, {src} {m["w"]}w" sizes="(min-width: 900px) 340px, 100vw"' if m.get('small') else '')
    cred = (f'<span class="vr-cred">Foto: {esc(m["author"] or "autor não informado")} · {esc(m["license"])} · '
            f'<a href="{esc(m["source_page"])}" rel="nofollow noopener" target="_blank">fonte: {esc(m["site"])}</a></span>')
    return (f'<figure class="media vr-fig"><img src="{src}"{ss} width="{m["w"]}" height="{m["h"]}" alt="{esc(cap)}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(cap)} {cred}</figcaption></figure>')


def _yt(vid, title, channel):
    return (f'<figure class="yt"><a class="yt__play" href="https://www.youtube.com/watch?v={vid}" data-yt="{vid}" data-title="{esc(title)}" '
            f'aria-label="Assistir ao vídeo: {esc(title)} ({esc(channel)}, YouTube)" target="_blank" rel="noopener">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" width="480" height="360" alt="" loading="lazy" decoding="async">'
            '<span class="yt__btn" aria-hidden="true"><svg viewBox="0 0 24 24" width="28" height="28"><path d="M8 5v14l11-7z"/></svg></span></a>'
            f'<figcaption>Vídeo: {esc(title)}. <span class="vr-cred">Canal {esc(channel)}, no YouTube. Toca aqui mesmo, só depois do toque.</span></figcaption></figure>')


def _sec(e):
    h = f'<h2 id="{e["id"]}">{esc(e["h2"])}</h2>'
    h += (f'<dl class="facts vr-facts"><div><dt>Onde</dt><dd>{esc(e["onde"])}</dd></div><div><dt>Feita de</dt><dd>{esc(e["feita"])}</dd></div>'
          f'<div><dt>Serve para</dt><dd>{esc(e["uso"])}</dd></div></dl>')
    h += ''.join(f'<p>{esc(t)}</p>' for t in e['txt'])
    h += f'<aside class="vr-fun"><strong>Curiosidade.</strong> {esc(e["fun"])}</aside>'
    figs = ''.join(_fig(k, c) for k, c in e['imgs'])
    if figs: h += f'<div class="vr-gal">{figs}</div>'
    if e['vids']: h += '<div class="vr-vids">' + ''.join(_yt(*v) for v in e['vids']) + '</div>'
    if e['links']: h += '<p class="vr-links">No site: ' + ' · '.join(f'<a href="{a}">{esc(t)}</a>' for a, t in e['links']) + '.</p>'
    return h


def _credits():
    used = [(k, c) for e in E for k, c in e['imgs'] if k in IMGS]
    li = ''.join(f'<li>{esc(c)} Foto: {esc(IMGS[k]["author"] or "autor não informado")}, {esc(IMGS[k]["license"])}, '
                 f'<a href="{esc(IMGS[k]["source_page"])}" rel="nofollow noopener">{esc(IMGS[k]["site"])}</a>.</li>' for k, c in used)
    nv = sum(len(e['vids']) for e in E)
    return ('<h2 id="creditos">Créditos das fotos e dos vídeos</h2>'
            f'<p>As {len(used)} fotos desta página vieram de outros sites e foram copiadas para cá com o crédito de quem fotografou e o link da página original. '
            f'Os {nv} vídeos continuam nos canais de quem os publicou: o player é o do YouTube, em modo youtube-nocookie, e só carrega quando você toca.</p>'
            '<aside class="aviso" role="note"><p><strong>É seu e quer que tire?</strong> Escreva para <a href="mailto:contato@vassoura.com.br">contato@vassoura.com.br</a> '
            'com o link da imagem ou do vídeo. A gente tira, sem discussão.</p></aside>'
            f'<details class="vr-credlist"><summary>Ver a lista de fotos com autor e licença</summary><ol>{li}</ol></details>')


N = len(E)
_intro = ('<p>Este site já contava, em texto, como se varre em 16 países. Faltava ver. Aqui estão as vassouras de verdade: fotos e vídeos de quem faz e de quem usa, '
          'achados internet afora, de feira nigeriana a santuário japonês. Toda foto desta página foi tirada por alguém de verdade, com câmera na mão, e traz o crédito e o link de onde veio.</p>'
          f'<p>São {N} tradições, cada uma com do que é feita, para que serve e uma curiosidade com fonte. Para os detalhes de cada país, veja <a href="/vassouras-do-mundo">Vassouras pelo mundo</a>; '
          'para a ficha técnica de cada tipo, o <a href="/catalogo">catálogo</a>.</p>')

HTML = _intro + ''.join(_sec(e) for e in E) + _credits()
FONTES = []
for _e in E:
    for _f in _e['fontes']:
        if _f not in FONTES: FONTES.append(_f)

FAQ = [('Quais são as vassouras tradicionais mais conhecidas do mundo?',
        'Entre as mais conhecidas estão a piaçava brasileira, a shuro-bōki e a Edo-bōki japonesas, a jhadu indiana, a igbale nigeriana, a vassoura achatada dos Shakers, o besom inglês, a escoba de popote mexicana, a walis tingting filipina, a vassoura de bambu chinesa, a chổi đót vietnamita e o venik russo.'),
       ('Qual vassoura tradicional dura mais?',
        'Entre as desta página, a shuro-bōki japonesa de fios escolhidos à mão, o hon-onike-bōki: segundo os artesãos de Wakayama, dura de 15 a 20 anos com conserto.'),
       ('As fotos desta página são reais?',
        'Sim. São fotos tiradas por pessoas de verdade, publicadas em outros sites, com crédito e link sob cada uma. Quem for dono de uma imagem e quiser que ela saia pode escrever para contato@vassoura.com.br.')]

PAGE = dict(path=PATH, parent=('Vassouras pelo mundo', '/vassouras-do-mundo'), crumb='Vassouras de verdade', img='edo-hoki', order=60, foot='Curiosidades',
            title=f'Vassouras de verdade pelo mundo: fotos e vídeos de {N} tradições',
            h1='Vassouras de verdade pelo mundo',
            desc=f'{N} vassouras tradicionais com fotos e vídeos reais: piaçava, shuro-bōki, Edo-bōki, jhadu, igbale, Shaker, besom, popote, walis tingting, bambu chinês, chổi đót, venik, ssari-bi, saggina e as tecedeiras do Irã.',
            lead='Fotos e vídeos de quem faz e de quem usa, do quintal baiano ao santuário japonês. Do que cada uma é feita, para que serve e uma curiosidade com fonte.',
            meta='Vassouras pelo mundo', html=HTML, faq=FAQ, fontes=FONTES,
            scripts='<script src="/js/yt-facade.js" defer></script>')
