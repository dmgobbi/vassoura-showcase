from vsite.config import RESEARCH
# Páginas da rodada 4
import content.paginas_cultura as r3_pages
from content.mundo import SRC
from content.fontes_curiosidades import X4
SRC.update(X4)
def F(*k): return [SRC[x] for x in k]
P4 = {}

# ------------------------------------------------------------------ BIG BANG
P4["do-big-bang-a-vassoura"] = dict(
 h1="Do Big Bang à vassoura", crumb="Do Big Bang à vassoura", story=True,
 title="Do Big Bang à vassoura: a história do átomo de carbono que virou cerda",
 desc="Uma história em rolagem, com fontes: o carbono feito dentro das estrelas, a Terra de 4,54 bilhões de anos, a celulose e a lignina das plantas, o sorgo, a piaçava, as primeiras ferramentas e, no fim, a vassoura.",
 lead="Role a página. São 13,8 bilhões de anos de física, química e biologia para chegar a um objeto que fica atrás da porta.",
 img="bb-vassoura-estrelas",
 html="""
<div class="story" data-story>
<p class="story__clock" aria-hidden="true"><span data-clock>13,8 bilhões de anos atrás</span></p>
<section class="story-step" data-era="cosmos" data-label="13,8 bilhões de anos atrás">
<h2 id="big-bang">1. Um começo quente e sem carbono</h2>
<p>O universo tem cerca de <b>13,8 bilhões de anos</b>, segundo as medições da sonda WMAP, da NASA. Nos primeiros minutos, a física só deu conta de fabricar os elementos mais leves: hidrogênio, hélio e um pouco de lítio. Nenhum átomo de carbono. Nenhuma vassoura à vista.</p>
{{vid:bb-bigbang|Luz e gás se espalhando no universo primitivo.}}
{{fig:bb-bigbang|O universo primitivo.}}
</section>
<section class="story-step" data-era="estrela" data-label="Dentro das estrelas">
<h2 id="estrelas">2. A fábrica de carbono fica dentro das estrelas</h2>
<p>O carbono de cada cerda foi feito num forno estelar. Quando uma estrela gigante esgota o hidrogênio do núcleo e chega a cerca de <b>100 milhões de kelvins</b>, três núcleos de hélio se fundem num núcleo de carbono: é o <b>processo triplo-alfa</b>, descrito no livro aberto de astronomia da OpenStax.</p>
{{fig:bb-gigante-vermelha|Uma estrela gigante vermelha.}}
</section>
<section class="story-step" data-era="supernova" data-label="Explosões e ventos estelares">
<h2 id="supernova">3. Espalhando a matéria-prima</h2>
<p>Ventos de estrelas velhas e explosões de supernovas devolvem esse carbono, junto com oxigênio e outros elementos, ao gás entre as estrelas, segundo o Cosmicopia, da NASA. Desse gás enriquecido nascem novas estrelas e planetas.</p>
{{vid:bb-supernova|Uma supernova se expandindo.}}
{{fig:bb-supernova|Os restos de uma supernova.}}
</section>
<section class="story-step" data-era="terra" data-label="4,54 bilhões de anos atrás">
<h2 id="terra">4. Nasce a Terra</h2>
<p>A Terra tem cerca de <b>4,54 bilhões de anos</b>, segundo o Serviço Geológico dos Estados Unidos (USGS). O carbono chegou junto, no material que formou o planeta.</p>
{{fig:bb-terra-jovem|A Terra jovem, com vulcões e oceanos.}}
</section>
<section class="story-step" data-era="vida" data-label="Vida microbiana">
<h2 id="vida">5. A vida aprende a fazer açúcar com luz</h2>
<p>Micróbios fotossintetizantes passam a usar a luz do Sol para juntar o carbono do gás carbônico em açúcares. Estruturas em camadas chamadas estromatólitos, que ainda se formam em alguns litorais, são o retrato dessa vida antiga.</p>
{{fig:bb-estromatolitos|Estromatólitos numa praia rasa ao amanhecer.}}
</section>
<section class="story-step" data-era="plantas" data-label="Cerca de 450 milhões de anos atrás">
<h2 id="plantas">6. As plantas saem da água e endurecem</h2>
<p>Para ficar de pé fora d’água, as plantas precisaram de reforço. A <b>lignina</b>, o polímero que torna a madeira rígida, surgiu com as plantas vasculares, há cerca de 450 milhões de anos, segundo uma revisão sobre a evolução da sua biossíntese.</p>
{{vid:bb-primeiras-plantas|Primeiras plantas terrestres numa margem úmida.}}
{{fig:bb-primeiras-plantas|Primeiras plantas terrestres.}}
</section>
<section class="story-step" data-era="celulose" data-label="A molécula da vassoura">
<h2 id="celulose">7. Celulose: o polímero mais abundante</h2>
<p>A celulose é uma longa corrente de moléculas de glicose ligadas em β(1→4). É o composto orgânico natural mais abundante do planeta, segundo a Britannica: cerca de 50% da madeira e 90% do algodão. Cerdas de piaçava, de sorgo e de capim, e o cabo de madeira, são feitos sobretudo de celulose, hemicelulose e lignina.</p>
{{fig:bb-celulose|Fibras vegetais vistas de muito perto.}}
</section>
<section class="story-step" data-era="fibras" data-label="As fibras da vassoura">
<h2 id="fibras">8. Piaçava, sorgo e madeira</h2>
<p>Três plantas resolvem quase tudo. O <b>sorgo</b> foi domesticado no leste do Sudão no quarto milênio antes de Cristo, segundo um estudo publicado na <i>Current Anthropology</i>; uma das suas variedades virou o sorgo-vassoura. A <b>piaçava</b> (<i>Attalea funifera</i>) é uma palmeira nativa do sul da Bahia, de onde vem a fibra da vassoura de quintal brasileira, segundo a Embrapa. E a <b>madeira</b> vira cabo.</p>
{{fig:bb-madeira-corte|Corte de um tronco com os anéis de crescimento.}}
</section>
<section class="story-step" data-era="humanos" data-label="3,3 milhões de anos atrás">
<h2 id="ferramentas">9. Alguém pega uma ferramenta</h2>
<p>As ferramentas de pedra mais antigas conhecidas, achadas em Lomekwi 3, no Quênia, têm cerca de <b>3,3 milhões de anos</b>, segundo um artigo da <i>Nature</i> de 2015. Galhos, capins e feixes não se preservam como pedra, então ninguém sabe quando alguém varreu pela primeira vez.</p>
{{fig:bb-pedra-lascada|Pedras lascadas sobre terra seca.}}
</section>
<section class="story-step" data-era="feixe" data-label="c. 1980 a.C.">
<h2 id="feixe">10. O feixe ganha nome e museu</h2>
<p>Entre as vassouras datadas mais antigas de coleções de museu estão as vassourinhas de capim da tumba de Meketre, no Egito, de cerca de 1981 a 1975 a.C., no Metropolitan Museum of Art. A história segue na <a href="/historia-da-vassoura">História da vassoura</a>.</p>
{{fig:bb-feixe-galhos|Mãos amarrando um feixe de capim com fibra, ao lado de uma fogueira.}}
</section>
<section class="story-step" data-era="vassoura" data-label="Hoje">
<h2 id="vassoura">11. E aqui está ela</h2>
<p>Átomos de carbono feitos em estrelas, presos em celulose por plantas, cortados e amarrados por pessoas. Hoje boa parte das vassouras brasileiras tem cerdas de plástico, que também são feitas de carbono, só que vindo do petróleo ou de garrafas PET recicladas. Veja <a href="/vassoura-passo-a-passo">como a vassoura é feita, passo a passo</a>.</p>
{{fig:bb-vassoura-estrelas|Uma vassoura sob um céu estrelado.}}
</section>
</div>
""",
 faq=[("De onde vem o carbono de uma vassoura?","De estrelas. O carbono se forma no núcleo de estrelas gigantes pelo processo triplo-alfa, a cerca de 100 milhões de kelvins, e é espalhado por ventos estelares e supernovas."),
      ("Do que é feita a fibra de uma vassoura natural?","Sobretudo de celulose, hemicelulose e lignina, os polímeros que formam a parede das células vegetais."),
      ("Quando surgiu a primeira vassoura?","Não se sabe. Galhos e capins raramente se preservam. As mais antigas datadas em museus são do Egito, de cerca de 1981 a 1975 a.C.")],
 fontes=F('nasa-wmap','openstax-astro','cosmicopia','usgs-age','lignin-evo','brit-cellulose','wiki-cellulose','sorghum-dom','embrapa-piacava','lomekwi','meketre'))

