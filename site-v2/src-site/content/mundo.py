# Vassouras pelo mundo: páginas por país. Fatos com fonte; nada de números inventados.
REGIOES = {'americas': 'Américas', 'europa': 'Europa', 'asia': 'Ásia', 'africa': 'África'}
SRC = {
 'ibge289': ("IBGE, PEVS, tabela 289 (piaçava)", "https://sidra.ibge.gov.br/tabela/289"),
 'ibge10476': ("IBGE, PIA-Produto, tabela 10476", "https://servicodados.ibge.gov.br/api/v3/agregados/10476/metadados"),
 'embrapa-piacava': ("Embrapa, Manejo sustentável e ecologia de piaçava na Bahia", "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1168217/1/livreto-brilhante-Final.pdf"),
 'vassourinhas': ("Wikipédia, Vassourinhas (clube)", "https://pt.wikipedia.org/wiki/Vassourinhas_(clube)"),
 'kotobank-hoki': ("Kotobank, 箒 (hōki)", "https://kotobank.jp/word/%E7%AE%92-604051"),
 'kotobank-hokiboshi': ("Kotobank, 箒星 (hōkiboshi, cometa)", "https://kotobank.jp/word/%E7%AE%92%E6%98%9F-604060"),
 'azuma': ("Azuma, ほうきの種類と選び方 (tipos de vassoura e como escolher)", "https://azuma-kaitekihyakka.com/blog/jsr/%E7%B4%A0%E6%9D%90%E5%88%A5%EF%BC%81%E3%81%BB%E3%81%86%E3%81%8D%E3%81%AE%E9%81%B8%E3%81%B3%E6%96%B9/"),
 'iroha': ("Nihon Bunka Iroha Jiten, ほうき (箒)", "https://www.iroha-japan.net/iroha/B03_life/13_hoki.html"),
 'timeout-denbe': ("Time Out Tokyo, Shirokiya Denbe", "https://www.timeout.com/tokyo/shopping/shirokiya-denbe"),
 'sakasa': ("Omoide-kan, 逆さほうきのまじない (a simpatia da vassoura invertida)", "https://omoidekan.com/sakasahouki.html"),
 'tjf-soji': ("The Japan Forum, Mini Encyclopedia: Cleaning (掃除)", "https://www.tjf.or.jp/deai/contents/teacher/mini_en/html/soji.html"),
 'jnto-soji': ("JNTO, Cleaning Time at Japanese Schools", "https://education.jnto.go.jp/en/school-in-japan/school-life-in-japan/cleaning-time-at-japanese-schools/"),
 'chinadaily': ("China Daily, vassouras de sorgo da Mongólia Interior", "https://www.chinadaily.com.cn/a/202505/26/WS68341b0ea310a04af22c18b2.html"),
 'xinhua': ("Xinhua, ofício de vassouras em Lishu (Jilin)", "https://www.news.cn/culture/20250127/ba23651de3e4436899704026f8757c7d/c.html"),
 'chinaculture': ("chinaculture.org, Taboos of Chinese New Year", "https://en.chinaculture.org/focus/focus/2016chunjie/2016-01/04/content_655093.htm"),
 'nlb-cny': ("National Library Board Singapore, Chinese New Year taboos", "https://www.nlb.gov.sg/main/article-detail?cmsuuid=93731a7e-f34a-4caf-a67f-fd8ba72eb135"),
 'encykorea': ("Encyclopedia of Korean Culture (한국민족문화대백과사전), 비", "https://encykorea.aks.ac.kr/Article/E0025071"),
 'hani': ("Hankyoreh21, 자연이 만든 빗자루 (a vassoura que a natureza fez)", "https://h21.hani.co.kr/arti/culture/culture_general/12935.html"),
 'nhandan': ("Nhân Dân, vila de vassouras de đót", "https://nhandan.vn/xom-nghe-bo-choi-dot-giua-long-thanh-pho-post966113.html"),
 'vnexpress': ("VnExpress, a vila de Triều Khúc e as penas de galinha", "https://vnexpress.net/lang-lam-giau-tu-long-ga-long-vit-2284192.html"),
 'hatinh': ("Governo de Hà Tĩnh, Hà Ân e as vassouras de đót", "https://hatinh.gov.vn/vi/page/du-lich/diem-den/ha-an-cau-chuyen-que-nha-tu-nhung-bo-dot-moc-mac"),
 'walis': ("Wikipedia, Walis (fiber)", "https://en.wikipedia.org/wiki/Walis_(fiber)"),
 'mindanews': ("MindaNews, Tiger grass", "https://mindanews.com/photo-of-the-day/2018/03/tiger-grass/"),
 'rappler': ("Rappler, Filipino beliefs about death", "https://www.rappler.com/culture-desk/noteworthy/238770-filipinos-common-beliefs-about-death/"),
 'businessmirror': ("BusinessMirror, 15 Filipino superstitions still practiced today", "https://businessmirror.com.ph/2023/12/19/filipino-superstitions/"),
 'nehu': ("NEHU, Thysanolaena maxima: produção e comércio em Meghalaya", "http://dspace.nehu.ac.in/handle/123456789/12821"),
 'ambio': ("Ambio (Springer), From jhum to broom: Meghalaya", "https://link.springer.com/article/10.1007/s13280-015-0691-3"),
 'mint-dhanteras': ("Mint, Dhanteras: buy a jhaadu", "https://www.livemint.com/news/trends/dhanteras-2026-don-t-want-to-buy-gold-or-silver-buy-a-jhaadu-instead-here-s-what-it-means-and-its-significance-11793955504406.html"),
 'toi-dhanteras': ("The Times of India, Why families buy a jhadu on Dhanteras", "https://timesofindia.indiatimes.com/astrology/zodiacs-astrology/dhanteras-2026-why-families-buy-a-jhadu-next-to-gold-and-the-lakshmi-rules-that-come-with-it/articleshow/135547571.cms"),
 'britannica-aap': ("Britannica, Aam Aadmi Party", "https://www.britannica.com/topic/Aam-Aadmi-Party"),
 'hackney': ("Hackney Museum, Igbale", "https://museum-collection.hackney.gov.uk/object-2008-173"),
 'guardianng': ("The Guardian Nigeria, Broom business", "https://guardian.ng/features/broom-business-for-cleanliness-and-good-profit/"),
 'nation-ng': ("The Nation (Nigéria), The traditional, spiritual significance of broom", "https://thenationonlineng.net/the-traditional-spiritual-significance-of-broom/"),
 'ajol': ("AJOL, estudo sobre logotipos de partidos nigerianos", "https://ajol.info/index.php/ijcrh/article/view/259762"),
 'remodelista-ma': ("Remodelista, Moroccan palm leaf hand broom", "https://remodelista.com/products/moroccan-palm-leaf-hand-broom"),
 'maroskan': ("Maroskan, handwoven doum palm", "https://maroskan.com/en/handvaevede-tasker-af-doum-palme/"),
 'torino': ("Turismo Torino, Museo dalla Saggina alla Scopa", "https://turismotorino.org/it/visita/cosa-fare-e-vedere/musei-e-cultura/museo-dalla-saggina-alla-scopa"),
 'scopa-latim': ("Lewis & Short, scōpa", "https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionary-entries.atlas_v1:lat.ls.perseus-eng2-n43035/"),
 'monocle': ("Monocle, Iris Hantverk", "https://monocle.com/business/manufacturing/iris-hantverk-handmade-swedish-brushes/"),
 'remodelista-se': ("Remodelista, Iris Hantverk workshop", "https://www.remodelista.com/posts/iris-hantverk-brushes-brooms-stockholm-sweden-workshop"),
 'nt-hindhead': ("National Trust, History of Hindhead Commons", "https://www.nationaltrust.org.uk/visit/surrey/hindhead-commons-and-the-devils-punch-bowl/the-history-of-hindhead-commons-and-the-devils-punchbowl"),
 'wwwords': ("World Wide Words, Broom-squire", "https://www.worldwidewords.org/ww-bro4.html"),
 'etym-broom': ("Etymonline, broom", "https://www.etymonline.com/word/broom"),
 'aeon': ("Aeon, Broomstick weddings and the history of the Atlantic world (Tyler D. Parry)", "https://aeon.co/essays/broomstick-weddings-and-the-history-of-the-atlantic-world"),
 'aaihs': ("AAIHS, Jumping the Broom and the American Cultural Divide", "https://www.aaihs.org/jumping-the-broom-and-the-american-cultural-divide/"),
 'atlas-besen': ("Atlas Obscura, To sweep aside drinking regulations, Germans hang up broomsticks", "https://www.atlasobscura.com/articles/besens-wine-germany-broomstick"),
 'heilbronn': ("Stadt Heilbronn, Besenwirtschaften", "https://www.heilbronn.de/tourismus/wein/weingueter-in-heilbronn/besenwirtschaften.html"),
 'ru-venik': ("Wikipédia (russo), Хозяйственный веник", "https://ru.wikipedia.org/wiki/%D0%A5%D0%BE%D0%B7%D1%8F%D0%B9%D1%81%D1%82%D0%B2%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BD%D0%B8%D0%BA"),
 'ru-banya': ("Wikipédia (russo), Банный веник", "https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BD%D0%B8%D0%BA"),
 'nysm': ("New York State Museum, The Shakers: The Broom Industry", "https://exhibitions.nysm.nysed.gov/shakers/industry.html"),
 'nobles': ("Gregory H. Nobles, Commerce and Community (Journal of the Early Republic, 1984)", "https://doi.org/10.2307/3123149"),
 'plainsman': ("Plainsman Herald, The Rise and Fall of the U.S. Broom Industry", "https://plainsmanherald.com/2017/01/435/"),
 'arcola': ("Arcola, Illinois, Broom Corn Festival", "https://www.arcolaillinois.org/broom-corn"),
 'botsci': ("Botanical Sciences, Uso de Muhlenbergia macroura en la región de Perote, Veracruz", "https://doi.org/10.17129/botsci.1422"),
 'enciclovida': ("Enciclovida (Conabio), Zacatón (Muhlenbergia macroura)", "https://enciclovida.mx/especies/6040198.pdf"),
 'clarin': ("Clarín, Qué significa que te barran los pies", "https://www.clarin.com/internacional/significa-barran-pies-sale-supersticion_0_wKF2VOOr3Q.html"),
 'posta': ("POSTA México, ¿Qué pasa si te barren los pies?", "https://www.posta.com.mx/tamaulipas/que-pasa-si-te-barren-los-pies-la-popular-supersticion-que-persiste-en-tamaulipas/vl2088107"),
 'autocomplete': ("Google Autocompletar, consultado em 28/11/2026 (sugestões, não volume de busca)", "https://vassoura.com.br/o-que-o-mundo-pergunta"),
}
def S(*keys): return [SRC[k] for k in keys]

