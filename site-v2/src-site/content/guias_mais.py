from content.mundo import SRC
from content.paginas_cultura import X
G3 = {}
ELGIN = ("Elgin, Manual de instalação de módulos solares", "https://content.elgin.com.br/assets/arquivos/ELGIN_Manual_de_Instalacao_Modulos_Solares_V2.pdf")
JASOLAR = ("JA Solar Brasil, Limpeza de módulos fotovoltaicos", "https://jasolarbrasil.com.br/?p=347")
KOMECO = ("Komeco, Manual do módulo fotovoltaico", "https://www.komeco.com.br/arquivos/manuais/fotovoltaico/modulo/manual-modulo-fotovoltaico.pdf")
CSI = ("Canadian Solar, Installation manual of standard solar modules", "https://www.canadiansolar.com/wp-content/uploads/2020/08/Installation_Manual_of_Standard_Solar_Modules_eu.pdf")
IAC = ("IAC, Sorgo-vassoura", "https://www.iac.sp.gov.br/")

G3["vassoura-para-placa-solar"] = dict(
 h1="Vassoura para lavar placa solar",
 title="Vassoura para lavar placa solar: qual usar e como lavar sem estragar",
 desc="Qual vassoura usar para lavar placa solar, segundo os manuais dos fabricantes de módulos: escova de cerdas macias, água limpa, sabão neutro, horário certo e o que nunca usar.",
 card="Cerdas macias, água limpa e o horário certo, segundo os manuais dos módulos.",
 lead="Cerdas macias, água limpa e de manhã cedo ou no fim da tarde. É o que dizem os manuais dos fabricantes de módulos.",
 img="macro-pelo",
 html="""
<p>“Vassoura para lavar placa solar” é uma das buscas mais completadas sobre vassoura no Brasil. A resposta está nos manuais dos fabricantes de módulos fotovoltaicos, que concordam no essencial: <strong>escova ou vassoura de cerdas macias, água limpa e nada abrasivo</strong>.</p>
{{fig:macro-pelo|Cerdas finas e macias vistas de perto.}}
<h2 id="qual">Qual vassoura usar</h2>
<ul><li><strong>Cerdas macias</strong>, de pelo sintético ou escova de lavar carro. Nada de piaçava, nylon duro ou vassoura de rua: riscam o vidro e a moldura.</li><li><strong>Cabo extensível</strong>, para lavar de baixo ou de um lugar seguro, sem subir no telhado sem equipamento.</li><li>Uma base que não seja de metal exposto, para não bater e lascar o vidro.</li></ul>
<h2 id="como">Como lavar</h2>
<ol><li>Lave de <strong>manhã cedo ou no fim da tarde</strong>, com o módulo frio: água fria no vidro quente pode causar choque térmico.</li><li>Molhe primeiro para soltar a poeira.</li><li>Passe a vassoura macia com água limpa; se precisar, com um pouco de sabão neutro.</li><li>Enxágue bem para não deixar resíduo.</li></ol>
<h2 id="nunca">O que não usar</h2>
<ul><li>Escova abrasiva, palha de aço, lâmina ou espátula.</li><li>Produtos ácidos, alcalinos ou solventes.</li><li>Lavadora de alta pressão, quando o manual do seu modelo não permitir.</li><li>Pisar ou apoiar o corpo nos módulos.</li></ul>
<p>Evite molhar diretamente cabos e conectores, e siga sempre o manual do fabricante do seu módulo, que pode ter regras próprias e condições de garantia.</p>
<h2 id="seguranca">Segurança</h2>
<p>Se o telhado é alto ou inclinado, use o cabo extensível do chão ou chame um profissional com equipamento de altura.</p>
""",
 faq=[("Posso usar vassoura de piaçava na placa solar?","Não. Fibras duras riscam o vidro; os fabricantes indicam cerdas macias."),
      ("Qual o melhor horário para lavar a placa solar?","De manhã cedo ou no fim da tarde, com o módulo frio, para evitar choque térmico."),
      ("Pode usar detergente na placa solar?","Os manuais aceitam água limpa e, se necessário, sabão neutro. Nada ácido, alcalino ou solvente.")],
 fontes=[ELGIN, JASOLAR, KOMECO, CSI, SRC['autocomplete']])