# ------------------------------------------------------------------ PASSO A PASSO
P4["vassoura-passo-a-passo"] = dict(
 h1="Como a vassoura é feita, passo a passo", crumb="Passo a passo", build=True,
 title="Como a vassoura é feita, passo a passo (animado)",
 desc="A fabricação de uma vassoura de plástico em sete passos animados: injeção da base, fio de PET reciclado, tufagem, aparo, cabo, rosca e embalagem. Com fontes e os números do IBGE.",
 lead="Role a página e veja a vassoura se montar. Cada passo tem a máquina, o material e a fonte.",
 img="fab-montagem",
 html="""
<p>Esta é a versão animada do guia <a href="/como-a-vassoura-e-feita">Como a vassoura é feita</a>, que traz os detalhes, os números do IBGE e a vassoura de piaçava. Aqui, a vassoura doméstica de plástico, a mais vendida no Brasil, em sete passos.</p>
<div class="build" data-build data-step="0">
<div class="build__visual" aria-hidden="true">
<svg viewBox="0 0 420 200" class="build__svg">
<g transform="translate(0 200) rotate(-90)">
<rect class="bp bp-1" x="40" y="300" width="120" height="34" rx="8"/>
<g class="bp bp-3"><path d="M44 334 L40 400 M54 334 L52 402 M64 334 L63 403 M74 334 L74 404 M84 334 L85 404 M94 334 L96 404 M104 334 L106 404 M114 334 L116 404 M124 334 L127 404 M134 334 L137 403 M144 334 L147 402 M154 334 L158 400"/></g>
<rect class="bp bp-4" x="38" y="392" width="124" height="12" rx="2"/>
<rect class="bp bp-5" x="94" y="30" width="12" height="272" rx="6"/>
<rect class="bp bp-6" x="90" y="282" width="20" height="22" rx="3"/>
<rect class="bp bp-7" x="20" y="16" width="160" height="396" rx="18"/>
<g class="bp bp-2"><circle cx="30" cy="250" r="6"/><circle cx="46" cy="262" r="5"/><circle cx="34" cy="276" r="4"/></g>
</g>
</svg>
<p class="build__label" data-build-label>Role para começar</p>
</div>
<ol class="build__steps">
<li class="build-step" data-step="1" data-label="1. Injeção da base"><h2 id="injecao">1. Injeção da base</h2><p>Grãos de polipropileno são derretidos e injetados num molde de aço que já tem os furos onde as cerdas vão entrar. A base sai pronta, num ciclo de máquina.</p>{{vid:fab-injecao|Uma injetora abrindo o molde de uma base de vassoura.}}{{fig:fab-injecao|Injetora e moldes de base de vassoura.}}</li>
<li class="build-step" data-step="2" data-label="2. O fio das cerdas"><h2 id="fio">2. O fio das cerdas</h2><p>Garrafas PET são lavadas, moídas em flocos, derretidas e puxadas em fios. Numa cooperativa do Recife, citada pelo Brasil de Fato, cerca de 20 garrafas viram uma vassoura. Outras fábricas usam polipropileno ou nylon virgem.</p>{{fig:fab-flocos-pet|Flocos de PET moído, prontos para virar fio.}}</li>
<li class="build-step" data-step="3" data-label="3. Tufagem"><h2 id="tufagem">3. Tufagem</h2><p>A máquina de tufar dobra um punhado de fios ao meio e crava cada tufo num furo da base com um grampo de metal ou plástico, centenas de vezes por minuto. O princípio está descrito em patentes de máquinas de escova como a US2653056.</p>{{fig:fabrica-tufagem|Máquina inserindo tufos de cerdas numa base de vassoura.}}</li>
<li class="build-step" data-step="4" data-label="4. Aparo e ponta"><h2 id="aparo">4. Aparo e ponta</h2><p>Lâminas igualam o comprimento das cerdas, às vezes em ângulo. Em algumas vassouras, as pontas são abertas (<i>flagged</i>) para segurar poeira fina; veja o <a href="/laboratorio">laboratório</a>.</p>{{fig:fab-aparar|Cerdas sendo aparadas por uma lâmina na linha de produção.}}</li>
<li class="build-step" data-step="5" data-label="5. O cabo"><h2 id="cabo">5. O cabo</h2><p>Cabos de madeira de reflorestamento são torneados, lixados e pintados ou plastificados; outros são tubos de aço ou alumínio revestidos. O IBGE registrou 85,5 milhões de cabos de madeira para vassouras e ferramentas produzidos no Brasil em 2024.</p>{{vid:fab-torno|Um torno girando um cabo de madeira.}}{{fig:fab-torno|Torno de madeira dando forma a um cabo.}}</li>
<li class="build-step" data-step="6" data-label="6. A rosca"><h2 id="rosca">6. A rosca</h2><p>A ponta do cabo recebe uma rosca de plástico, quase sempre a chamada rosca universal, que encaixa na base. É ela que permite trocar só o cabo ou só a vassoura; veja o guia do <a href="/guias/cabo-de-vassoura">cabo de vassoura</a>.</p>{{fig:fab-montagem|Bases e cabos sendo montados numa bancada.}}</li>
<li class="build-step" data-step="7" data-label="7. Embalagem e loja"><h2 id="embalagem">7. Embalagem e estoque</h2><p>Base e cabo vão juntos ou separados, embalados em plástico ou com etiqueta de papel, para o depósito e para o mercado. Em 2024, o IBGE contou 59,1 milhões de vassouras de qualquer material produzidas por 17 empresas industriais pesquisadas.</p>{{fig:fab-estoque|Vassouras empacotadas num depósito.}}</li>
</ol>
</div>
""",
 faq=[("Quantas garrafas PET são precisas para fazer uma vassoura?","Uma cooperativa do Recife citada pelo Brasil de Fato usa cerca de 20 garrafas por vassoura. O número varia com o tamanho e a densidade das cerdas."),
      ("O que é tufagem?","É o processo em que a máquina dobra um punhado de fios e crava cada tufo num furo da base com um grampo."),
      ("Quantas vassouras o Brasil fabrica por ano?","Em 2024, a pesquisa PIA-Produto do IBGE registrou 59,1 milhões de vassouras de qualquer material nas indústrias pesquisadas. Fábricas pequenas e cooperativas ficam fora.")],
 fontes=F('ibge10476','tufting-pat','iastate') + [("Brasil de Fato, Mulheres aliam sustentabilidade e geração de renda em fábrica de vassouras no Recife (2020)", "https://www.brasildefato.com.br/2020/08/05/mulheres-aliam-sustentabilidade-e-geracao-de-renda-em-fabrica-de-vassouras-no-recife/")])

# ------------------------------------------------------------------ CALORIAS
P4["quantas-calorias-tem-uma-vassoura"] = dict(
 h1="Quantas calorias tem uma vassoura?", crumb="Calorias de uma vassoura",
 title="Quantas calorias tem uma vassoura? (E por que não comer uma)",
 desc="Na bomba calorimétrica, a celulose libera cerca de 17,4 kJ por grama, perto de 416 kcal por 100 g. No corpo humano, quase nada: não temos enzima para digerir celulose. A conta, as fontes e o aviso: não coma vassoura.",
 lead="Resposta curta: muitas no laboratório, quase zero na barriga, e uma ida ao pronto-socorro de brinde. A conta completa, com fontes.",
 img="cal-calorimetro",
 html="""
<aside class="alert" role="note"><p class="alert__t">Não coma vassoura</p><p>Fibras, farpas, grampos de metal, plástico e tinta não são comida. Pedaços pontudos podem ficar presos ou furar o tubo digestivo. Se alguém engoliu um pedaço de vassoura, procure atendimento médico imediatamente e não provoque vômito. Em caso de engasgo com falta de ar, ligue 192 (SAMU).</p></aside>
<h2 id="bomba">A caloria de laboratório</h2>
<p>Caloria é uma medida de energia. O jeito clássico de medi-la é queimar a amostra numa <b>bomba calorimétrica</b>, uma câmara de aço com oxigênio mergulhada em água, e ver quanto a água esquenta. Por esse critério, a fibra de uma vassoura natural tem bastante energia:</p>
<div class="table-wrap"><table><caption>Calor de combustão, por grama seco</caption><thead><tr><th scope="col">Material</th><th scope="col">kJ/g</th><th scope="col">kcal por 100 g</th></tr></thead><tbody>
<tr><th scope="row">Celulose</th><td data-label="kJ/g">17,2 a 17,5</td><td data-label="kcal por 100 g">cerca de 416</td></tr>
<tr><th scope="row">Lignina</th><td data-label="kJ/g">25 a 26,7</td><td data-label="kcal por 100 g">cerca de 600 a 640</td></tr>
<tr><th scope="row">Madeira seca (folhosa a conífera)</th><td data-label="kJ/g">19,7 a 20,5</td><td data-label="kcal por 100 g">cerca de 470 a 490</td></tr>
</tbody></table></div>
<p>A conversão: 17,4 kJ ÷ 4,184 = 4,16 kcal por grama. Os valores vêm de revisões publicadas pela MDPI e pela Universidade Brigham Young e da tabela de poder calorífico de madeira da CF Nielsen.</p>
{{fig:cal-calorimetro|Uma bomba calorimétrica de laboratório.}}
<h2 id="exemplo">Um exemplo, só de conta</h2>
<p>Imagine uma vassoura cuja palha de sorgo seca pesasse 500 gramas, um número escolhido só para a conta. Como a palha é sobretudo celulose, hemicelulose e lignina, a bomba calorimétrica marcaria algo entre 2.000 e 2.400 kcal. Parece um dia inteiro de comida. Não é, como mostra a próxima parte.</p>
<h2 id="corpo">A caloria que o corpo aproveita: quase zero</h2>
<p>A celulose é uma corrente de glicose ligada em β(1→4). O ser humano não produz celulase, a enzima que quebra essa ligação, segundo o livro aberto de biologia da OpenStax. A fibra passa praticamente inteira; bactérias do intestino fermentam parte das fibras dos alimentos, e a FAO usa cerca de 2 kcal por grama só para fibra alimentar de comida. Palha seca, madeira, plástico e tinta não são alimento, e o corpo não tem como aproveitá-los.</p>
<p>Quem come celulose de verdade são animais com ajudantes: a vaca, com os micróbios do rúmen, o cavalo, com os do intestino grosso, e os cupins, com os protozoários que vivem dentro deles, segundo a Britannica.</p>
{{vid:cal-cupins|Cupins trabalhando num pedaço de madeira, de perto.}}
{{fig:cal-cupins|Cupins num pedaço de madeira.}}
{{fig:cal-vaca|Uma vaca ruminando num pasto.}}
<h2 id="riscos">O que acontece de verdade</h2>
<p>O problema de engolir um pedaço de vassoura não é a caloria. Segundo o Manual MSD, objetos pontudos, como palitos, podem ficar presos e perfurar o esôfago ou o intestino, causando infecções graves; o diagnóstico é feito com raio X ou endoscopia, e objetos pontiagudos são retirados com urgência. A Sociedade Brasileira de Pediatria tem um manual inteiro sobre ingestão de corpos estranhos em crianças. Uma vassoura ainda tem grampos de metal, cerdas de plástico e tinta no cabo.</p>
<h2 id="melhor-forma">Qual é a melhor forma de comer uma vassoura?</h2>
<p>Não comer. Essa é a receita inteira: zero ingredientes, zero minutos de preparo, rende uma pessoa inteira e com o intestino intacto. Se a fome bateu, a vassoura serve para varrer as migalhas do lanche.</p>
{{fig:cal-prato|Uma vassoura de palha recusa o prato vazio com um aceno.}}
""",
 faq=[("Quantas calorias tem uma vassoura?","Na bomba calorimétrica, a celulose libera cerca de 4,16 kcal por grama (perto de 416 kcal por 100 g). O corpo humano não digere celulose, então aproveita praticamente zero."),
      ("Por que não conseguimos digerir celulose?","Porque não produzimos celulase, a enzima que quebra as ligações β(1→4) entre as glicoses da celulose."),
      ("O que fazer se alguém engolir um pedaço de vassoura?","Procurar atendimento médico imediatamente, sem provocar vômito. Objetos pontudos podem ficar presos ou perfurar o tubo digestivo."),
      ("Que animais digerem celulose?","Vacas, cavalos e cupins, com ajuda de micro-organismos que vivem no seu sistema digestivo.")],
 fontes=F('mdpi-comb','byu-comb','cfn','openstax-bio','fao-energy','brit-cellulose','wiki-cellulose','msd-corpos','sbp-corpos'))

# ------------------------------------------------------------------ RECORDES
P4["recordes-de-vassoura"] = dict(
 h1="Recordes de vassoura", crumb="Recordes de vassoura",
 title="Recordes de vassoura: a maior vassoura do mundo e outros recordes verificáveis",
 desc="Os recordes de vassoura que dá para conferir: a maior vassoura do mundo (32,65 m, Países Baixos, 2006), a maior vassoura em T (Alemanha, 2007), 1.607 bruxas com vassoura na Espanha, 2.014 pessoas varrendo juntas na Índia e a bruxa voadora mais antiga, de 1451.",
 lead="Só recordes com fonte: Guinness World Records, jornais e livros de recordes nacionais. Nada de “a vassoura mais rápida do mundo” inventada.",
 img="rec-vassoura-gigante",
 html="""
<h2 id="maior">A maior vassoura do mundo: 32,65 metros</h2>
<p>Segundo o Guinness World Records, a maior vassoura do tipo continental (a de feixe, como a de palha) mede <b>32,65 metros</b>, com um cabo de 20,85 metros. Foi feita pela Kreateam 2006 e apresentada em Sint-Annaland, nos Países Baixos, em 12 de setembro de 2006.</p>
{{fig:rec-vassoura-gigante|Uma vassoura gigante deitada numa praça, com pessoas ao lado para dar a escala.}}
<h2 id="t">A maior vassoura em T</h2>
<p>Para o formato em T, o de escovão, o recorde do Guinness é de uma vassoura com <b>11,68 metros de comprimento e 6,04 metros de largura</b>, apresentada em Bad Schussenried-Kürnbach, na Alemanha, em 29 de abril de 2007.</p>
<h2 id="bruxas">1.607 bruxas com vassoura</h2>
<p>A maior reunião de pessoas vestidas de bruxa reuniu <b>1.607 pessoas</b>, cada uma com uma vassoura, em Sort, na Catalunha, Espanha, em 16 de novembro de 2013, organizada pela loteria La Bruixa d’Or, segundo o Guinness. O recorde anterior era de 482 pessoas, no Reino Unido.</p>
{{fig:rec-bruxas|Muitas pessoas fantasiadas de bruxa com vassouras numa praça.}}
<h2 id="varrendo">2.014 pessoas varrendo ao mesmo tempo</h2>
<p>Em 15 de março de 2017, <b>2.014 pessoas</b> varreram juntas num mesmo local em Surat, no estado indiano de Gujarat, numa ação da prefeitura dentro da campanha Swachh Bharat, segundo a NDTV. O recorde anterior citado era de 1.000 pessoas em Hermosillo, no México, em 2015.</p>
{{fig:rec-varricao|Uma multidão varrendo uma rua larga ao mesmo tempo, vista de cima.}}
<h2 id="1451">A bruxa voadora mais antiga: 1451</h2>
<p>O Guinness registra como a representação mais antiga de uma bruxa numa vassoura a ilustração do manuscrito <i>Le Champion des Dames</i>, de Martin Le Franc, de 1451. Veja <a href="/guias/vassoura-de-bruxa">vassoura de bruxa</a>.</p>
<h2 id="outros">E as vassouras gigantes da Índia?</h2>
<p>Jornais e livros de recordes indianos registram vassouras gigantes feitas em apoio à campanha Swachh Bharat, mas as medidas e até o livro de recordes citado variam de uma reportagem para outra. Sem uma fonte que bata com a outra, ficam de fora da lista.</p>
<h2 id="o-que-nao">O que não entra</h2>
<p>Muitos “recordes de vassoura” que circulam na internet não têm registro conferível: a vassoura mais cara, a mais vendida, a mais antiga “ainda em uso”. Sem uma fonte que dê data, lugar e quem mediu, eles não aparecem aqui.</p>
""",
 faq=[("Qual é a maior vassoura do mundo?","Segundo o Guinness, uma vassoura de 32,65 metros, com cabo de 20,85 metros, apresentada em Sint-Annaland, nos Países Baixos, em 12 de setembro de 2006."),
      ("Qual é o recorde de pessoas varrendo juntas?","2.014 pessoas em Surat, na Índia, em 15 de março de 2017, segundo a NDTV."),
      ("Qual é o recorde de bruxas com vassoura?","1.607 pessoas vestidas de bruxa, cada uma com vassoura, em Sort, na Espanha, em 16 de novembro de 2013.")],
 fontes=F('gwr-continental','gwr-tshape','gwr-witches','ndtv-surat','guinness'))

