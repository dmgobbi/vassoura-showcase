# New FAQ sections for /perguntas: (id, title, [(q, a_html)])
L = lambda u: f' <a href="{u}">Saiba mais</a>'
FAQ3 = [
 ('mundo', 'Vassouras pelo mundo', [
  ('Como é a vassoura japonesa?', 'A tradicional é a hōki, de sorgo (Edo-bōki) ou de fibra de palmeira shuro, em cabo curto, médio ou longo, cada um para um lugar da casa.' + L('/mundo/japao')),
  ('Por que a vassoura indiana não tem cabo?', 'A jhaadu é um feixe curto de capim, usado curvado. Na Índia ela também é ligada à deusa Lakshmi e comprada no Dhanteras.' + L('/mundo/india')),
  ('O que é walis tingting?', 'Vassoura filipina feita das nervuras das folhas do coqueiro, sem cabo, para quintal e terra.' + L('/mundo/filipinas')),
  ('Como se diz vassoura em outras línguas?', 'Escoba (espanhol), broom (inglês), balai (francês), Besen (alemão), scopa (italiano), hōki (japonês), sàozhou (chinês), bi (coreano), jhaadu (hindi), vénik (russo).' + L('/o-que-o-mundo-pergunta')),
  ('O que é um besom?', 'A vassoura inglesa de galhos de bétula ou urze amarrados num cabo, a mesma imagem da vassoura de bruxa.' + L('/mundo/reino-unido')),
  ('O que é a vassoura achatada?', 'A vassoura de sorgo costurada em forma plana, atribuída aos Shakers dos Estados Unidos, por volta de 1798.' + L('/catalogo/vassoura-shaker')),
  ('O que é um vénik?', 'Na Rússia, vénik é a vassoura curta de casa; também é o feixe de galhos usado na banya, a sauna russa. A vassoura de rua é a metlá.' + L('/mundo/russia')),
  ('Como é a vassoura mexicana?', 'A escoba de mijo, de sorgo, e a escobeta de raíz de zacatón, de raízes duras, usada para esfregar.' + L('/mundo/mexico')),
 ]),
 ('historia', 'História da vassoura', [
  ('Quem inventou a vassoura?', 'Ninguém em particular: feixes de galhos e capim são usados há milênios. Escovas de capim foram achadas na tumba egípcia de Meketre, de cerca de 1981–1975 a.C.' + L('/historia-da-vassoura')),
  ('De onde vem a palavra vassoura?', 'Do latim versoria, ligada ao verbo verrere, varrer. Escoba e scopa vêm de scopae, e broom vem de brōm, o nome de um arbusto em inglês antigo.' + L('/historia-da-vassoura')),
  ('Quem começou a fabricar vassouras de sorgo?', 'Levi Dickinson, em Hadley, Massachusetts, em 1797. A cidade virou o centro da indústria de vassouras dos Estados Unidos no século XIX.' + L('/historia-da-vassoura')),
  ('Quando surgiu a vassoura de plástico?', 'No século XX, com as fibras sintéticas como o nylon, que passaram a substituir as fibras naturais em boa parte das vassouras de casa.' + L('/como-a-vassoura-e-feita')),
 ]),
 ('tela', 'Vassouras no cinema e na TV', [
  ('Qual a primeira bruxa de vassoura no cinema?', 'Uma das primeiras registradas é a bruxa Carabosse, no curta La Fée Carabosse, de Georges Méliès, de 1906. O sueco Häxan, de 1922, já tinha dezenas de bruxas em vassouras.' + L('/vassouras-no-cinema')),
  ('Qual vassoura aparece em Fantasia?', 'O segmento O aprendiz de feiticeiro, de 1940, com a música de Paul Dukas (1897), baseada no poema de Goethe (1797).' + L('/vassouras-no-cinema#fantasia')),
  ('Quais são as vassouras de Harry Potter?', 'Harry ganha uma Nimbus 2000 na Pedra Filosofal e, no Prisioneiro de Azkaban, uma Firebolt dada pelo padrinho, Sirius Black.' + L('/vassouras-no-cinema#potter')),
  ('Kiki voa numa vassoura?', 'Sim. Em O serviço de entregas da Kiki, de 1989, baseado no livro de Eiko Kadono (1985), a bruxa de 13 anos voa na vassoura da mãe.' + L('/vassouras-no-cinema#kiki')),
  ('A Bela e a Fera tem vassoura?', 'Não como personagem. O objeto da criada é um espanador de penas, não uma vassoura.' + L('/vassouras-no-cinema')),
  ('Quem é a bruxa do Castelo Rá-Tim-Bum?', 'Morgana, interpretada por Rosi Campos, que dizia ter 5.999 anos. A série estreou na TV Cultura em maio de 1994.' + L('/vassouras-no-cinema#castelo')),
 ]),
 ('crencas-mundo', 'Superstições pelo mundo', [
  ('Vassoura atrás da porta existe em outros países?', 'Sim. A simpatia aparece no Brasil, nos países de língua espanhola (escoba detrás de la puerta) e no Japão, como sakasa-bōki, a vassoura de cabeça para baixo.' + L('/supersticoes-com-vassoura')),
  ('Por que não varrer no Ano-Novo chinês?', 'Pela tradição, varrer no primeiro dia do ano novo varreria a sorte para fora da casa. A faxina é feita antes.' + L('/mundo/china')),
  ('O que significa pular a vassoura?', 'Um costume de casamento registrado entre afro-americanos e em partes do Reino Unido, em que os noivos pulam uma vassoura juntos.' + L('/supersticoes-com-vassoura')),
  ('Por que a vassoura é ligada à sorte na Índia?', 'Ela é associada a Lakshmi, a deusa da prosperidade. Comprar vassoura no Dhanteras é tradição, e não se deve pisar nela.' + L('/mundo/india')),
  ('Sonhar com vassoura significa alguma coisa?', 'Não existe base científica para interpretar sonhos com vassoura. As interpretações que circulam são crença popular.' + L('/supersticoes-com-vassoura')),
  ('Por que o cometa é chamado de estrela-vassoura?', 'Em japonês (hōkiboshi) e em chinês (sàozhouxīng), o cometa é a estrela-vassoura, pela cauda que lembra uma vassoura.' + L('/supersticoes-com-vassoura')),
 ]),
 ('ciencia', 'Ciência da vassoura', [
  ('Por que a vassoura levanta poeira?', 'Cerdas duras e passadas rápidas lançam no ar a poeira fina. Cerdas finas e macias, com movimentos curtos, mantêm o pó no chão.' + L('/laboratorio')),
  ('O que são cerdas de ponta aberta?', 'Cerdas sintéticas com a ponta desfiada (flagged), que pegam poeira fina melhor. As de ponta inteira são mais firmes e soltam menos fios.' + L('/laboratorio#pontas')),
  ('A vassoura é uma alavanca?', 'Sim, de terceira classe: a mão de cima é o apoio, a de baixo faz a força e a base é a carga.' + L('/guias/vassoura-de-cabo-curto-ou-longo#alavanca')),
  ('Para que serve a vassoura no curling?', 'Varrer aquece e derrete uma camada fina do gelo, a pedra vai mais longe e curva menos.' + L('/guias/vassoura-de-curling')),
  ('O que é vassoura de fogo?', 'Não é vassoura de varrer: é o nome popular de um lança-chamas usado no controle de plantas daninhas.' + L('https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/433190/1/CUsersPiazzonDocuments17245.pdf')),
  ('Pode usar vassoura em placa solar?', 'Só de cerdas macias, com água limpa, de manhã cedo ou no fim da tarde, segundo os manuais dos fabricantes.' + L('/guias/vassoura-para-placa-solar')),
 ]),
]