G3["vassoura-de-cabo-curto-ou-longo"] = dict(
 h1="Vassoura de cabo curto ou de cabo longo?",
 title="Vassoura de cabo curto ou longo: o tamanho certo e como o mundo varre",
 desc="Qual o comprimento certo do cabo da vassoura, por que tantas vassouras da Ásia e da África são curtas e como escolher: a regra dos fabricantes japoneses e a física da alavanca.",
 card="O comprimento certo do cabo, e por que meio mundo varre com vassoura curta.",
 lead="O cabo certo é o que deixa varrer sem curvar as costas. E meio mundo varre com vassoura curta por tradição, não por engano.",
 img="vassoura-curta-longa",
 html="""
<p>No Brasil, a vassoura doméstica tem cabo longo, quase sempre de rosca universal. Em boa parte do mundo, a vassoura tradicional de dentro de casa é curta.</p>
{{fig:vassoura-curta-longa|Vassoura curta de feixe e vassoura de cabo longo, lado a lado.}}
<h2 id="tamanho">O comprimento certo</h2>
<p>A fabricante japonesa Azuma orienta escolher pelo jeito de varrer:</p>
<ul><li><strong>120 cm ou mais</strong> (cabo longo): para varrer em pé, com as duas mãos.</li><li><strong>Cerca de 90 cm</strong> (cabo médio): para varrer sem curvar as costas, em espaços menores.</li><li><strong>Cerca de 70 cm</strong> (cabo curto): para uma mão, em lugares estreitos, mesas e cantos.</li></ul>
<p>No Brasil, os cabos costumam ter 1,20 m ou 1,50 m. Em pé, um bom teste é o cabo chegar perto do queixo de quem varre. Veja <a href="/guias/cabo-de-vassoura">cabo de vassoura</a>.</p>
<h2 id="alavanca">Por que o cabo importa</h2>
<p>A vassoura funciona como uma alavanca de terceira classe: a mão de cima é o apoio, a de baixo faz a força e a base é a carga. Com um cabo curto demais, a pessoa curva as costas; com um longo demais, perde controle da ponta. Veja o <a href="/laboratorio">Laboratório</a>.</p>
<h2 id="mundo">Quem varre com vassoura curta</h2>
<ul><li><strong>Índia:</strong> a jhaadu é um feixe curto, usado curvado. <a href="/mundo/india">Índia</a></li><li><strong>Nigéria:</strong> a igbale, de nervuras de palmeira, não tem cabo. <a href="/mundo/nigeria">Nigéria</a></li><li><strong>Coreia:</strong> as vassouras de planta são curtas. <a href="/mundo/coreia-do-sul">Coreia</a></li><li><strong>Rússia:</strong> o vénik é curto; a metlá, de rua, é longa. <a href="/mundo/russia">Rússia</a></li><li><strong>Japão:</strong> tem as três, curta, média e longa, cada uma para um lugar. <a href="/mundo/japao">Japão</a></li><li><strong>Filipinas:</strong> a walis tingting não tem cabo. <a href="/mundo/filipinas">Filipinas</a></li></ul>
{{fig:africa-vassoura-curta|Vassoura curta de nervuras de palmeira num pátio de terra varrida.}}
<h2 id="escolher">Qual escolher</h2>
<p>Para a casa toda, cabo longo. Para mesa, escada, carro e cantos, uma vassourinha de mão com pá. Quem tem dor nas costas deve preferir o cabo longo, que permite varrer em pé.</p>
""",
 faq=[("Qual o tamanho certo do cabo da vassoura?","Para varrer em pé, 120 cm ou mais; em pé, o cabo deve chegar perto do queixo. Cabos de cerca de 70 cm são para uma mão e lugares estreitos."),
      ("Por que as vassouras indianas não têm cabo?","A jhaadu tradicional é um feixe curto, usado curvado, como em outras partes da Ásia e da África.")],
 fontes=[SRC['azuma'], X['ck12'], SRC['hackney'], SRC['encykorea'], SRC['ru-venik'], SRC['walis']])