# ------------------------------------------------------------------ CAUSAS
P4["vassoura-e-boas-causas"] = dict(
 h1="A vassoura e as boas causas", crumb="Vassoura e boas causas",
 title="A vassoura e as boas causas: mutirões, campanhas e o símbolo de varrer",
 desc="Quando a vassoura vira símbolo: o mutirão estoniano que virou o World Cleanup Day, a Swachh Bharat na Índia, torcedores japoneses limpando estádios, as 594 vassouras do Rio de Paz em Brasília e partidos e movimentos que adotaram a vassoura como símbolo.",
 lead="Varrer é o gesto mais simples de cuidar de um lugar. Por isso a vassoura aparece em mutirões, campanhas e até em cédulas eleitorais. Aqui, os fatos, sem tomar partido.",
 img="causa-praia",
 html="""
<h2 id="mutiroes">Mutirões de limpeza</h2>
<p>Em 3 de maio de 2008, mais de 50 mil voluntários limparam a Estônia num único dia e recolheram mais de 10 mil toneladas de lixo, na ação Let’s Do It! Estonia. A ideia se espalhou e virou o <b>World Cleanup Day</b>, o Dia Mundial da Limpeza, celebrado todo ano em setembro, segundo a organização.</p>
{{vid:causa-praia|Voluntários recolhendo lixo numa praia ao amanhecer.}}
{{fig:causa-praia|Voluntários limpando uma praia com vassouras e sacos.}}
<h2 id="estadios">Torcedores que limpam o estádio</h2>
<p>Na Copa do Mundo do Catar, em 2022, torcedores japoneses ficaram nas arquibancadas depois dos jogos recolhendo o lixo, segundo a Al Jazeera.</p>
{{fig:causa-estadio|Sacos de lixo recolhido nas arquibancadas vazias depois de um jogo.}}
<h2 id="swachh">Índia: Swachh Bharat</h2>
<p>Em 2 de outubro de 2014, aniversário de Gandhi, o primeiro-ministro indiano lançou a campanha Swachh Bharat (Índia Limpa) varrendo uma rua em Nova Délhi, segundo o site oficial do governo. A vassoura virou o símbolo da campanha, e foi dentro dela que Surat bateu o recorde de pessoas varrendo juntas; veja os <a href="/recordes-de-vassoura">recordes de vassoura</a>.</p>
{{fig:causa-rua-india|Pessoas varrendo uma rua de manhã, com vassouras curtas de capim.}}
<h2 id="brasil">Brasil: da vassourinha de 1960 às 594 vassouras</h2>
<p>Na campanha presidencial de 1960, Jânio Quadros usou a vassoura como símbolo de “varrer a corrupção”, com o jingle “Varre, varre, vassourinha”, de Maugeri Neto. Em 28 de setembro de 2011, a ONG Rio de Paz fincou <b>594 vassouras</b> verde-amarelas no gramado em frente ao Congresso Nacional, uma para cada deputado e senador, num protesto contra a corrupção, segundo o G1.</p>
{{fig:causa-gramado|Fileiras de vassouras fincadas num gramado.}}
<h2 id="simbolo">A vassoura nas urnas e nas ruas</h2>
<ul>
<li><b>Índia, 2013.</b> A Comissão Eleitoral deu ao Aam Aadmi Party a vassoura (jhaadu) como símbolo; o partido diz que ela representa a dignidade do trabalho e “varrer” a corrupção.</li>
<li><b>Nigéria, 2013.</b> O All Progressives Congress adotou a vassoura, que já era símbolo do partido ACN, segundo o Premium Times.</li>
<li><b>Burkina Faso, 2013.</b> O movimento cívico Le Balai Citoyen (“a vassoura cidadã”) foi fundado em 25 de agosto de 2013 pelos músicos Smockey e Sams’K Le Jah.</li>
</ul>
<p>Aqui o objetivo é registrar o símbolo, não avaliar partidos ou governos. Veja também a <a href="/vassoura-na-cultura">vassoura na cultura</a>.</p>
""",
 faq=[("O que é o World Cleanup Day?","Um dia mundial de mutirões de limpeza, em setembro, que nasceu da ação Let's Do It! Estonia, de 3 de maio de 2008, com mais de 50 mil voluntários."),
      ("Por que a vassoura é símbolo contra a corrupção?","Pela ideia de “varrer” a sujeira. No Brasil, Jânio Quadros usou a vassourinha em 1960; na Índia, o Aam Aadmi Party recebeu a vassoura como símbolo em 2013."),
      ("O que foram as 594 vassouras em Brasília?","Um protesto da ONG Rio de Paz em 28 de setembro de 2011: uma vassoura para cada deputado e senador, em frente ao Congresso.")],
 fontes=F('wcd','aj-japan','pmindia-sb','ndtv-surat','wiki-varre','g1-riodepaz','aap-symbol','britannica-aap','premium-apc','balai'))

# ------------------------------------------------------------------ PRÓS E CONTRAS
P4["pros-e-contras-da-vassoura"] = dict(
 h1="Prós e contras da vassoura", crumb="Prós e contras",
 title="Prós e contras da vassoura: quando ela ganha e quando perde",
 desc="As vantagens da vassoura (silêncio, sem tomada, barata, serve em quase todo piso, conserto fácil) e as desvantagens (levanta poeira fina, fraca em tapete, depende da pá, cansa as costas, cerdas gastam).",
 lead="A vassoura não é perfeita. É simples, o que é ao mesmo tempo a sua maior qualidade e o seu maior defeito.",
 img="pc-silencio",
 html="""
<div class="proscons">
<div class="pros"><h2 id="pros">Prós</h2><ul>
<li><b>Não usa energia.</b> Nem tomada, nem bateria, nem carregador.</li>
<li><b>Silêncio.</b> Dá para varrer de madrugada sem acordar ninguém.</li>
<li><b>Barata.</b> Em 2024, o valor médio de venda na fábrica das vassouras na pesquisa do IBGE ficou na casa de poucos reais por unidade; veja <a href="/guias/quanto-custa-uma-vassoura">quanto custa uma vassoura</a>.</li>
<li><b>Serve em quase todo piso.</b> Cerâmica, cimento, madeira, quintal, calçada, areia, folhas.</li>
<li><b>Pega sujeira grande.</b> Folhas, terra, cacos e pedrinhas, que entopem aspiradores.</li>
<li><b>Fácil de consertar.</b> Cabo quebrou, troca o cabo; base gastou, troca a base, graças à rosca universal.</li>
<li><b>Ocupa pouco espaço</b> e dura anos se for <a href="/guias/como-limpar-vassoura">lavada e guardada pendurada</a>.</li>
</ul></div>
<div class="cons"><h2 id="contras">Contras</h2><ul>
<li><b>Levanta poeira fina.</b> O movimento de varrer joga partículas pequenas no ar; veja o <a href="/laboratorio">laboratório</a>.</li>
<li><b>Fraca em tapete e carpete.</b> As cerdas passam por cima da sujeira presa nas fibras.</li>
<li><b>Precisa da pá.</b> Sem pá, a sujeira só muda de lugar.</li>
<li><b>Postura.</b> O cabo é uma alavanca de terceira classe: a mão de baixo faz força e a de cima é o apoio. Cabo curto demais curva as costas.</li>
<li><b>Cerdas gastam e entortam.</b> Veja <a href="/guias/como-recuperar-cerdas">como recuperar cerdas</a>.</li>
<li><b>Lixo plástico.</b> Base, cerdas e rosca de plástico viram lixo no fim da vida útil.</li>
</ul></div>
</div>
{{fig:pc-silencio|Uma vassoura encostada numa parede de manhã, numa casa silenciosa.}}
{{fig:pc-cerdas-gastas|Cerdas de vassoura gastas e tortas, de perto.}}
<h2 id="veredito">Quando escolher outra coisa</h2>
<p>Para tapete, aspirador. Para piso molhado, rodo. Para gordura, pano ou mop. Para manutenção diária sem esforço, robô aspirador, com as ressalvas de preço e de obstáculos. A comparação completa está nos <a href="/concorrentes-da-vassoura">concorrentes da vassoura</a>.</p>
""",
 faq=[("Qual é a maior vantagem da vassoura?","Não usar energia e servir em quase todo piso, inclusive para sujeira grande que entope aspiradores."),
      ("Qual é a maior desvantagem da vassoura?","Levantar poeira fina e ser fraca em tapete e carpete."),
      ("Vassoura é uma alavanca?","Sim, de terceira classe: a força é aplicada entre o apoio (a mão de cima) e a carga (as cerdas).")],
 fontes=F('ck12','ibge10476','rsquality','fuller'))