WORLD = [
 dict(slug="brasil", nome="Brasil", code="BR", regiao="americas", img="quintal-mangueira", vid="calcada-portuguesa",
  nomes="vassoura, vassourão, vassoura de piaçava, vassoura de pelo",
  materiais="Piaçava, palha de sorgo, nylon e PET", cabo="Longo, de rosca universal",
  resumo="O país da piaçava: fibra de palmeira para o quintal, pelo para o porcelanato e a vassoura atrás da porta.",
  html="""<p>No Brasil, a vassoura de casa tem quase sempre <strong>cabo longo e rosca universal</strong>, e cada casa costuma ter mais de uma: uma macia para dentro, uma dura para o quintal e a calçada. A dura, muitas vezes, é de <strong>piaçava</strong>, fibra tirada à mão de palmeiras nativas.</p>
{{fig:cozinha-brasileira|Vassoura de nylon numa cozinha com azulejos e filtro de barro.}}
<h2 id="materiais">Piaçava, palha e plástico</h2>
<p>A piaçava vem principalmente da piaçaveira (<i>Attalea funifera</i>), do sul da Bahia, e da <i>Leopoldinia piassaba</i>, da Amazônia. Em 2025, o país extraiu 4.978 toneladas de fibra, 93,8% delas na Bahia, segundo o IBGE. Ao lado dela, a vassoura de palha de sorgo e as de nylon e PET reciclado dominam as casas. Em 2024, a indústria brasileira produziu <strong>59,1 milhões de vassouras</strong> e 85,5 milhões de cabos de madeira (IBGE, PIA-Produto).</p>
{{fig:feira-livre|Barraca de vassouras numa feira livre.}}
<h2 id="rua">Na rua: o vassourão do gari</h2>
<p>As vassouras largas de limpeza urbana usam a piaçava mais grossa. É uma das imagens mais brasileiras da vassoura: o gari de uniforme laranja varrendo a sarjeta ao amanhecer, ou a calçada de pedra portuguesa depois do Carnaval.</p>
{{fig:gari-brasil|Gari varrendo a sarjeta ao amanhecer.}}
<h2 id="perguntas-br">O que o brasileiro pergunta</h2>
<p>No autocompletar do Google em português, as dúvidas são práticas: vassoura <em>para lavar placa solar</em>, <em>para lavar carro</em>, <em>para porcelanato</em>, <em>para tirar teia de aranha</em>. Ao lado delas, a cultura: <em>vassoura atrás da porta</em>, <em>vassoura de bruxa</em> (a doença do cacau baiano) e o ditado <em>vassoura nova varre bem</em>. Veja <a href="/o-que-o-mundo-pergunta">O que o mundo pergunta</a>.</p>
<h2 id="cultura-br">Cultura</h2>
<p>O frevo Vassourinhas, do Recife, a vassourinha da campanha de Jânio Quadros em 1960, a cidade de Vassouras (RJ) e a simpatia da vassoura atrás da porta estão em <a href="/vassoura-na-cultura">A vassoura na cultura brasileira</a> e em <a href="/supersticoes-com-vassoura">Superstições com vassoura</a>.</p>""",
  catalogo=["vassoura-de-piacava","vassoura-de-pelo","vassoura-de-palha","vassoura-de-gari"],
  faq=[("Qual é a vassoura mais típica do Brasil?","A de piaçava, feita com fibra de palmeiras nativas, para quintal e calçada. Dentro de casa, dominam as de nylon e as de pelo."),
       ("De onde vem a piaçava das vassouras?","Principalmente do sul da Bahia, que respondeu por 93,8% da extração em 2025, segundo o IBGE.")],
  fontes=S('ibge289','ibge10476','embrapa-piacava','vassourinhas','autocomplete')),

 dict(slug="estados-unidos", nome="Estados Unidos", code="US", regiao="americas", img="shaker-oficina", vid="sorgo-colheita",
  nomes="broom, corn broom, push broom, whisk broom", materiais="Sorgo-vassoura (broomcorn) e fibras sintéticas", cabo="Longo",
  resumo="Onde nasceram a vassoura de sorgo comercial e a vassoura achatada, e onde ainda se pula a vassoura no casamento.",
  html="""<p>Duas invenções americanas do fim do século XVIII mudaram a vassoura do mundo todo: a vassoura de <strong>sorgo-vassoura</strong> (broomcorn) feita em escala e a vassoura <strong>achatada</strong>, costurada, dos Shakers.</p>
{{fig:shaker-oficina|Oficina com vassouras achatadas penduradas num cabideiro de pinos.}}
<h2 id="broomcorn">Hadley, 1797</h2>
<p>Em 1797, Levi Dickinson, agricultor de Hadley, Massachusetts, plantou sorgo-vassoura, amarrou os ramos secos em cabos e fez de vinte a trinta vassouras, vendidas aos vizinhos. Por volta de 1800, ele e os filhos já faziam centenas por ano e vendiam até Pittsfield e New London, segundo o historiador Gregory Nobles. Em 1850, o censo industrial registrou 41 estabelecimentos de vassouras em Hadley.</p>
<h2 id="shakers">Os Shakers e a vassoura achatada</h2>
<p>O irmão Theodore Bates (1762–1846), da comunidade Shaker de Watervliet, Nova York, inventou uma prensa (vise) que segurava as cerdas de sorgo achatadas para que fossem costuradas com barbante. O formato varria melhor e virou padrão doméstico, segundo o New York State Museum. A fabricação de vassouras se tornou uma das principais indústrias dos Shakers.</p>
{{vid:sorgo-colheita|Plantação de sorgo-vassoura na colheita.}}
<h2 id="declinio">Arcola e o declínio</h2>
<p>Arcola, em Illinois, se apresenta como a “capital mundial do broomcorn” e faz todo ano o Broom Corn Festival. A produção americana de sorgo-vassoura despencou a partir dos anos 1970, quando o México passou a fornecer a fibra com mão de obra mais barata e duas colheitas por ano; depois do NAFTA, passaram a chegar vassouras prontas e de plástico.</p>
<h2 id="jumping">Jumping the broom</h2>
<p>“Pular a vassoura” no casamento é uma tradição associada às comunidades negras americanas. A pesquisa do historiador Tyler D. Parry encontra as raízes mais bem documentadas na Grã-Bretanha, sobretudo no País de Gales e entre comunidades romani britânicas; pessoas escravizadas nos Estados Unidos, impedidas de se casar legalmente, adotaram e transformaram o rito.</p>
{{fig:pular-vassoura|Vassoura enfeitada com fitas e flores num casamento.}}
<h2 id="perguntas-us">O que o americano pergunta</h2>
<p>Em inglês, o autocompletar mistura limpeza e outras coisas: <em>broom vs vacuum</em>, <em>broom vs mop</em>, <em>broom for pet hair</em>, <em>how to broom finish concrete</em> (o acabamento “vassourado” do concreto) e até <em>is a broom a lever</em>. As perguntas sobre a melhor vassoura do jogo Hogwarts Legacy aparecem no topo de “best broom”.</p>""",
  catalogo=["vassoura-de-palha","vassoura-shaker","vassourao"],
  faq=[("Quem inventou a vassoura achatada?","O Shaker Theodore Bates, de Watervliet (Nova York), com uma prensa que segurava as cerdas achatadas para a costura, por volta de 1798."),
       ("O que é jumping the broom?","Pular uma vassoura no casamento, tradição associada às comunidades negras americanas, com raízes documentadas na Grã-Bretanha.")],
  fontes=S('nobles','nysm','arcola','plainsman','aeon','aaihs','autocomplete')),

 dict(slug="mexico", nome="México", code="MX", regiao="americas", img="mexico-escoba", vid=None,
  nomes="escoba, escoba de mijo, escoba de raíz, escoba de palma, escobeta", materiais="Sorgo (mijo), raiz de zacatón, palma", cabo="Longo; escobetas sem cabo",
  resumo="Vassouras de sorgo, de palma e de raiz de capim, e a crença de que varrer os pés impede o casamento.",
  html="""<p>No México convivem a <strong>escoba de mijo</strong>, de sorgo-vassoura, a de <strong>palma</strong> e uma vassoura que quase não existe fora dali: a de <strong>raiz de zacatón</strong>.</p>
{{fig:mexico-escoba|Vassoura de varas e vassoura de palha num pátio com azulejos.}}
<h2 id="zacaton">A raiz de zacatón</h2>
<p>O zacatón (<i>Muhlenbergia macroura</i>) é uma gramínea mexicana de raiz fibrosa e dura. Estudos da região de Perote, em Veracruz, descrevem a extração da raiz para fazer vassouras, escovas e escovões, um uso tradicional registrado também pela Conabio.</p>
<h2 id="sorgo">O sorgo do vizinho</h2>
<p>A partir dos anos 1970, o México passou a fornecer boa parte do sorgo-vassoura usado nas fábricas dos Estados Unidos, com mão de obra mais barata e duas colheitas por ano. Nas buscas em espanhol aparecem “escoba de mijo de 7 hilos” e “de 8 hilos”: o número de costuras da vassoura achatada.</p>
<h2 id="crencas">Crenças</h2>
<p>No México e em boa parte da América Latina, diz-se que quem tem os pés varridos não se casa, ou se casa com um viúvo. A vassoura atrás da porta para a visita ir embora também é conhecida: <em>escoba detrás de la puerta</em> está entre as buscas mais completadas em espanhol. Veja <a href="/supersticoes-com-vassoura">Superstições com vassoura</a>.</p>""",
  catalogo=["escoba-de-raiz","vassoura-de-palha"],
  faq=[("Do que é feita a escoba de raíz?","Da raiz do zacatón (Muhlenbergia macroura), uma gramínea mexicana."),
       ("O que significa barrer los pies?","Na crença popular latino-americana, varrer os pés de alguém, principalmente de uma mulher solteira, impediria o casamento. Não tem base nenhuma.")],
  fontes=S('botsci','enciclovida','plainsman','clarin','posta','autocomplete')),

 dict(slug="reino-unido", nome="Reino Unido", code="GB", regiao="europa", img="cottage-europeu", vid="cottage-europeu",
  nomes="broom, besom, sweeping brush", materiais="Urze e bétula (besom), sorgo e sintéticos", cabo="Longo",
  resumo="A pátria do besom e da palavra broom, que nasceu do nome de um arbusto.",
  html="""<p>A palavra inglesa <strong>broom</strong> vem do inglês antigo <em>brōm</em>, nome de um arbusto de flores amarelas (a giesta). O sentido de “vassoura” surgiu no século XIV, porque as vassouras eram feitas com os ramos dessa planta, segundo o Etymonline.</p>
{{fig:cottage-europeu|Besom de bétula encostado na parede de pedra de um chalé.}}
<h2 id="besom">O besom</h2>
<p>O besom é um feixe de galhos finos, de urze ou bétula, amarrado num cabo de madeira. É a vassoura dos quintais e jardins britânicos e, depois, das ilustrações de bruxas. Veja o <a href="/catalogo/besom">besom no catálogo</a>.</p>
<h2 id="squires">Os broom squires</h2>
<p>Em Surrey, em volta do vale Devil’s Punch Bowl, em Hindhead, viviam os <em>broom squires</em>, artesãos pobres que faziam vassouras de urze e bétula e as vendiam na região. Segundo o National Trust, o último deles, George Mayes, morreu em 1939.</p>
{{vid:cottage-europeu|Folhas de outono passando pelo besom encostado no chalé.}}
<h2 id="ditados">Ditados e casamentos</h2>
<p>“A new broom sweeps clean”, a vassoura nova varre bem, é o mesmo ditado do Brasil. E as raízes mais bem documentadas do casamento em que os noivos pulam uma vassoura estão no País de Gales e entre comunidades romani britânicas, segundo a pesquisa de Tyler D. Parry.</p>""",
  catalogo=["besom","vassoura-de-galhos"],
  faq=[("De onde vem a palavra broom?","Do inglês antigo brōm, nome do arbusto giesta, cujos ramos eram usados para fazer vassouras."),
       ("O que era um broom squire?","Um artesão das charnecas inglesas, como Hindhead, em Surrey, que fazia vassouras de urze e bétula.")],
  fontes=S('etym-broom','nt-hindhead','wwwords','aeon')),

 dict(slug="alemanha", nome="Alemanha", code="DE", regiao="europa", img="besom", vid=None,
  nomes="Besen, Reisigbesen, Handfeger", materiais="Galhos (Reisig), crina e fibras naturais", cabo="Longo; Handfeger de mão",
  resumo="Onde uma vassoura pendurada na porta avisa que o vinho do produtor está servido.",
  html="""<p>Na Alemanha, a vassoura de galhos se chama <strong>Reisigbesen</strong>, e a vassourinha de mão, que acompanha a pá, é o <strong>Handfeger</strong>. Mas a vassoura mais famosa do país fica pendurada na porta.</p>
{{fig:besom|Vassoura de galhos amarrados.}}
<h2 id="besenwirtschaft">Besenwirtschaft, a taverna da vassoura</h2>
<p>No sudoeste do país, produtores de vinho abrem por algumas semanas do ano uma taverna simples na própria casa, a <strong>Besenwirtschaft</strong>. Uma vassoura, muitas vezes de galhos e às vezes enfeitada com fitas, pendurada sobre a entrada, avisa que está aberta e servindo o vinho da casa com comida regional. Cidades como Heilbronn publicam a lista das que estão abertas.</p>
<h2 id="palavras">Nas buscas</h2>
<p>No autocompletar em alemão, “Besen” aparece colado a outras palavras: <em>Besenwirtschaft</em>, <em>Besenheide</em> (a urze, planta das vassouras) e <em>Besenstrich</em>, o acabamento vassourado do concreto.</p>""",
  catalogo=["besom","vassourinha-de-mao"],
  faq=[("O que é uma Besenwirtschaft?","Uma taverna sazonal de produtor de vinho no sudoeste da Alemanha. Uma vassoura pendurada na entrada avisa que ela está aberta.")],
  fontes=S('atlas-besen','heilbronn','autocomplete')),

 dict(slug="italia", nome="Itália", code="IT", regiao="europa", img="scopa-di-saggina", vid=None,
  nomes="scopa, scopa di saggina, granata", materiais="Sorgo-vassoura (saggina)", cabo="Longo",
  resumo="A scopa di saggina do Piemonte e do Vêneto, e um museu inteiro dedicado a ela.",
  html="""<p>O italiano <strong>scopa</strong>, como o espanhol <em>escoba</em>, vem do latim <em>scopae</em>, “ramos finos”, e por extensão a vassoura feita com eles.</p>
{{fig:scopa-di-saggina|Scopa di saggina.}}
<h2 id="saggina">A scopa di saggina</h2>
<p>Até os anos 1950, o Canavese, no Piemonte, e o Polesine, no Vêneto, eram conhecidos pelas vassouras de saggina, o sorgo-vassoura. Em Turim, o Museo dalla Saggina alla Scopa mostra o cultivo, a colheita e a fabricação. Poucos artesãos seguem no ofício.</p>
<h2 id="hoje">Hoje</h2>
<p>No autocompletar em italiano, “scopa” é quase sempre <em>scopa elettrica</em>, o aspirador vertical sem fio. A vassoura de saggina virou peça de artesanato.</p>""",
  catalogo=["scopa-di-saggina","vassoura-de-palha"],
  faq=[("De onde vem a palavra scopa?","Do latim scopae, ramos finos, e por extensão a vassoura feita com eles. Escoba, em espanhol, tem a mesma origem.")],
  fontes=S('torino','scopa-latim','autocomplete')),

 dict(slug="suecia", nome="Suécia", code="SE", regiao="europa", img="suecia-kvast", vid=None,
  nomes="kvast, sopkvast, borste", materiais="Bétula, crina, fibras naturais", cabo="Longo e de mão",
  resumo="Vassouras e escovas amarradas à mão por artesãos com deficiência visual desde o século XIX.",
  html="""<p>Em sueco, vassoura é <strong>kvast</strong>. A de bétula fica do lado de fora da porta, para tirar a neve das botas; dentro de casa, escovas de crina e fibra natural.</p>
{{fig:suecia-kvast|Vassoura de bétula na neve, ao lado da entrada de um chalé.}}
<h2 id="iris">Iris Hantverk</h2>
<p>Em Estocolmo, a Iris Hantverk nasceu das oficinas de escovas para pessoas cegas do fim do século XIX. Até hoje, artesãos com deficiência visual amarram vassouras e escovas à mão, vendidas em lojas de design do mundo todo, segundo a revista Monocle.</p>""",
  catalogo=["vassoura-de-galhos","vassourinha-de-mao"],
  faq=[("Como se diz vassoura em sueco?","Kvast. A vassourinha de varrer é sopkvast.")],
  fontes=S('monocle','remodelista-se')),

 dict(slug="russia", nome="Rússia", code="RU", regiao="europa", img="vassoura-curta-longa", vid=None,
  nomes="веник (vénik), метла (metlá)", materiais="Galhos e, mais tarde, sorgo; bétula para o banho", cabo="Curto (vénik) ou longo (metlá)",
  resumo="Duas palavras para vassoura: o vénik curto, de dentro de casa, e a metlá de cabo longo, da rua.",
  html="""<p>O russo distingue duas vassouras. O <strong>vénik</strong> é o feixe curto, sem cabo longo, usado curvado dentro de casa. A <strong>metlá</strong> é a vassoura de galhos com cabo longo, da rua e do quintal.</p>
{{fig:vassoura-curta-longa|Vassoura curta de feixe e vassoura de cabo longo, lado a lado.}}
<h2 id="materiais">Do galho ao sorgo</h2>
<p>Segundo a enciclopédia em russo, até o século XIX o vénik doméstico era feito de ramos novos e flexíveis de árvores e arbustos; o sorgo-vassoura só virou o material mais comum depois.</p>
<h2 id="banya">O vénik da banya</h2>
<p>Há ainda um terceiro vénik, que não varre: o feixe de folhas de bétula (ou carvalho) usado na banya, a sauna russa, para bater de leve na pele e mover o vapor.</p>""",
  catalogo=["vassoura-de-galhos","vassourinha-de-mao",'venik'],
  faq=[("Qual a diferença entre vénik e metlá?","O vénik é a vassoura curta de dentro de casa; a metlá, a de galhos com cabo longo, para a rua.")],
  fontes=S('ru-venik','ru-banya')),

 dict(slug="japao", nome="Japão", code="JP", regiao="asia", img="templo-japones", vid="templo-japones",
  nomes="箒 hōki: zashiki-bōki, te-bōki, nagae-bōki, take-bōki, shuro-bōki, Edo hōki", materiais="Sorgo e hōkigusa, fibra de palmeira shuro, bambu", cabo="Curto, médio e longo",
  resumo="Uma vassoura para cada lugar: tatame, mesa, jardim e templo, e a mesma simpatia brasileira da vassoura invertida.",
  html="""<p>No Japão, o <strong>hōki</strong> se escolhe pelo lugar. As vassouras de dentro de casa, para tatame, são as <strong>zashiki-bōki</strong>: a de sorgo, como a Edo hōki, é firme; a de fibra da palmeira <strong>shuro</strong>, macia, segura o pó fino. A <strong>te-bōki</strong> é curta, para mesa e cantos; a <strong>take-bōki</strong>, de galhos de bambu, varre folhas no jardim.</p>
{{fig:templo-japones|Vassoura de bambu encostada na varanda de madeira de um templo.}}
<h2 id="cabo">Curta, média ou longa</h2>
<p>A fabricante japonesa Azuma orienta escolher pelo jeito de varrer, não pela altura: cerca de 120 cm ou mais para varrer em pé com as duas mãos; perto de 90 cm para não curvar as costas; perto de 70 cm, a curta, para uma mão e lugares estreitos.</p>
{{vid:templo-japones|Folhas de bordo caindo sobre o cascalho do templo.}}
<h2 id="edo">A Edo hōki</h2>
<p>Em Tóquio, a Shirokiya Denbe, fundada em 1830, é especializada na vassoura de Edo: cabo de bambu e cerdas de sorgo escolhidas haste por haste.</p>
{{fig:edo-hoki-loja|Vassouras de sorgo penduradas nas vigas de uma pequena loja.}}
<h2 id="escola">Quem limpa a escola são os alunos</h2>
<p>Em muitas escolas japonesas, os próprios alunos limpam a sala e os corredores, em turnos, com vassoura e pano; no fim do período, há uma faxina geral, a ōsōji, segundo a The Japan Forum e o JNTO.</p>
<h2 id="crencas">A vassoura invertida e o cometa</h2>
<p>A simpatia é a mesma do Brasil: o <strong>sakasa-bōki</strong>, vassoura de cabeça para baixo escondida da vista da visita, às vezes coberta com um pano, para “varrer para fora” quem não vai embora. E o cometa, em japonês, é <strong>hōkiboshi</strong>, a “estrela-vassoura”, pela cauda.</p>""",
  catalogo=["edo-hoki","shuro-hoki","take-boki"],
  faq=[("Qual vassoura japonesa é para tatame?","A zashiki-bōki: de sorgo (como a Edo hōki), mais firme, ou de shuro, mais macia."),
       ("Existe vassoura atrás da porta no Japão?","Existe: o sakasa-bōki, a vassoura de cabeça para baixo para a visita demorada ir embora.")],
  fontes=S('kotobank-hoki','azuma','iroha','timeout-denbe','tjf-soji','jnto-soji','sakasa','kotobank-hokiboshi')),

 dict(slug="china", nome="China", code="CN", regiao="asia", img="patio-chines", vid="patio-chines",
  nomes="扫帚 sàozhou, 扫把 sàobǎ, 笤帚 tiáozhou", materiais="Sorgo, bambu", cabo="Curto (sorgo, de dentro) e longo (bambu, de rua)",
  resumo="Vassoura de sorgo trançada como patrimônio, vassoura de bambu na rua e a regra de não varrer no Ano-Novo.",
  html="""<p>Na China, a vassoura tradicional de dentro de casa é de <strong>sorgo</strong>; nas ruas, parques e pátios aparecem os grandes feixes de <strong>galhos de bambu</strong>.</p>
{{fig:patio-chines|Vassoura de bambu e vassoura de sorgo num pátio com portas vermelhas.}}
<h2 id="sorgo">A vassoura de sorgo como patrimônio</h2>
<p>Na Mongólia Interior, a técnica de trançar vassouras de sorgo, em mais de dez etapas, é registrada como patrimônio cultural imaterial local, segundo o China Daily. Em Lishu, na província de Jilin, uma família passa o ofício há seis gerações, segundo a Xinhua.</p>
{{vid:patio-chines|Folhas de ginkgo caindo no pátio.}}
<h2 id="ano-novo">Não varrer no Ano-Novo</h2>
<p>A casa é limpa antes do Ano-Novo chinês, e as vassouras são guardadas na véspera. No primeiro dia, não se varre, para não “varrer para fora” a sorte que acabou de chegar; se for preciso, varre-se para o centro e deixa-se a sujeira num canto.</p>
{{fig:bambu-parque|Vassoura gigante de bambu encostada numa árvore, ao lado de folhas.}}
<h2 id="buscas">Nas buscas</h2>
<p>No autocompletar em chinês, aparecem a pronúncia e a escrita de 扫帚 e o <em>fengshui</em> da vassoura: onde guardá-la, se pode ficar na cozinha ou perto da porta. E 扫帚星, a “estrela-vassoura”, é o cometa, como no Japão.</p>""",
  catalogo=["vassoura-das-pradarias","vassoura-de-bambu"],
  faq=[("Por que não se varre no Ano-Novo chinês?","Pela crença de que varrer no primeiro dia leva embora a sorte que chegou com o ano novo.")],
  fontes=S('chinadaily','xinhua','chinaculture','nlb-cny','autocomplete')),

 dict(slug="coreia-do-sul", nome="Coreia", code="KR", regiao="asia", img="coreia-bitjaru", vid=None,
  nomes="빗자루 bitjaru, 비 bi: 수수비, 댑싸리비, 갈대비, 싸리비", materiais="Sorgo, bassia (댑싸리), junco, lespedeza (싸리)", cabo="Curto",
  resumo="Uma vassoura de planta para cada cômodo: sorgo na cozinha, junco no quarto, galhos no pátio.",
  html="""<p>A tradição coreana tinha uma vassoura de planta diferente para cada lugar da casa, segundo a Encyclopedia of Korean Culture.</p>
{{fig:coreia-bitjaru|Vassoura curta de feixe e pá no assoalho de madeira de uma casa tradicional.}}
<h2 id="tipos">Os tipos</h2>
<ul><li><strong>Susubi</strong> (수수비): do talo do sorgo, depois de tirados os grãos, para o chão da cozinha.</li><li><strong>Daepssaribi</strong> (댑싸리비): da planta inteira de bassia, cheia de galhos, para o pátio.</li><li><strong>Galdaebi</strong> (갈대비): das espigas de junco cozidas e secas, macia, para o quarto.</li><li><strong>Ssaribi</strong> (싸리비): de galhos secos de lespedeza, para o pátio, que faz “ssa-ssa” ao varrer.</li></ul>
<h2 id="hoje">Hoje</h2>
<p>No autocompletar em coreano, as buscas são por <em>tipos de vassoura</em>, <em>vassoura e pá</em> e recomendações para dentro de casa e de silicone, ao lado das vassouras de Harry Potter e de Hogwarts Legacy.</p>""",
  catalogo=["bitjaru"],
  faq=[("Do que eram feitas as vassouras coreanas?","De plantas: sorgo, bassia, junco e galhos de lespedeza, cada uma para um lugar da casa.")],
  fontes=S('encykorea','hani','autocomplete')),

 dict(slug="vietna", nome="Vietnã", code="VN", regiao="asia", img="vietna-bicicleta", vid=None,
  nomes="chổi đót, chổi lông gà, chổi chít, chổi rơm", materiais="Capim đót, penas de galinha e pato, palha", cabo="Curto e médio",
  resumo="Vassoura de capim amarrada à mão e espanadores de pena, vendidos de bicicleta nas ruas.",
  html="""<p>A <strong>chổi đót</strong>, feita com as flores secas do capim đót, é a vassoura de dentro de casa do Vietnã. Ainda é amarrada à mão em vilas como Hà Ân, em Hà Tĩnh.</p>
{{fig:vietna-bicicleta|Bicicleta carregada de vassouras de capim e espanadores numa rua antiga de Hanói.}}
<h2 id="penas">As penas de Triều Khúc</h2>
<p>Perto de Hanói, a vila de Triều Khúc faz há quase três séculos espanadores e vassouras de pena de galinha e de pato, segundo a VnExpress. As duas tradições perdem espaço para a vassoura de plástico.</p>
<h2 id="buscas">Nas buscas</h2>
<p>No autocompletar em vietnamita aparecem as perguntas de quem compra: de que planta é feita a chổi đót, se tem cabo de bambu, de madeira ou de plástico, e se é a versão longa.</p>""",
  catalogo=["choi-dot"],
  faq=[("O que é chổi đót?","A vassoura vietnamita de capim đót, feita com as flores secas da planta amarradas à mão.")],
  fontes=S('nhandan','vnexpress','hatinh','autocomplete')),

 dict(slug="filipinas", nome="Filipinas", code="PH", regiao="asia", img="walis-tingting", vid=None,
  nomes="walis, walis tingting, walis tambo", materiais="Nervuras de folha de coqueiro, capim-tigre", cabo="Sem cabo ou curto",
  resumo="Duas vassouras em cada casa e a regra de não varrer à noite nem durante o velório.",
  html="""<p>Nas Filipinas, cada casa costuma ter duas <strong>walis</strong>. A <strong>walis tingting</strong>, feixe das nervuras finas das folhinhas do coqueiro, amarrado pela ponta grossa, varre o quintal. A <strong>walis tambo</strong>, das hastes floridas do capim-tigre presas a um cabo, varre dentro de casa.</p>
{{fig:walis-tingting|Walis tingting.}}
<h2 id="crencas">Crenças</h2>
<p>Varrer à noite seria varrer a sorte para fora. Durante o velório, a família não varre a casa, para não “varrer” o espírito de quem morreu nem atrair outra morte; o lixo é recolhido à mão.</p>
{{fig:walis-tambo|Walis tambo.}}""",
  catalogo=["walis-tingting","walis-tambo"],
  faq=[("Por que não se varre durante o velório nas Filipinas?","Pela crença de que varrer levaria o espírito do morto ou atrairia outra morte na família.")],
  fontes=S('walis','mindanews','rappler','businessmirror')),

 dict(slug="india", nome="Índia", code="IN", regiao="asia", img="india-jhaadu", vid=None,
  nomes="झाड़ू jhaadu, phool jhaadu", materiais="Capim-vassoura (Thysanolaena maxima)", cabo="Curto, sem cabo",
  resumo="A jhaadu curta, a vassoura comprada no Dhanteras e o símbolo de um partido.",
  html="""<p>A <strong>jhaadu</strong> mais comum nas casas indianas é um feixe curto, sem cabo longo, usado curvado. A macia, <strong>phool jhaadu</strong>, é feita de capim-vassoura.</p>
{{fig:india-jhaadu|Vassoura macia de capim e vassoura dura de nervuras sobre piso de granilite.}}
<h2 id="capim">O capim-vassoura de Meghalaya</h2>
<p>O capim <i>Thysanolaena maxima</i> é um produto florestal importante no estado de Meghalaya, no nordeste da Índia, cultivado e vendido como matéria-prima de vassouras, segundo estudos da North-Eastern Hill University. Pesquisadores também registram que o cultivo tomou áreas antes usadas para roças de alimento.</p>
<h2 id="dhanteras">A vassoura do Dhanteras</h2>
<p>No Dhanteras, que abre as festas do Diwali, muitas famílias compram uma vassoura nova, ao lado do ouro e da prata: varrer a pobreza e a sujeira e preparar a casa para Lakshmi, deusa da prosperidade. Por isso, a vassoura não deve ser tocada com os pés. Não por acaso, a busca em hindi mais completada sobre vassoura é <em>quando comprar uma vassoura</em>.</p>
<h2 id="politica">A vassoura na política</h2>
<p>Em 2013, a Comissão Eleitoral deu ao partido Aam Aadmi o símbolo da vassoura, com a promessa de “varrer” a corrupção, como a vassourinha de Jânio Quadros no Brasil de 1960.</p>""",
  catalogo=["phool-jhaadu"],
  faq=[("Por que se compra vassoura no Dhanteras?","Pela tradição de varrer a pobreza e preparar a casa para Lakshmi, deusa da prosperidade."),
       ("O que é phool jhaadu?","A vassoura macia de capim-vassoura (Thysanolaena maxima), comum nas casas indianas.")],
  fontes=S('nehu','ambio','mint-dhanteras','toi-dhanteras','britannica-aap','autocomplete')),

 dict(slug="nigeria", nome="Nigéria e África Ocidental", code="NG", regiao="africa", img="africa-vassoura-curta", vid="africa-vassoura-curta",
  nomes="igbale (iorubá), azịza (igbo)", materiais="Nervuras de folha de palmeira", cabo="Curto, sem cabo",
  resumo="O feixe curto de nervuras de palmeira, o chão de terra varrido em desenho e a vassoura de um partido.",
  html="""<p>A <strong>igbale</strong>, como é chamada em iorubá, é um feixe de nervuras de folha de palmeira, sem as folhinhas, amarrado. Curta, é usada curvado para varrer o chão de casa, o pátio e as teias de aranha. Em igbo, a vassoura é <strong>azịza</strong>.</p>
{{fig:africa-vassoura-curta|Pátio de terra vermelha varrida, com a vassoura curta de nervuras de palmeira no chão.}}
<h2 id="oficio">Um ofício</h2>
<p>Fazer vassouras é um ofício comum em várias regiões, com as nervuras tiradas das folhas, secas, amarradas e vendidas nos mercados, segundo o jornal The Guardian Nigeria. O Hackney Museum, em Londres, guarda uma igbale na coleção.</p>
{{vid:africa-vassoura-curta|Marcas de vassoura na terra vermelha do pátio.}}
<h2 id="simbolo">Símbolo</h2>
<p>A vassoura é o símbolo do All Progressives Congress, partido nigeriano. Estudos sobre os logotipos partidários do país ligam a escolha ao fato de a vassoura ser um objeto que todo mundo reconhece; ela também carrega sentidos tradicionais e espirituais, segundo o jornal The Nation.</p>""",
  catalogo=["igbale"],
  faq=[("O que é uma igbale?","A vassoura curta iorubá, feita de nervuras de folha de palmeira amarradas.")],
  fontes=S('hackney','guardianng','nation-ng','ajol')),

 dict(slug="marrocos", nome="Marrocos", code="MA", regiao="africa", img="marrocos-palma", vid=None,
  nomes="vassoura de palma; em árabe, miknasa (مكنسة)", materiais="Folhas secas de palmeira, palmeira-anã (doum)", cabo="Curto, trançado",
  resumo="Vassouras de mão de folha de palmeira, do mesmo material da cestaria tradicional.",
  html="""<p>No Marrocos, vassouras de mão de <strong>folhas secas de palmeira</strong>, com o cabo trançado, são feitas artesanalmente e hoje também vendidas em lojas de design no exterior. A fibra da palmeira-anã, o <strong>doum</strong>, é a mesma da cestaria tradicional do país.</p>
{{fig:marrocos-palma|Vassoura curta de palma num pátio de riad com piso de azulejos.}}""",
  catalogo=["vassoura-de-palma"],
  faq=[("Do que é feita a vassoura marroquina?","De folhas secas de palmeira, inclusive da palmeira-anã (doum), com o cabo trançado.")],
  fontes=S('remodelista-ma','maroskan')),
]
for w in WORLD:
    w['nomes_curto'] = w['nomes']