G3["como-guardar-vassoura"] = dict(
 h1="Como guardar a vassoura",
 title="Como guardar a vassoura: pendurada, sem apoiar nas cerdas, até em apartamento",
 desc="Como guardar a vassoura para as cerdas não entortarem: pendurada, com as cerdas livres, seca e longe do sol forte. Ideias para apartamento pequeno, área de serviço e atrás da porta.",
 card="Pendurada, com as cerdas livres: o jeito que os Shakers já usavam.",
 lead="Pendurada, com as cerdas livres. É assim que a vassoura dura mais, e era assim que os Shakers guardavam as suas.",
 img="guardar-pendurada",
 html="""
<p>O maior inimigo da vassoura é ficar <strong>apoiada nas cerdas</strong>. O peso do cabo entorta a fibra, e a vassoura passa a varrer torto. A regra é a mesma para nylon, pelo, piaçava e palha.</p>
{{fig:guardar-pendurada|Vassoura pendurada num gancho na área de serviço.}}
<h2 id="pendurada">Pendurada</h2>
<p>Pendure pelo furo da ponteira do cabo ou num suporte de parede que prende o cabo. Os Shakers, que inventaram a vassoura achatada, já penduravam as vassouras nas paredes quando não estavam em uso.</p>
{{fig:shaker-oficina|Vassouras penduradas num cabideiro de pinos.}}
<h2 id="sem-gancho">Sem gancho</h2>
<p>Se não dá para pendurar, guarde <strong>de cabeça para cima</strong>, com o cabo no chão e as cerdas para o alto, ou deitada. Nunca de pé apoiada nas cerdas.</p>
<h2 id="apartamento">Em apartamento pequeno</h2>
<ul><li>Suportes de parede que prendem vários cabos na área de serviço.</li><li>Ganchos atrás da porta da lavanderia.</li><li>Um armário estreito vertical para vassoura, rodo e pá.</li><li>Uma vassoura só de cabo extensível ou de cabos que se separam, se o espaço for mínimo.</li></ul>
<h2 id="molhada">Depois de lavar</h2>
<p>Deixe secar <strong>pendurada ou de cabeça para baixo</strong>, à sombra ou em lugar arejado, antes de guardar. Guardada molhada num armário fechado, a fibra natural pode mofar. Veja <a href="/guias/como-limpar-vassoura">como limpar a vassoura</a>.</p>
{{fig:secando-sol|Vassoura lavada secando de cabeça para baixo.}}
<h2 id="mundo">E no resto do mundo</h2>
<p>No Japão, guardar a vassoura (<em>ほうき 収納</em>) é uma das buscas mais completadas sobre o assunto; na China, a pergunta é onde guardá-la segundo o fengshui; na Índia, onde e como deixá-la, pelas regras ligadas a Lakshmi. Veja <a href="/o-que-o-mundo-pergunta">O que o mundo pergunta</a>.</p>
""",
 faq=[("Qual a forma certa de guardar a vassoura?","Pendurada, com as cerdas livres. Sem gancho, de cabeça para cima ou deitada, nunca apoiada nas cerdas."),
      ("Pode guardar a vassoura molhada?","Não. Deixe secar pendurada ou de cabeça para baixo, em lugar arejado.")],
 fontes=[X['tatter'], SRC['nysm'], SRC['autocomplete']])