# ------------------------------------------------------------------ CONCORRENTES
P4["concorrentes-da-vassoura"] = dict(
 h1="Os concorrentes da vassoura", crumb="Concorrentes da vassoura",
 title="Vassoura x mop, aspirador, robô, rodo e soprador: a comparação honesta",
 desc="A vassoura contra os rivais: o mop (patente de 1893), o aspirador (1901), o robô aspirador (2001 e 2002), o rodo e o soprador de folhas. O que cada um faz melhor, o que faz pior e de onde veio, sem números inventados.",
 lead="A vassoura tem milênios de vantagem. Os rivais têm motor, bateria e marketing. Uma comparação sem torcida e sem estatística inventada.",
 img="conc-ringue",
 html="""
{{fig:conc-ringue|Uma vassoura e um aspirador frente a frente num ringue.}}
<h2 id="tabela">Lado a lado</h2>
<div class="table-wrap"><table><caption>Vassoura e concorrentes, sem notas</caption><thead><tr><th scope="col">Ferramenta</th><th scope="col">Energia</th><th scope="col">Melhor para</th><th scope="col">Pior para</th></tr></thead><tbody>
<tr><th scope="row">Vassoura</th><td data-label="Energia">Nenhuma</td><td data-label="Melhor para">Sujeira solta e grande, quintal, calçada</td><td data-label="Pior para">Poeira fina, tapete</td></tr>
<tr><th scope="row">Mop</th><td data-label="Energia">Nenhuma</td><td data-label="Melhor para">Piso liso, poeira e manchas leves</td><td data-label="Pior para">Sujeira grossa, quintal</td></tr>
<tr><th scope="row">Rodo</th><td data-label="Energia">Nenhuma</td><td data-label="Melhor para">Água, banheiro, área externa</td><td data-label="Pior para">Pó seco</td></tr>
<tr><th scope="row">Aspirador</th><td data-label="Energia">Tomada ou bateria</td><td data-label="Melhor para">Tapete, poeira fina, cantos</td><td data-label="Pior para">Pedras, água, folhas molhadas</td></tr>
<tr><th scope="row">Robô aspirador</th><td data-label="Energia">Bateria</td><td data-label="Melhor para">Manutenção diária de pisos livres</td><td data-label="Pior para">Escadas, fios, bagunça no chão</td></tr>
<tr><th scope="row">Soprador</th><td data-label="Energia">Gasolina, tomada ou bateria</td><td data-label="Melhor para">Folhas em áreas grandes</td><td data-label="Pior para">Ruído, poeira no ar</td></tr>
</tbody></table></div>
<h2 id="mop">Mop</h2>
<p>O esfregão de pano é muito mais antigo que a patente, mas o grampo que prende o pano ao cabo foi patenteado em 13 de junho de 1893 pelo inventor afro-americano Thomas W. Stewart, de Kalamazoo, Michigan (patente US 499.402).</p>
{{fig:conc-mop|Um mop limpando um piso de madeira.}}
<h2 id="aspirador">Aspirador</h2>
<p>A Popular Mechanics conta que, antes dele, vieram as varredeiras mecânicas de tapete, como a patenteada por Hiram Herrick, de Boston, em 1858. O aspirador por sucção motorizado foi patenteado por Hubert Cecil Booth, na Inglaterra, em 1901; nos Estados Unidos, James Murray Spangler criou um aspirador portátil em 1907, patenteado em 1908, cuja patente foi comprada pela família Hoover.</p>
{{fig:conc-aspirador|Um aspirador vertical sobre um tapete.}}
<h2 id="robo">Robô aspirador</h2>
<p>O Trilobite, da Electrolux, de 2001, é citado como o primeiro robô aspirador vendido ao público. Em 18 de setembro de 2002, a iRobot lançou o Roomba nos Estados Unidos.</p>
{{vid:conc-robo|Um robô aspirador passando perto de uma vassoura encostada na parede.}}
{{fig:conc-robo|Um robô aspirador e uma vassoura no mesmo piso.}}
<h2 id="rodo">Rodo</h2>
<p>O rodo de puxar água é parceiro da vassoura nas casas brasileiras, sobretudo no banheiro e na área de serviço. Veja o guia do <a href="/guias/kit-vassoura-pa-e-rodo">kit vassoura, pá e rodo</a>.</p>
{{fig:conc-rodo|Um rodo puxando água num piso de cerâmica.}}
<h2 id="soprador">Soprador de folhas</h2>
<p>Segundo um relatório da Junta de Recursos do Ar da Califórnia (CARB), os sopradores de folhas foram desenvolvidos no Japão no início dos anos 1970. O barulho levou cidades como Carmel (1975) e Beverly Hills (1978) a restringi-los, e a Califórnia proibiu a venda de novos motores pequenos a gasolina, incluindo sopradores, a partir de 2024.</p>
{{vid:conc-soprador|Folhas secas voando num quintal ao lado de uma vassoura de folhas.}}
{{fig:conc-soprador|Um soprador de folhas e uma vassoura de jardim num gramado.}}
<p>Para decidir entre eles em casa, veja o guia <a href="/guias/vassoura-mop-rodo-ou-robo">vassoura, mop, rodo ou robô</a> e os <a href="/pros-e-contras-da-vassoura">prós e contras da vassoura</a>.</p>
""",
 faq=[("Quem inventou o mop?","O esfregão é antigo, mas o grampo de prender o pano ao cabo foi patenteado por Thomas W. Stewart em 13 de junho de 1893."),
      ("Quando surgiu o aspirador de pó?","O aspirador motorizado por sucção foi patenteado por Hubert Cecil Booth em 1901, na Inglaterra."),
      ("Qual foi o primeiro robô aspirador?","O Trilobite, da Electrolux, de 2001. O Roomba foi lançado em 18 de setembro de 2002."),
      ("O robô aspirador substitui a vassoura?","Não totalmente: ele mantém pisos livres, mas não sobe escadas, não varre quintal e trava em fios e objetos no chão.")],
 fontes=F('stewart-mop','popmech-vac','trilobite','roomba','carb-blowers','carb-sore'))

# ------------------------------------------------------------------ LIVROS
P4["vassouras-nos-livros"] = dict(
 h1="Vassouras nos livros", crumb="Vassouras nos livros",
 title="Vassouras nos livros: bruxas, vassouras mágicas e livros sobre vassouras",
 desc="Livros em que a vassoura é personagem ou peça central: A Bruxinha que Era Boa (1958), The Worst Witch (1974), o romance de Kiki (1985), The Widow's Broom (1992), Room on the Broom (2001), Harry Potter, e os livros e estudos sobre a própria vassoura.",
 lead="Da vassourinha a jato do teatro infantil brasileiro à vassoura que ganha vida num livro ilustrado americano. Só o texto, sem imagens de personagens.",
 img="liv-estante",
 html="""
{{fig:liv-estante|Livros antigos numa estante com uma vassoura de galhos encostada.}}
<h2 id="bruxinha">1958, A Bruxinha que Era Boa</h2>
<p>A peça de Maria Clara Machado, estreada pelo Teatro Tablado, no Rio de Janeiro, em 1958, e publicada em livro, conta a história de Ângela, a bruxinha que não consegue ser má. O prêmio da prova de maldade na floresta é uma <b>vassoura a jato</b>, segundo a Enciclopédia Itaú Cultural.</p>
<h2 id="worst-witch">1974, The Worst Witch</h2>
<p>No livro de Jill Murphy, Mildred Hubble é a aluna mais atrapalhada da escola de bruxas, e a sua vassoura e o gato que se recusa a ficar na garupa estão no centro das confusões. A série virou programas de TV.</p>
<h2 id="kiki">1985, O Serviço de Entregas da Kiki</h2>
<p>O romance de Eiko Kadono, base do filme do Studio Ghibli, traz uma bruxa de 13 anos que voa numa vassoura e abre um serviço de entregas. Veja <a href="/vassouras-no-cinema#kiki">vassouras no cinema</a>.</p>
<h2 id="widow">1992, The Widow’s Broom</h2>
<p>No livro ilustrado de Chris Van Allsburg, uma vassoura velha perde o poder de voar, é deixada para trás pela bruxa e passa a viver com uma viúva, varrendo sozinha, para desconfiança dos vizinhos.</p>
<h2 id="room">2001, Room on the Broom</h2>
<p>O livro de Julia Donaldson e Axel Scheffler mostra uma bruxa que vai abrindo espaço na vassoura para um cachorro, um pássaro e um sapo, até a vassoura quebrar. Virou um curta de animação em 2012.</p>
<h2 id="potter">Harry Potter</h2>
<p>Na série de J.K. Rowling, a vassoura é transporte e equipamento esportivo; a Nimbus 2000 e a Firebolt são as mais lembradas. Veja <a href="/vassouras-voadoras">vassouras voadoras</a>.</p>
<h2 id="norton">Mary Norton</h2>
<p><i>The Magic Bed-Knob</i> (1943) e <i>Bonfires and Broomsticks</i> (1947), de Mary Norton, viraram o filme <i>Se Minha Cama Voasse</i> (1971), em que uma aprendiz de bruxa treina voo numa vassoura.</p>
<h2 id="sobre">Livros e estudos sobre a vassoura</h2>
<p>A vassoura como objeto também tem bibliografia. Uma tese da Universidade Estadual de Iowa, <i>Broom corn and brooms</i>, de Daniel E. Jones, descreve o cultivo do sorgo-vassoura e a fabricação; a TATTER publicou o ensaio <i>Brooms: A Broad Sweep</i> sobre a história das vassouras; e o Museu do Estado de Nova York tem uma exposição sobre a indústria de vassouras dos Shakers. São as fontes de várias páginas deste site, como a <a href="/historia-da-vassoura">história da vassoura</a>.</p>
""",
 faq=[("Qual livro tem uma vassoura que varre sozinha?","The Widow's Broom (1992), de Chris Van Allsburg, em que a vassoura de uma bruxa passa a viver com uma viúva."),
      ("Qual é o prêmio em A Bruxinha que Era Boa?","Uma vassoura a jato, na peça de Maria Clara Machado de 1958."),
      ("Room on the Broom tem em português?","O livro de Julia Donaldson e Axel Scheffler, de 2001, foi traduzido para várias línguas e virou um curta de animação em 2012.")],
 fontes=F('bruxinha-boa','worst-witch','wiki-kiki-novel','widows-broom','room-broom','room-broom-film','hp-broom','wiki-bedknobs','iastate','tatter','nysm'))

# ------------------------------------------------------------------ QUADRINHOS
P4["vassouras-nos-quadrinhos"] = dict(
 h1="Vassouras nos quadrinhos", crumb="Vassouras nos quadrinhos",
 title="Vassouras nos quadrinhos: Broom-Hilda, Maga Patalójika e as bruxas das HQs",
 desc="As vassouras das histórias em quadrinhos: Broom-Hilda (1970), a Maga Patalójika de Carl Barks (1961), a bruxa Viviane da Turma da Mônica e a Witch Hazel dos desenhos da Disney que passou para os gibis. Só texto e fontes.",
 lead="Nos quadrinhos, a vassoura é carro, arma e piada. Aqui, as bruxas e vassouras mais conhecidas, com datas e fontes, sem reproduzir desenhos.",
 img="hq-bruxa",
 html="""
{{fig:hq-bruxa|Uma bruxa genérica de xale de bolinhas numa vassoura, em estilo de quadrinho.}}
<h2 id="broom-hilda">Broom-Hilda (desde 1970)</h2>
<p>A tira de jornal de Russell Myers estreou em 19 de abril de 1970. A protagonista é uma bruxa de 1.500 anos, mal-humorada e romântica, cujo nome já é um trocadilho com vassoura (<i>broom</i>).</p>
<h2 id="maga">Maga Patalójika (desde 1961)</h2>
<p>Criada por Carl Barks para a Disney em <i>The Midas Touch</i>, de dezembro de 1961, a feiticeira italiana que vive perto do Vesúvio quer a moedinha número 1 do Tio Patinhas. Ela não voa de vassoura na estreia, mas a Wikipédia em português lista “voar numa vassoura mágica” entre as habilidades que ganhou em histórias posteriores.</p>
<h2 id="viviane">Bruxa Viviane (Turma da Mônica)</h2>
<p>Na Turma da Mônica, a bruxa Viviane, criada por Emerson B. Abreu, é antagonista da Magali e tem o gato Bóris, segundo o Guia dos Quadrinhos. É uma das bruxas do universo de Mauricio de Sousa.</p>
<h2 id="hazel">Witch Hazel</h2>
<p>A bruxa Hazel, da Disney, nasceu no desenho <i>Trick or Treat</i> (1952), em que tem uma vassoura chamada Belzebu, e depois passou para as histórias em quadrinhos. Os Looney Tunes têm outra Witch Hazel, de <i>Bewitched Bunny</i> (1954), dirigido por Chuck Jones.</p>
<h2 id="por-que">Por que tanta bruxa de vassoura nos gibis?</h2>
<p>Porque o leitor reconhece a imagem na hora: a bruxa voadora de vassoura é uma criação do fim da Idade Média europeia, registrada desde o manuscrito de 1451. Veja <a href="/guias/vassoura-de-bruxa">vassoura de bruxa</a> e <a href="/vassouras-nos-desenhos-animados">vassouras nos desenhos animados</a>.</p>
""",
 faq=[("Quem é Broom-Hilda?","A bruxa da tira de jornal de Russell Myers, publicada desde 19 de abril de 1970."),
      ("A Maga Patalójika voa de vassoura?","Não na estreia, em 1961, mas histórias posteriores lhe dão a habilidade de voar numa vassoura mágica."),
      ("Quem é a bruxa da Turma da Mônica?","Entre as bruxas da turma está Viviane, criada por Emerson B. Abreu, antagonista da Magali, com o gato Bóris.")],
 fontes=F('broom-hilda','maga','viviane','witch-hazel-disney','witch-hazel-lt','guinness','conversation'))

# ------------------------------------------------------------------ DESENHOS
P4["vassouras-nos-desenhos-animados"] = dict(
 h1="Vassouras nos desenhos animados", crumb="Vassouras nos desenhos",
 title="Vassouras nos desenhos animados: do Aprendiz de Feiticeiro à vassoura de Kiki",
 desc="Vassouras nos desenhos animados: Fantasia (1940), Trick or Treat (1952), Bewitched Bunny (1954), Kiki (1989), Room on the Broom (2012) e as vassouras que dançam, carregam baldes e voam. Texto e fontes, sem imagens de personagens.",
 lead="No desenho animado, a vassoura ganha braços, carrega baldes, dança e se multiplica. Um roteiro com datas e fontes.",
 img="des-vassoura-danca",
 html="""
{{fig:des-vassoura-danca|Uma vassoura animada dançando num piso de madeira.}}
<h2 id="fantasia">1940, Fantasia</h2>
<p>O segmento <i>O Aprendiz de Feiticeiro</i>, com música de Paul Dukas, é a vassoura animada mais famosa: encantada para carregar baldes, ela não para e, partida a machado, se multiplica. A Walt Disney Family Museum conta a produção em detalhe. Veja <a href="/vassouras-no-cinema#fantasia">vassouras no cinema</a>.</p>
<h2 id="trick">1952, Trick or Treat</h2>
<p>No curta da Disney, a bruxa Hazel ajuda os sobrinhos do Pato Donald num Dia das Bruxas; a vassoura dela tem nome, Belzebu.</p>
<h2 id="bewitched">1954, Bewitched Bunny</h2>
<p>No curta dos Looney Tunes dirigido por Chuck Jones, a Witch Hazel da Warner tenta cozinhar o Pernalonga. A personagem volta em outros curtas.</p>
<h2 id="kiki">1989, O Serviço de Entregas da Kiki</h2>
<p>O longa de Hayao Miyazaki é talvez o desenho em que a vassoura é mais “de verdade”: a bruxa aprende a voar, cai, perde o poder e precisa de uma vassoura emprestada, uma vassoura comum de varrer, para o resgate final.</p>
<h2 id="room">2012, Room on the Broom</h2>
<p>O curta baseado no livro de Julia Donaldson e Axel Scheffler, produzido para a TV britânica, mostra a vassoura que vai lotando de passageiros até quebrar.</p>
<h2 id="tv">Na TV brasileira</h2>
<p>O Castelo Rá-Tim-Bum, de 1994, misturava atores e bonecos e tinha a bruxa Morgana, de Rosi Campos. Veja <a href="/vassouras-no-cinema#castelo">vassouras no cinema e na TV</a>.</p>
<p>Também nesta série: <a href="/vassouras-nos-livros">nos livros</a>, <a href="/vassouras-nos-quadrinhos">nos quadrinhos</a> e <a href="/vassouras-voadoras">vassouras voadoras</a>.</p>
""",
 faq=[("Qual é a vassoura de desenho mais famosa?","As vassouras encantadas do Aprendiz de Feiticeiro, em Fantasia (1940), com música de Paul Dukas."),
      ("Como se chama a vassoura da bruxa Hazel da Disney?","Belzebu, no curta Trick or Treat, de 1952."),
      ("Kiki voa numa vassoura comum?","No fim do filme de 1989, sim: ela pega emprestada uma vassoura de varrer para o resgate.")],
 fontes=F('wdfm','wiki-apprentice','witch-hazel-disney','witch-hazel-lt','ghibli','room-broom-film','folha-castelo'))

# ------------------------------------------------------------------ VOADORAS
P4["vassouras-voadoras"] = dict(
 h1="Vassouras voadoras", crumb="Vassouras voadoras",
 title="Vassouras voadoras: da bruxa de 1451 ao quadball e aos videogames",
 desc="Por que bruxas voam de vassoura, as vassouras voadoras famosas dos livros e filmes, o quadball (o esporte real que nasceu do quadribol em 2005) e as vassouras nos videogames.",
 lead="Nenhuma vassoura voa. Mesmo assim, a vassoura voadora tem quase 600 anos de história, um esporte de verdade e fila de jogadores nos videogames.",
 img="voo-ceu",
 html="""
{{vid:voo-ceu|Uma vassoura de galhos atravessando um céu de fim de tarde.}}
<h2 id="origem">De onde vem a ideia</h2>
<p>A bruxa voadora de vassoura é uma invenção do século XV europeu. A ilustração datável mais antiga, segundo o Guinness, está no manuscrito <i>Le Champion des Dames</i>, de 1451. O historiador Michael D. Bailey mostra que, já na época, havia autores que duvidavam de que bruxas voassem. A história completa está em <a href="/guias/vassoura-de-bruxa">vassoura de bruxa</a>.</p>
{{fig:voo-ceu|Uma vassoura de galhos no céu do entardecer.}}
<h2 id="famosas">As vassouras voadoras famosas</h2>
<ul>
<li><b>Nimbus 2000 e Firebolt</b>, as vassouras de corrida da série Harry Potter.</li>
<li><b>A vassoura de Kiki</b>, no romance de 1985 e no filme de 1989.</li>
<li><b>A vassoura da bruxa de <i>Room on the Broom</i></b>, que lota de passageiros até quebrar.</li>
<li><b>A vassoura da aprendiz de <i>Se Minha Cama Voasse</i></b>, de 1971.</li>
<li><b>A vassoura a jato</b> de <i>A Bruxinha que Era Boa</i>, de 1958.</li>
</ul>
<p>Veja também <a href="/vassouras-no-cinema">vassouras no cinema</a>, <a href="/vassouras-nos-livros">nos livros</a> e <a href="/vassouras-nos-quadrinhos">nos quadrinhos</a>.</p>
<h2 id="quadball">Quadball: o esporte de verdade</h2>
<p>Em 2005, dois estudantes do Middlebury College, em Vermont, Xander Manshel e Alex Benepe, adaptaram o quadribol dos livros para um jogo de campo. Em julho de 2022, as federações mudaram o nome para <b>quadball</b>, por causa da marca registrada “Quidditch” e para se distanciar da autora, segundo a Major League Quadball e a BBC. Hoje é jogado em mais de 30 países, segundo a International Quadball Association, e é um dos poucos esportes de contato mistos.</p>
<p>A “vassoura” é um tubo reto de PVC, fibra de vidro ou madeira, de pouco menos de um metro, com as pontas tampadas, que o jogador segura entre as pernas o tempo todo.</p>
{{fig:quadribol|Jogadores correndo num campo de grama com tubos entre as pernas e aros ao fundo.}}
<h2 id="games">Vassouras nos videogames</h2>
<p><i>Hogwarts Legacy</i>, lançado em 2023, tem voo de vassoura como meio de transporte e corridas. Nas sugestões de busca do Google sobre “melhor vassoura”, em várias línguas, aparecem as vassouras desse jogo, como mostramos em <a href="/o-que-o-mundo-pergunta">O que o mundo pergunta</a>. A vassoura de bruxa também é item comum em jogos de fantasia e de Dia das Bruxas.</p>
""",
 faq=[("Vassoura voadora existe?","Não. A vassoura voadora é uma imagem do folclore europeu, registrada desde 1451."),
      ("O que é quadball?","O esporte real criado em 2005 no Middlebury College a partir do quadribol dos livros. Mudou de nome em 2022 e usa um tubo de PVC como vassoura."),
      ("Tem vassoura voadora em videogame?","Sim. Hogwarts Legacy, de 2023, tem voo de vassoura e corridas.")],
 fontes=F('guinness','conversation','hp-broom','ghibli','iqa','mlq-name','bbc-quadball','wiki-hogwarts-legacy','autocomplete'))