G3["vassoura-de-palha-de-sorgo"] = dict(
 h1="Vassoura de palha de sorgo",
 title="Vassoura de palha: o sorgo-vassoura, de Hadley ao Brasil",
 desc="O que é a vassoura de palha, feita de sorgo-vassoura: de onde vem a planta, como a vassoura é costurada, a história de Hadley e dos Shakers, a scopa di saggina, a escoba de mijo e quando usar.",
 card="A planta, a costura, a história e quando usar a vassoura de palha.",
 lead="A vassoura de palha é de sorgo-vassoura, uma planta cultivada só para isso. A mesma fibra é a scopa di saggina, a escoba de mijo e o broomcorn.",
 img="vassoura-de-palha",
 html="""
<p>A vassoura de palha brasileira não é de palha de milho nem de trigo: é feita das panículas secas do <strong>sorgo-vassoura</strong> (<i>Sorghum bicolor</i>), uma variedade cultivada pelas hastes longas e não pelos grãos.</p>
{{fig:sorgo-colheita|Plantação de sorgo-vassoura na colheita, com feixes cortados numa carroça.}}
<h2 id="nomes">Um sorgo, muitos nomes</h2>
<ul><li><strong>Broomcorn</strong> nos Estados Unidos, onde virou indústria em Hadley, em 1797.</li><li><strong>Saggina</strong> na Itália, a scopa di saggina do Piemonte e do Vêneto.</li><li><strong>Mijo</strong> no México, a escoba de mijo de 6, 7 ou 8 costuras.</li><li><strong>高粱</strong> na China, a vassoura trançada da Mongólia Interior.</li><li><strong>Kibi</strong> e hōkigusa no Japão, nas vassouras de Edo.</li></ul>
<h2 id="feita">Como é feita</h2>
<p>As panículas são colhidas, secas, limpas dos grãos e separadas por comprimento. São amarradas em volta do cabo com arame e, na vassoura achatada, prensadas e costuradas em fileiras, a técnica atribuída ao Shaker Theodore Bates. Veja <a href="/como-a-vassoura-e-feita">Como a vassoura é feita</a>.</p>
{{fig:fabrica-costura|Vassoura de palha sendo costurada numa prensa de madeira.}}
{{vid:fabrica-amarrando|Mãos amarrando palha de sorgo no cabo da vassoura.}}
<h2 id="usar">Quando usar</h2>
<ul><li><strong>Use:</strong> piso interno e varanda, cerâmica, cimento queimado, madeira rústica.</li><li><strong>Evite:</strong> água parada e lavagem frequente, que amolecem a fibra.</li></ul>
<p>Em fóruns de limpeza em inglês, quem prefere a palha à sintética cita as cerdas mais firmes, que não abrem na ponta nem prendem cabelo.</p>
<h2 id="cuidar">Como cuidar</h2>
<p>Pendure sempre. Se molhar, seque de cabeça para baixo, longe do sol forte. Quando a ponta gastar torta, apare com tesoura para alinhar.</p>
""",
 faq=[("Vassoura de palha é feita de quê?","De sorgo-vassoura, uma variedade de Sorghum bicolor cultivada pelas panículas longas."),
      ("Pode molhar a vassoura de palha?","Pode, mas não deixe de molho e seque de cabeça para baixo: a fibra amolece com água.")],
 fontes=[SRC['nobles'], SRC['nysm'], SRC['torino'], SRC['chinadaily'], SRC['kotobank-hoki'], X['reddit2'], SRC['autocomplete']])

G3["vassoura-de-curling"] = dict(
 h1="Para que serve a vassoura do curling",
 title="Vassoura do curling: por que os atletas varrem o gelo",
 desc="Para que serve a vassoura (escova) no curling: o atrito aquece e derrete uma camada fina do gelo, a pedra desliza mais e curva menos. As regras de equipamento da World Curling.",
 card="Atrito, uma película de água e as regras da World Curling.",
 lead="Varrer o gelo aquece a superfície, a pedra desliza mais longe e curva menos. É ciência, não superstição.",
 img="curling-gelo",
 html="""
<p>A busca “para que serve a vassoura no curling” aparece até no autocompletar de “pra que serve vassoura”. A resposta é física.</p>
{{fig:curling-gelo|Pedra de curling deslizando no gelo com escovas varrendo à frente.}}
<h2 id="atrito">Atrito e água</h2>
<p>Ao varrer à frente da pedra, o atrito aquece o gelo e derrete por um instante uma camada finíssima. Essa película reduz o atrito entre a pedra e o gelo: a pedra vai mais longe e curva menos.</p>
<h2 id="escova">Não é vassoura, é escova</h2>
<p>Antigamente, os jogadores usavam vassouras de palha. Hoje, as competições de elite usam escovas com cabeça plana, espuma e tecido de nylon. A World Curling exige cabeças aprovadas, com código de produto, e proíbe modificações e tecidos danificados que risquem o gelo.</p>
""",
 faq=[("Por que varrem o gelo no curling?","Para aquecer e derreter uma camada fina do gelo, que reduz o atrito: a pedra vai mais longe e curva menos."),
      ("A vassoura do curling é uma vassoura comum?","Não mais. Hoje são escovas com cabeça plana e tecido de nylon, com especificações da World Curling.")],
 fontes=[X['mcgill-curling'], X['pmc-curling'], X['wc-brushes']])
G3_ORDER = ['vassoura-de-cabo-curto-ou-longo','como-guardar-vassoura','vassoura-para-placa-solar','vassoura-de-palha-de-sorgo','vassoura-de-curling']