# ------------------------------------------------------------------ MAIS POPULARES
P4["vassouras-mais-populares"] = dict(
 h1="As vassouras mais e menos populares", crumb="Mais e menos populares",
 title="As vassouras mais populares do Brasil, medidas com dados (e o que os dados não dizem)",
 desc="Quais vassouras são mais populares no Brasil, com o método aberto: a produção do IBGE (PIA-Produto 2024), a queda da piaçava (PEVS), as sugestões de busca do Google coletadas em 29/11/2026 e o comércio mundial de vassouras de fibra. Sem ranking inventado.",
 lead="Ninguém publica as vendas de vassoura por tipo no Brasil. Então juntamos os sinais que existem, dizemos o que cada um mede e o que não mede.",
 img="pop-gondola",
 html="""
{{fig:pop-gondola|Vassouras coloridas penduradas na gôndola de um mercado.}}
<h2 id="metodo">O método, antes de tudo</h2>
<p>Não existe estatística pública de vendas de vassoura por tipo no Brasil. Usamos quatro sinais, cada um com um limite:</p>
<ol>
<li><b>Produção industrial (IBGE, PIA-Produto 2024).</b> Mede o que as indústrias pesquisadas fabricaram, não o que as pessoas compram; não separa pelo, nylon e piaçava.</li>
<li><b>Produção de piaçava (IBGE, PEVS).</b> Mede a fibra extraída, não as vassouras.</li>
<li><b>Sugestões de busca do Google</b>, coletadas por nós em 29/11/2026 para “vassoura”, “vassoura de” e “vassoura para” + cada letra de a a z, em português do Brasil. Medem a variedade do que as pessoas digitam, não o volume de buscas.</li>
<li><b>Comércio exterior (UN Comtrade, via WITS).</b> Mede vassouras de fibra vegetal que cruzam fronteiras, não o mercado interno.</li>
</ol>
<h2 id="ibge">O que a indústria fabrica</h2>
<p>Em 2024, o IBGE registrou <b>59,1 milhões</b> de “vassouras de qualquer material, exceto mecânicas”, de 17 empresas. A pesquisa tem ainda uma classe de “vassouras mecânicas de uso manual”, mas o valor médio declarado nela, menos de R$ 2 por unidade, não combina com o nome, e o IBGE não detalha o que entra ali. Por isso essa classe fica fora das nossas contas. Os dados estão em <a href="/dados/industria.json">industria.json</a>.</p>
<h2 id="piacava">A piaçava encolheu</h2>
<p>A produção de fibra de piaçava registrada pelo IBGE caiu de 86.550 toneladas em 2005 para 4.978 toneladas em 2025. Atenção à série: de 2016 para 2017 o número cai de 45.662 para 9.783 toneladas, uma queda de quase 80% num ano só. O IBGE não explica o salto, que pode vir de mudança na forma de levantar o dado, e não só de menos extração; por isso, comparar anos de antes e de depois de 2017 pede cuidado. A vassoura de piaçava continua no quintal brasileiro.</p>
<h2 id="buscas">O que as pessoas digitam</h2>
<p>Das 659 sugestões únicas que coletamos, estas são as que citam cada tipo. Repetimos: é variedade de sugestões, não volume.</p>
<div class="table-wrap"><table><caption>Sugestões de busca que citam cada tipo (Google, pt-BR, 29/11/2026)</caption><thead><tr><th scope="col">Tipo</th><th scope="col">Sugestões</th></tr></thead><tbody>
<tr><th scope="row">De grama ou jardim</th><td data-label="Sugestões">37</td></tr>
<tr><th scope="row">De bruxa (inclui a doença do cacau)</th><td data-label="Sugestões">30</td></tr>
<tr><th scope="row">De teto ou de teia</th><td data-label="Sugestões">21</td></tr>
<tr><th scope="row">De nylon</th><td data-label="Sugestões">13</td></tr>
<tr><th scope="row">De piaçava</th><td data-label="Sugestões">11</td></tr>
<tr><th scope="row">Vassourão ou de gari</th><td data-label="Sugestões">9</td></tr>
<tr><th scope="row">De pelo</th><td data-label="Sugestões">8</td></tr>
<tr><th scope="row">Mop</th><td data-label="Sugestões">7</td></tr>
<tr><th scope="row">De vaso sanitário</th><td data-label="Sugestões">7</td></tr>
<tr><th scope="row">Robô</th><td data-label="Sugestões">5</td></tr>
<tr><th scope="row">De silicone ou borracha</th><td data-label="Sugestões">4</td></tr>
<tr><th scope="row">De palha</th><td data-label="Sugestões">3</td></tr>
<tr><th scope="row">Elétrica</th><td data-label="Sugestões">3</td></tr>
<tr><th scope="row">Mágica</th><td data-label="Sugestões">3</td></tr>
<tr><th scope="row">De bambu</th><td data-label="Sugestões">0</td></tr>
</tbody></table></div>
<p>Leitura honesta: a vassoura de jardim gera muitas variações de busca; a “vassoura de bruxa” também, mas boa parte delas fala da vassoura-de-bruxa, nome de doenças de plantas como a do cacau, e não da bruxa; a de bambu, tão comum na Ásia, quase não aparece no Brasil. Marcas aparecem em várias sugestões, mas não as citamos.</p>
<h2 id="tipos">Os tipos mais comuns nas lojas</h2>
<p>Não há estatística pública de vendas por tipo de vassoura (o IBGE conta a produção da indústria, não o que cada loja vende). Na observação editorial de prateleiras de supermercados, lojas de utilidades e marketplaces, quatro tipos se repetem. É uma observação, não um ranking:</p>
<ul><li><a href="/catalogo/vassoura-de-nylon">Vassoura de nylon</a>, a multiuso de cerdas médias, para cozinha e uso geral;</li><li><a href="/catalogo/vassoura-de-pelo">Vassoura de pelo</a>, de cerdas macias, para piso liso;</li><li><a href="/catalogo/vassoura-de-piacava">Vassoura de piaçava</a>, para quintal e calçada;</li><li><a href="/catalogo/vassoura-emborrachada">Vassoura emborrachada</a>, muitas vezes com rodo, para pelo de pet e água.</li></ul>
<p>Veja todos no <a href="/catalogo">catálogo de vassouras</a>.</p>
<h2 id="formatos">Os formatos de venda</h2>
<ul><li><strong>Só a base, sem cabo.</strong> É muito comum, principalmente online. O cabo é vendido à parte e encaixa por <a href="/guias/cabo-de-vassoura">rosca universal</a>.</li><li><strong>Kits.</strong> Vassoura, pá e rodo combinando, ou várias vassouras no mesmo pacote. Veja <a href="/guias/kit-vassoura-pa-e-rodo">se o kit vale a pena</a>.</li><li><strong>“2 em 1”.</strong> Vassoura emborrachada com rodo na lateral.</li><li><strong>Nomes de venda.</strong> “Vassoura mágica” pode ser produtos bem diferentes. Veja <a href="/guias/vassoura-magica">qual é qual</a>.</li></ul>
{{fig:feira-vassouras|Vassouras de piaçava, palha e nylon à venda numa feira.}}
<h2 id="mundo">No mundo</h2>
<p>No comércio internacional de vassouras e escovas de fibra vegetal (código HS 9603.10), os maiores exportadores em 2024 foram China, Sri Lanka e Indonésia, segundo o WITS, do Banco Mundial. Os detalhes estão em <a href="/quantas-vassouras-existem">quantas vassouras existem</a> e no <a href="/mercado-de-vassouras">mercado de vassouras</a>.</p>
<h2 id="menos">E as menos populares?</h2>
<p>Pelos mesmos sinais: a vassoura de bambu e a de palha quase não aparecem nas buscas brasileiras, e a piaçava encolheu na produção. Isso não quer dizer que sejam piores; só que são menos procuradas aqui. Veja o <a href="/catalogo">catálogo</a> com os 30 tipos.</p>
<h2 id="conferir">Antes de comprar</h2>
<ol><li>A vassoura mais comum na prateleira pode não ser a certa para o seu piso. Comece pelo <a href="/guias/como-escolher-vassoura">guia de escolha</a>.</li><li>Confira se vem com cabo.</li><li>Leia as reclamações dos compradores no anúncio: cabo torto, rosca que não encaixa e cerdas que soltam são as mais úteis.</li><li>Compare sempre a vassoura montada, base mais cabo. Veja <a href="/guias/quanto-custa-uma-vassoura">quanto custa uma vassoura</a>.</li></ol>
""",
 faq=[("Quantas vassouras o Brasil produz por ano?","Em 2024, as indústrias maiores produziram 59,1 milhões de vassouras, segundo a PIA-Produto do IBGE. Fábricas pequenas e cooperativas ficam fora da pesquisa."), ("Qual é a vassoura mais vendida no Brasil?","Não há estatística pública de vendas por tipo. O IBGE mede a produção industrial (59,1 milhões de vassouras de qualquer material em 2024), sem separar pelo, nylon e piaçava."),
      ("A vassoura de piaçava está acabando?","A fibra encolheu muito: de 86.550 toneladas em 2005 para 4.978 toneladas em 2025, segundo o IBGE, com uma queda brusca de 2016 para 2017 que o IBGE não explica. A vassoura ainda é vendida."),
      ("Como vocês mediram a popularidade?","Com quatro sinais públicos, cada um com o seu limite: produção do IBGE, produção de piaçava, sugestões de busca do Google e comércio exterior.")],
 fontes=F('ibge10476','ibge289','ac4','wits-960310'))

# ------------------------------------------------------------------ IDIOMAS (tabela gerada no build)
import json as _json, os as _os
_IDI = _json.load(open(f'{RESEARCH}/wikt_broom_pt.json'))
N_IDI = len(_IDI)
P4["vassoura-em-outros-idiomas"] = dict(
 h1=f"A vassoura em {N_IDI} idiomas", crumb="Vassoura em outros idiomas",
 title=f"Como se diz vassoura em {N_IDI} idiomas (e existe vassoura em todo país?)",
 desc=f"A palavra vassoura em {N_IDI} línguas, de africâner a zulu, tirada das traduções verificadas do Wiktionary. E a pergunta: com 193 países na ONU e cerca de 7.159 línguas vivas, existe vassoura em todo lugar?",
 lead="Escoba, balai, Besen, hōki, jhaadu, sapu, luud. A mesma ferramenta, centenas de nomes. E o que dá para afirmar sobre vassoura em todos os países.",
 img="mapa-globo",
 html="""
<h2 id="todo-pais">Existe vassoura em todo país?</h2>
<p>A ONU tem 193 países membros, e o Ethnologue conta 7.159 línguas vivas na edição de 2025. Ninguém fez um censo de vassouras país por país, então “existe vassoura em todo país” não é uma estatística, é uma conclusão a partir de pistas fortes:</p>
<ul>
<li>No comércio internacional de vassouras e escovas de fibra vegetal (HS 9603.10), a base BACI, do CEPII, registra <b>152 economias exportadoras e 213 importadoras</b> em 2024.</li>
<li>As traduções verificadas do Wiktionary trazem uma palavra para vassoura em <b>__N__ línguas</b> com nome padronizado em português, de todos os continentes, incluindo línguas indígenas das Américas, do Ártico e do Pacífico.</li>
<li>As <a href="/vassouras-do-mundo">16 páginas de países</a> deste site mostram que muda a forma (com ou sem cabo, de palmeira, sorgo, bambu ou plástico), não a existência.</li>
</ul>
<p>Então: é muito provável que exista vassoura em todo país, mas a prova completa não existe. Nós preferimos dizer isso a inventar um número.</p>
{{fig:mapa-globo|Um globo cercado de vassouras de vários materiais.}}
<h2 id="lista">A palavra vassoura, língua por língua</h2>
<p>A lista abaixo vem da tabela de traduções do verbete <i>broom</i> (utensílio doméstico) do Wiktionary em inglês, consultada em 29/11/2026. Mantivemos só as línguas com nome padronizado em português (pelo banco de dados de nomes de línguas do Unicode, o CLDR) e até três palavras por língua. Transliterações aparecem entre parênteses quando o Wiktionary as traz.</p>
{{IDIOMAS}}
<p>Para o que as pessoas buscam sobre vassoura em cada língua, veja <a href="/o-que-o-mundo-pergunta">O que o mundo pergunta</a>.</p>
""".replace('__N__', str(N_IDI)),
 faq=[("Como se diz vassoura em inglês?","Broom. A vassoura de galhos tradicional é besom."),
      ("Como se diz vassoura em espanhol?","Escoba."),
      ("Como se diz vassoura em japonês?","Hōki (箒)."),
      ("Existe vassoura em todos os países?","É muito provável, mas não há censo. O comércio de vassouras de fibra vegetal registra 152 países exportadores e 213 importadores em 2024, e a palavra existe em centenas de línguas.")],
 fontes=F('wikt-broom','ethnologue','un-members','baci-960310'))

# ------------------------------------------------------------------ QUANTAS EXISTEM
P4["quantas-vassouras-existem"] = dict(
 h1="Quantas vassouras existem no mundo?", crumb="Quantas vassouras existem",
 title="Quantas vassouras existem no mundo? O que dá para contar e onde estão as fábricas",
 desc="Ninguém contou as vassouras do planeta. O que existe: 59,1 milhões de vassouras fabricadas no Brasil em 2024 (IBGE), cerca de 183 milhões de vassouras e escovas de fibra vegetal exportadas no mundo em 2024 (UN Comtrade) e os países onde ficam as fábricas. Com calculadora e método.",
 lead="A resposta honesta é “ninguém sabe”. A resposta útil é o que dá para contar, de onde vem cada número e uma calculadora para você fazer a sua conta.",
 img="fab-estoque",
 html="""
<h2 id="ninguem">Ninguém contou</h2>
<p>Não existe censo mundial de vassouras. Os institutos de estatística medem o que as fábricas produzem e o que cruza fronteiras; não o que está atrás das portas. Qualquer número “global” de vassouras que você encontrar por aí sem método é chute.</p>
<h2 id="brasil">O que dá para contar no Brasil</h2>
<ul>
<li><b>59,1 milhões</b> de vassouras de qualquer material produzidas em 2024 por 17 empresas industriais pesquisadas pelo IBGE (PIA-Produto), com 41,6 milhões vendidas.</li>
<li>A classe “vassouras mecânicas de uso manual” fica fora: o valor médio declarado, menos de R$ 2 por unidade, não combina com o nome, e o IBGE não detalha o que entra nela.</li>
<li><b>85,5 milhões</b> de cabos de madeira para vassouras e ferramentas.</li>
</ul>
<p>A PIA-Produto pesquisa empresas industriais acima de um porte mínimo; oficinas pequenas, cooperativas e a produção artesanal ficam de fora. O número real é maior.</p>
<h2 id="mundo">O que dá para contar no mundo</h2>
<p>O código HS 9603.10 reúne “vassouras e escovas de ramos ou outras matérias vegetais”. Em 2024, os países que declararam quantidade à ONU somaram <b>cerca de 183 milhões de unidades exportadas</b>, num valor de cerca de 160 milhões de dólares, segundo os dados do UN Comtrade publicados pelo WITS, do Banco Mundial. Atenção: vários países declaram só o valor, o código inclui escovas, e vassouras de plástico entram em outro código, misturadas com outras escovas.</p>
<div class="table-wrap"><table><caption>Maiores exportadores de vassouras e escovas de fibra vegetal, 2024 (HS 9603.10)</caption><thead><tr><th scope="col">País</th><th scope="col">Valor (mil US$)</th><th scope="col">Unidades</th></tr></thead><tbody>
<tr><th scope="row">China</th><td data-label="Valor">31.070</td><td data-label="Unidades">24.980.600</td></tr>
<tr><th scope="row">Sri Lanka</th><td data-label="Valor">28.012</td><td data-label="Unidades">67.058.500</td></tr>
<tr><th scope="row">Indonésia</th><td data-label="Valor">23.139</td><td data-label="Unidades">13.745.300</td></tr>
<tr><th scope="row">México</th><td data-label="Valor">11.948</td><td data-label="Unidades">4.340.280</td></tr>
<tr><th scope="row">Sérvia</th><td data-label="Valor">8.809</td><td data-label="Unidades">3.277.670</td></tr>
<tr><th scope="row">Uzbequistão</th><td data-label="Valor">5.786</td><td data-label="Unidades">24.720.000</td></tr>
<tr><th scope="row">Índia</th><td data-label="Valor">5.435</td><td data-label="Unidades">17.650.500</td></tr>
<tr><th scope="row">Países Baixos</th><td data-label="Valor">4.568</td><td data-label="Unidades">1.976.660</td></tr>
<tr><th scope="row">Tailândia</th><td data-label="Valor">3.694</td><td data-label="Unidades">1.830.290</td></tr>
<tr><th scope="row">Estados Unidos</th><td data-label="Valor">3.599</td><td data-label="Unidades">1.059.110</td></tr>
</tbody></table></div>
<p>O Sri Lanka exporta muito em unidades e pouco por unidade: são as vassouras de fibra de coco, baratas e leves. Os dados completos estão em <a href="/dados/comercio-960310.json">comercio-960310.json</a>.</p>
<h2 id="fabricas">Onde ficam as fábricas</h2>
<p>Também não há um cadastro mundial de fábricas de vassoura. Os sinais mais sólidos são as 17 empresas da classe de vassouras na pesquisa do IBGE no Brasil, os países exportadores da tabela acima e os polos que aparecem nas páginas de países: o sorgo e a vassoura de bambu na China, a fibra de coco no Sri Lanka e na Indonésia, a escoba de mijo no México e a antiga indústria de vassouras de sorgo dos Estados Unidos, cuja ascensão e queda o Plainsman Herald conta. Veja o <a href="/mapa-das-vassouras">mapa das vassouras</a>.</p>
<h2 id="calculadora">Faça a sua conta</h2>
<p>Se você quer uma estimativa, a fórmula é simples: número de casas × vassouras por casa. Os dois números são seus; a calculadora não inventa nenhum.</p>
<form class="calc" data-calc onsubmit="return false"><label>Casas <input type="number" min="0" step="1" value="1000" data-a></label><label>Vassouras por casa <input type="number" min="0" step="0.1" value="2" data-b></label><output data-out>2.000 vassouras</output></form>
<p>A ideia de duas vassouras por casa vem do hábito brasileiro da vassoura boa e da vassoura ruim, explicado <a href="/guias/vassoura-boa-e-vassoura-ruim">neste guia</a>; não é uma estatística.</p>
""",
 faq=[("Quantas vassouras existem no mundo?","Ninguém sabe: não existe censo de vassouras. O que se conta é a produção industrial de alguns países e o comércio exterior."),
      ("Quantas vassouras o Brasil fabrica?","Em 2024, o IBGE registrou 59,1 milhões de vassouras de qualquer material nas indústrias pesquisadas. Fábricas pequenas e cooperativas ficam fora da pesquisa."),
      ("Que país mais exporta vassouras?","Em vassouras e escovas de fibra vegetal (HS 9603.10), a China em valor e o Sri Lanka em unidades, em 2024.")],
 fontes=F('ibge10476','wits-960310','baci-960310','comtrade','plainsman'))

# ------------------------------------------------------------------ PATENTES
P4["patentes-de-vassoura"] = dict(
 h1="Patentes de vassoura", crumb="Patentes de vassoura",
 title="Patentes de vassoura: a primeira patente (1829), a vassoura achatada e as vassouras mais antigas",
 desc="A história da vassoura contada pelas patentes: a patente americana de David Wooster (1829), perdida no incêndio de 1836, a máquina de pedal de 1810, a vassoura achatada dos Shakers, a varredeira de 1858, o mop de 1893, o aspirador de 1901 e a tufagem. E as vassouras mais antigas certificadas por museus.",
 lead="Patentes são a certidão de nascimento das invenções. A da vassoura tem lacunas, um incêndio e um bocado de controvérsia.",
 img="patente-desenho",
 html="""
{{fig:patente-desenho|Desenho técnico antigo de uma vassoura, em estilo de patente.}}
<h2 id="antes">Antes das patentes: a vassoura não tem inventor</h2>
<p>A vassoura de feixe é muito mais antiga que qualquer escritório de patentes. As mais antigas certificadas por museus são as vassourinhas de capim da tumba de Meketre, no Egito, de cerca de 1981 a 1975 a.C., no Metropolitan Museum of Art, e há outra vassoura egípcia no Museo Egizio de Turim. Não há patente para isso, e não há como haver.</p>
<h2 id="dickinson">1797: Levi Dickinson e o sorgo, sem patente</h2>
<p>Levi Dickinson, de Hadley, Massachusetts, fez em 1797 vassouras com sorgo-vassoura que ele mesmo plantava. Foi uma inovação de material, não uma patente.</p>
<h2 id="1810">1810: a máquina de pedal</h2>
<p>Por volta de 1810 surgiu a máquina de pedal para enrolar e amarrar o sorgo no cabo, segundo o histórico da BroomShop. Com ela, oficinas pequenas passaram a fazer milhares de vassouras por ano.</p>
<h2 id="wooster">1829: a primeira patente americana de vassoura</h2>
<p>A patente americana mais antiga identificada especificamente para vassouras é a <b>X5.371</b>, “Making brooms or brushes”, concedida a David Wooster, da cidade de China, no condado de Genesee, Nova York, em <b>16 de fevereiro de 1829</b>. Pouco se sabe dela: a maior parte das patentes anteriores a 1836 se perdeu no incêndio do Escritório de Patentes em dezembro daquele ano, segundo o banco de dados DATAMP. O “X” no número indica justamente essas patentes reconstituídas.</p>
<h2 id="shakers">1798: a vassoura achatada dos Shakers</h2>
<p>A vassoura de sorgo achatada e costurada, a forma que domina até hoje, é atribuída a <b>Theodore Bates</b> (1762–1846), da comunidade shaker de Watervliet, Nova York, em 1798. Ele criou uma prensa de madeira (<i>broom vise</i>) que segurava as fibras planas para serem costuradas com barbante, segundo o Museu do Estado de Nova York. Não há patente: segundo o mesmo museu, poucas invenções shakers foram patenteadas antes de 1828, quando a liderança da comunidade passou a permitir patentes. Depois disso, os Shakers chegaram a patentear máquinas para processar e separar o sorgo-vassoura.</p>
<h2 id="depois">Depois: varredeira, mop, aspirador e tufagem</h2>
<ul>
<li><b>1858.</b> Hiram Herrick, de Boston, registra o que é provavelmente a primeira patente americana de varredeira de tapete, segundo a Popular Mechanics.</li>
<li><b>1893.</b> Thomas W. Stewart patenteia o grampo de mop (US 499.402).</li>
<li><b>1901.</b> Hubert Cecil Booth patenteia o aspirador motorizado na Inglaterra.</li>
<li><b>Século XX.</b> Patentes de máquinas de tufar escovas, como a US2653056, descrevem o processo que até hoje crava os tufos na base das vassouras de plástico.</li>
</ul>
<p>A história completa da vassoura está na <a href="/historia-da-vassoura">linha do tempo</a>.</p>
""",
 faq=[("Qual foi a primeira patente de vassoura?","A mais antiga identificada nos Estados Unidos é a X5.371, de David Wooster, de 16 de fevereiro de 1829. O texto se perdeu no incêndio do Escritório de Patentes de 1836."),
      ("Quem inventou a vassoura achatada?","É atribuída a Theodore Bates, da comunidade shaker de Watervliet, Nova York, em 1798. Não há patente dela."),
      ("Qual é a vassoura mais antiga do mundo?","Entre as datadas em museus, as vassourinhas de capim da tumba de Meketre, no Egito, de cerca de 1981 a 1975 a.C.")],
 fontes=F('meketre','museoegizio','broomshop','datamp-wooster','columbia-shaker','wiki-vise','nysm','popmech-vac','stewart-mop','tufting-pat'))

# ------------------------------------------------------------------ MERCADO
P4["mercado-de-vassouras"] = dict(
 h1="O mercado de vassouras hoje", crumb="Mercado de vassouras",
 title="O mercado de vassouras hoje: quanto o Brasil fabrica, quem exporta e onde se compra",
 desc="O mercado de vassouras com dados: R$ 177 milhões de receita das vassouras na indústria brasileira em 2024 (IBGE), o comércio mundial de vassouras de fibra (cerca de US$ 186 milhões), os canais de venda e a vassoura nos livros, filmes e jogos.",
 lead="Um mercado gigante em unidades e pequeno em dinheiro: a vassoura é barata, está em toda casa e quase nunca vira notícia. O que os dados mostram, e o que não mostram.",
 img="pop-gondola",
 html="""
<h2 id="brasil">No Brasil</h2>
<p>Pela pesquisa PIA-Produto do IBGE de 2024, as indústrias pesquisadas venderam 41,6 milhões de vassouras de qualquer material, com receita de <b>R$ 177,1 milhões</b>. Dividindo receita por unidades, a vassoura da primeira classe saiu da fábrica por cerca de R$ 4,25 em média, antes de impostos, frete e margem da loja. Veja <a href="/guias/quanto-custa-uma-vassoura">quanto custa uma vassoura</a>.</p>
<h2 id="mundo">No mundo</h2>
<p>O comércio internacional de vassouras e escovas de fibra vegetal (HS 9603.10) foi de cerca de <b>US$ 186 milhões</b> em 2024, segundo a base BACI, do CEPII, com China, Indonésia e México entre os maiores exportadores e Estados Unidos entre os maiores importadores. Vassouras de plástico entram em outro código, misturadas com outras escovas, por isso não há um número mundial só delas. Mais detalhes em <a href="/quantas-vassouras-existem">quantas vassouras existem</a>.</p>
<h2 id="onde">Onde se compra vassoura</h2>
<p>Não existe estatística pública de vendas de vassoura por canal no Brasil, então não fazemos ranking. Os canais que existem, e o que costuma ter em cada um:</p>
<ul>
<li><b>Supermercados e atacarejos:</b> vassouras de pelo e nylon, rodos e kits com pá.</li>
<li><b>Lojas de material de construção e home centers:</b> vassourões, vassouras de jardim, cabos avulsos e vassouras de teto.</li>
<li><b>Lojas de bairro, feiras livres e vendedores ambulantes:</b> piaçava, palha e vassouras artesanais.</li>
<li><b>Lojas virtuais e marketplaces:</b> a maior variedade, inclusive vassouras do mundo e modelos de silicone.</li>
<li><b>Cooperativas e projetos sociais:</b> vassouras de PET reciclado, como a cooperativa do Recife citada pelo Brasil de Fato.</li>
</ul>
{{fig:pop-gondola|Vassouras coloridas penduradas na gôndola de um mercado.}}
<h2 id="cultura">Livros, filmes e jogos</h2>
<p>A vassoura também é produto cultural: fantasia de Dia das Bruxas, vassoura de brinquedo, livros, filmes e videogames. Veja <a href="/vassouras-nos-livros">vassouras nos livros</a>, <a href="/vassouras-nos-quadrinhos">nos quadrinhos</a>, <a href="/vassouras-nos-desenhos-animados">nos desenhos</a>, <a href="/vassouras-no-cinema">no cinema</a> e <a href="/vassouras-voadoras">vassouras voadoras</a>, com o quadball e os jogos.</p>
<h2 id="tendencias">Para onde vai</h2>
<p>Fibras recicladas, cabos de metal, a concorrência dos robôs e o encolhimento da piaçava: as tendências, com fontes, estão no <a href="/futuro-da-vassoura">futuro da vassoura</a>.</p>
""",
 faq=[("Quanto fatura o mercado de vassouras no Brasil?","As indústrias pesquisadas pelo IBGE em 2024 tiveram R$ 177,1 milhões de receita com vassouras de qualquer material, segundo a PIA-Produto."),
      ("Quanto custa uma vassoura na fábrica?","Na média da pesquisa do IBGE de 2024, cerca de R$ 4,25 por unidade, antes de impostos, frete e margem da loja."),
      ("Onde se vende mais vassoura?","Não há estatística pública por canal. Supermercados, lojas de material de construção, feiras e marketplaces vendem tipos diferentes.")],
 fontes=F('ibge10476','baci-960310','wits-960310') + [("Brasil de Fato, Mulheres aliam sustentabilidade e geração de renda em fábrica de vassouras no Recife (2020)", "https://www.brasildefato.com.br/2020/08/05/mulheres-aliam-sustentabilidade-e-geracao-de-renda-em-fabrica-de-vassouras-no-recife/")])

# ------------------------------------------------------------------ MAPA
P4["mapa-das-vassouras"] = dict(
 h1="Mapa das vassouras", crumb="Mapa das vassouras", mapa=True,
 title="Mapa das vassouras do mundo: clique num país",
 desc="Um mapa interativo das vassouras do mundo: os 16 países com página própria, com o nome local da vassoura, o material e o link, e os maiores exportadores de vassouras de fibra vegetal em 2024.",
 lead="Toque num ponto para ver o nome da vassoura naquele país, o material e o link para a página completa.",
 img="mapa-globo",
 html="""
{{MAPA}}
<h2 id="como-ler">Como ler o mapa</h2>
<p>Os pontos amarelos são os 16 países com página própria neste site; os anéis marcam os cinco maiores exportadores de vassouras e escovas de fibra vegetal em 2024 (China, Sri Lanka, Indonésia, México e Sérvia), segundo o UN Comtrade. O contorno dos países vem do Natural Earth, de domínio público. Funciona sem internet de terceiros, sem cookies e sem chave de mapa.</p>
<p>Veja também <a href="/vassouras-do-mundo">vassouras pelo mundo</a>, <a href="/vassoura-em-outros-idiomas">a vassoura em outros idiomas</a> e <a href="/quantas-vassouras-existem">quantas vassouras existem</a>.</p>
""",
 faq=[("Quais países têm página no site?","Brasil, Estados Unidos, México, Reino Unido, Alemanha, Itália, Suécia, Rússia, Japão, China, Coreia, Vietnã, Filipinas, Índia, Nigéria e Marrocos.")],
 fontes=F('ne','wits-960310'))

# ------------------------------------------------------------------ FUTURO
P4["futuro-da-vassoura"] = dict(
 h1="O futuro da vassoura", crumb="Futuro da vassoura",
 title="O futuro da vassoura: plástico reciclado, robôs, fim da piaçava e o que ninguém sabe prever",
 desc="As tendências da vassoura com fontes: cerdas de PET reciclado, a queda da piaçava, a volta do sorgo artesanal, robôs aspiradores desde 2002, o fim dos sopradores a gasolina na Califórnia e por que não reproduzimos previsões de mercado pagas.",
 lead="Ninguém sabe o futuro da vassoura. O que dá para fazer é olhar as tendências que já estão nos dados e dizer de onde vem cada uma.",
 img="futuro-vassoura",
 html="""
{{fig:futuro-vassoura|Uma vassoura de cerdas coloridas num apartamento claro e moderno.}}
<h2 id="previsoes">Uma palavra sobre previsões</h2>
<p>Existem relatórios pagos que prometem o tamanho do “mercado global de vassouras” em 2030, com números que mudam muito de um para outro e métodos que não são públicos. Não reproduzimos esses números. As tendências abaixo são as que aparecem em dados abertos ou em fontes que mostram o seu método.</p>
<h2 id="pet">1. Cerdas de garrafa</h2>
<p>A vassoura de cerdas de PET reciclado já é comum no Brasil; uma cooperativa do Recife usa cerca de 20 garrafas por vassoura, segundo o Brasil de Fato. É provável que a fibra reciclada continue crescendo, puxada pelo preço e pelo apelo ambiental.</p>
<h2 id="piacava">2. A fibra natural encolhe</h2>
<p>A produção de piaçava registrada pelo IBGE caiu de 86.550 toneladas em 2005 para 4.978 toneladas em 2025, com uma quebra brusca entre 2016 e 2017 que o IBGE não explica. Nos Estados Unidos, a indústria de vassouras de sorgo também encolheu ao longo do século XX, como conta o Plainsman Herald. A vassoura de fibra natural tende a virar produto artesanal e de nicho.</p>
<h2 id="robos">3. Os robôs</h2>
<p>O robô aspirador existe desde o Trilobite, de 2001, e o Roomba, de 2002. Ele mudou a limpeza diária de pisos livres, mas não sobe escada, não varre quintal nem calçada. Veja os <a href="/concorrentes-da-vassoura">concorrentes da vassoura</a>.</p>
{{fig:conc-robo|Um robô aspirador e uma vassoura no mesmo piso.}}
<h2 id="silencio">4. Menos motor no quintal</h2>
<p>A Califórnia proibiu a venda de novos motores pequenos a gasolina, como os de sopradores de folhas, a partir de 2024, segundo a Junta de Recursos do Ar do estado. Mais cidades restringem sopradores por causa do ruído. Para o quintal, isso favorece sopradores elétricos e, quem diria, a vassoura de folhas.</p>
<h2 id="certo">O que é quase certo</h2>
<p>Que a vassoura vai continuar existindo. Ela não precisa de energia, custa pouco, serve em qualquer piso e é a primeira ferramenta de limpeza de quase todo mundo. Os <a href="/pros-e-contras-da-vassoura">prós e contras</a> explicam por quê.</p>
""",
 faq=[("A vassoura vai acabar?","Nada indica isso. Ela não precisa de energia, custa pouco e serve onde aspiradores e robôs não funcionam bem, como quintal e calçada."),
      ("Qual é a tendência das vassouras?","Cerdas de plástico reciclado, menos fibra natural (a piaçava caiu de 86.550 t em 2005 para 4.978 t em 2025) e a concorrência dos robôs aspiradores dentro de casa."),
      ("Existe previsão confiável para o mercado de vassouras?","Não encontramos previsão com método público. Relatórios pagos trazem números muito diferentes entre si.")],
 fontes=F('ibge289','plainsman','trilobite','roomba','carb-sore','carb-blowers') + [("Brasil de Fato, Mulheres aliam sustentabilidade e geração de renda em fábrica de vassouras no Recife (2020)", "https://www.brasildefato.com.br/2020/08/05/mulheres-aliam-sustentabilidade-e-geracao-de-renda-em-fabrica-de-vassouras-no-recife/")])

# ------------------------------------------------------------------ MURALHA
P4["quem-varre-a-grande-muralha"] = dict(
 h1="Quem varre a Grande Muralha da China?", crumb="Quem varre a Grande Muralha",
 title="Quem varre a Grande Muralha da China? Os varredores de Badaling e Mutianyu",
 desc="A Grande Muralha é varrida à mão: em Badaling, uma vassoura dura cerca de dez e poucos dias e o lixo desce nas costas em sacos de 25 a 50 kg; em Mutianyu, cada varredor cuida de um quilômetro. Com reportagens chinesas e os guardiões voluntários.",
 lead="Não tem robô nem caminhão: na Grande Muralha, a limpeza é feita com vassoura, pá, pinça e muita escada. O que dizem as reportagens chinesas.",
 img="muralha-vassoura",
 html="""
{{fig:muralha-vassoura|Uma vassoura de bambu encostada no parapeito de pedra de uma muralha antiga.}}
<h2 id="badaling">Badaling: a vassoura dura dez e poucos dias</h2>
<p>Badaling, perto de Pequim, é o trecho mais visitado. Uma reportagem do Workers’ Daily reproduzida pelo Chinanews em janeiro de 2026 descreve o trabalho dos garis: vassoura, pá e pinça de lixo, cascas de semente de girassol presas entre os tijolos que precisam ser tiradas uma a uma, sacos de 25 a 50 kg carregados escada abaixo cerca de três vezes por dia, uns 20 mil passos diários e uma frase que resume tudo: <b>uma vassoura se gasta em dez e poucos dias</b>.</p>
<p>Em 2017, o Beijing Evening News, também via Chinanews, contava mais de 60 pessoas na equipe de limpeza de Badaling, organizadas por trechos, e mais de 400 lixeiras. No verão, os tijolos passam de 50 °C; no inverno, não se usa sal para derreter gelo, para não danificar a muralha, e o gelo sai com pá de ferro.</p>
{{vid:muralha-varrendo|Um varredor de uniforme laranja varrendo folhas nos degraus de pedra da Grande Muralha.}}
{{fig:muralha-varrendo|Um varredor de uniforme laranja com vassoura e pá nos degraus da Grande Muralha.}}
<h2 id="mutianyu">Mutianyu: um quilômetro para cada um</h2>
<p>O jornal The Paper contou em 2017 a rotina de Wang Maohai, que trabalha em Mutianyu desde 1984. Cada varredor cuida de cerca de um quilômetro; as ferramentas são vassoura, pinça e gancho, e o lixo desce nos ombros. Nos feriados, o trecho junta de 2 a 3 toneladas de lixo por dia.</p>
<h2 id="guardioes">Os guardiões e os voluntários</h2>
<p>Nos trechos selvagens, sem bilheteria, quem cuida são moradores das aldeias próximas. A China Daily relatou em 2024 a equipe voluntária da aldeia de Shixia, ativa desde 2006, e os guardiões da muralha contratados pelas autoridades locais desde 2019, que recolhem lixo, vigiam o trecho e registram danos.</p>
<h2 id="vassoura">Que vassoura é essa?</h2>
<p>As reportagens falam em 扫帚 (sàozhou), a vassoura chinesa comum. Nas ruas e pátios da China, a vassoura de galhos de bambu e a de sorgo são as mais vistas; veja <a href="/mundo/china">a vassoura na China</a> e o <a href="/catalogo/vassoura-de-bambu">catálogo</a>.</p>
""",
 faq=[("Quem limpa a Grande Muralha da China?","Equipes de limpeza dos trechos turísticos, como Badaling e Mutianyu, e, nos trechos selvagens, guardiões contratados e voluntários das aldeias próximas."),
      ("Quanto dura uma vassoura na Grande Muralha?","Segundo uma reportagem do Workers' Daily de 2026, em Badaling uma vassoura se gasta em dez e poucos dias."),
      ("Quanto lixo a Grande Muralha junta?","Em Mutianyu, de 2 a 3 toneladas por dia nos feriados, segundo o jornal The Paper em 2017.")],
 fontes=F('cn-badaling-2026','cn-badaling-2017','paper-mutianyu','cd-keepers'))
