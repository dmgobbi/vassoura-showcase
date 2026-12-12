# Páginas da rodada 3: história, cinema, superstições, o que o mundo pergunta, Brasil e o mundo, laboratório.
from content.mundo import SRC
def S(*k): return [SRC[x] for x in k]
X = {
 'meketre': ("The Metropolitan Museum of Art, Brush (tumba de Meketre, Reino Médio)", "https://www.metmuseum.org/art/collection/search/562010"),
 'museoegizio': ("Museo Egizio, Broom", "https://collezioni.museoegizio.it/en-GB/material/S_7669"),
 'infopedia': ("Infopédia, vassoura (etimologia)", "https://www.infopedia.pt/dicionarios/lingua-portuguesa/vassoura"),
 'guinness': ("Guinness World Records, Oldest depiction of a witch on a broomstick", "https://www.guinnessworldrecords.com/world-records/722313-oldest-depiction-of-a-witch-on-a-broomstick"),
 'conversation': ("The Conversation, Can witches fly? (Michael D. Bailey)", "https://theconversation.com/can-witches-fly-a-historian-unpacks-the-medieval-invention-and-skepticism-of-the-witch-on-a-broomstick-222472"),
 'tatter': ("TATTER, Brooms: A Broad Sweep", "https://tatter.org/brooms-a-broad-sweep/"),
 'wiki-vise': ("Wikipedia, Shaker broom vise", "https://en.wikipedia.org/wiki/Shaker_broom_vise"),
 'iastate': ("Daniel E. Jones, Broom corn and brooms (Iowa State University)", "https://dr.lib.iastate.edu/server/api/core/bitstreams/008d37ae-0706-4e3d-a298-da4eb97674a0/content"),
 'melies': ("Wikipedia, The Witch (1906 film)", "https://en.wikipedia.org/wiki/The_Witch_(1906_film)"),
 'enyedi': ("Delia Enyedi, Screenwritten Spells: Portrayals of the Witch in Early Cinema (Studia UBB Dramatica, 2020)", "https://dramatica.ro/index.php/j/article/download/39/31/63"),
 'tcm-haxan': ("TCM, Insider Info: Häxan (1922)", "https://www.tcm.com/articles/cinematic-insights/185010/insider-info-haxan-1922"),
 'bbc-haxan': ("BBC Culture, Why documentary horror Häxan still terrifies", "https://www.bbc.com/culture/article/20220906-why-documentary-horror-haxan-still-terrifies-a-century-on"),
 'wdfm': ("The Walt Disney Family Museum, Fantasia in Eight Parts: The Sorcerer's Apprentice", "https://www.waltdisney.org/blog/fantasia-eight-parts-sorcerers-apprentice"),
 'wiki-apprentice': ("Wikipedia, The Sorcerer's Apprentice", "https://en.wikipedia.org/wiki/The_Sorcerer's_Apprentice"),
 'wiki-dukas': ("Wikipedia, The Sorcerer's Apprentice (Dukas)", "https://en.wikipedia.org/wiki/The_Sorcerer%27s_Apprentice_(Dukas)"),
 'wiki-bedknobs': ("Wikipedia, Bedknobs and Broomsticks", "https://en.wikipedia.org/wiki/Bedknobs_and_Broomsticks"),
 'ghibli': ("Studio Ghibli, Kiki's Delivery Service", "https://studioghibli.jp/films/kikis-delivery-service/"),
 'wiki-kiki-novel': ("Wikipedia, Kiki's Delivery Service (novel)", "https://en.wikipedia.org/wiki/Kiki%27s_Delivery_Service_(novel)"),
 'd23-hocus': ("D23, 13 Bewitching Props from Hocus Pocus", "https://d23.com/hocus-pocus-archives-items/"),
 'hp-broom': ("Harry Potter (Wizarding World), Broomstick", "https://www.harrypotter.com/fact-file/objects/broomstick"),
 'hp-lexicon': ("Harry Potter Lexicon, Nimbus 2000", "https://www.hp-lexicon.org/thing/nimbus-racing-broom-company/nimbus-2000/"),
 'folha-castelo': ("Folha de S.Paulo, Conheça os bruxos do Castelo Rá-Tim-Bum (07/05/1994)", "https://www1.folha.uol.com.br/fsp/1994/5/07/folhinha/4.html"),
 'wiki-batb': ("Wikipedia, List of Disney's Beauty and the Beast characters", "https://en.wikipedia.org/wiki/List_of_Disney%27s_Beauty_and_the_Beast_characters"),
 'wiki-oz': ("Wikipedia, The Wizard of Oz (1939 film)", "https://en.wikipedia.org/wiki/The_Wizard_of_Oz_(1939_film)"),
 'terra-sup': ("Terra, 39 superstições para adotar (ou não) em casa", "https://www.terra.com.br/vida-e-estilo/casa-e-decoracao/39-supersticoes-para-adotar-ou-nao-em-casa,356c4aea2efe65ed6486e45c6f85f991wkbrpm1q.html"),
 'ck12': ("CK-12, Is a broom a third class lever?", "https://www.ck12.org/flexi/physical-science/lever/is-a-broom-a-third-class-lever/"),
 'rsquality': ("RS Quality, Flagged vs Unflagged Bristles", "https://rsquality.com/blog/post/flagged-vs-unflagged-bristles"),
 'fuller': ("Fuller Brush, Deconstructing the Modern Broom", "https://fuller.com/blogs/cleaning-solutions/deconstructing-the-modern-broom"),
 'nelson': ("Nelson-Jameson, Flagged vs Unflagged for Food Safety", "https://ww2.nelsonjameson.com/blog/broom-bristle-options-flagged-vs-unflagged-for-food-safety"),
 'mcgill-curling': ("McGill Office for Science and Society, Why do curlers sweep?", "https://www.mcgill.ca/oss/article/technology-you-asked/why-do-curlers-sweep"),
 'pmc-curling': ("Bradley, The Sports Science of Curling: A Practical Review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3761524/"),
 'wc-brushes': ("World Curling, Specifications for brushes in elite curling", "https://worldcurling.org/brushes/"),
 'reddit1': ("Reddit r/CleaningTips, Broom recommendations?", "https://www.reddit.com/r/CleaningTips/comments/va8m9m/broom_recommendations/"),
 'reddit2': ("Reddit r/CleaningTips, Straw brooms or synthetic brooms?", "https://www.reddit.com/r/CleaningTips/comments/vpvftv/which_do_you_prefer_and_why_straw_brooms_or/"),
 'embrapa-fogo': ("Embrapa, lança-chamas (vassoura de fogo) para controle de plantas", "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/433190/1/CUsersPiazzonDocuments17245.pdf"),
}
SRC.update(X)

P3 = {}

P3["historia-da-vassoura"] = dict(
 h1="História da vassoura", crumb="História da vassoura",
 title="História da vassoura: do Egito antigo à vassoura de plástico",
 desc="A história da vassoura com fontes: a vassourinha de capim de uma tumba egípcia de cerca de 1980 a.C., a palavra latina, a bruxa de 1451, o sorgo de Hadley em 1797, a vassoura achatada dos Shakers e a indústria de hoje.",
 lead="Quatro mil anos de varrer, contados pelo que sobrou: objetos de museu, palavras, manuscritos e censos.",
 img="museu-vassoura-antiga",
 html="""
<p>A vassoura é tão antiga e tão comum que quase não deixou registro. O que se sabe vem de objetos que sobreviveram em tumbas e museus, das palavras que a nomeiam, de imagens e, a partir do século XVIII, de diários e censos.</p>
{{fig:evolucao-vassouras|Do feixe de galhos à vassoura de borracha, lado a lado.}}
<h2 id="linha-do-tempo">Linha do tempo</h2>
<ol class="timeline">
<li><b>c. 1981–1975 a.C.</b> Na tumba de Meketre, em Tebas, no Egito, foram encontradas vassourinhas de capim halfa, hoje no Metropolitan Museum of Art, de Nova York. São das vassouras datadas mais antigas em coleções de museu.</li>
<li><b>Antiguidade romana</b> O latim <i>scopae</i>, “ramos finos”, dá nome à vassoura feita com eles; dali vêm <i>scopa</i>, em italiano, e <i>escoba</i>, em espanhol. O português <i>vassoura</i> vem do latim vulgar <i>versoria</i>, de <i>verrere</i>, varrer.</li>
<li><b>Século XIV</b> O inglês <i>broom</i>, nome do arbusto giesta, passa a designar a vassoura feita com os seus ramos.</li>
<li><b>1451</b> O manuscrito francês <i>Le Champion des Dames</i>, de Martin Le Franc, traz a ilustração datável mais antiga de mulheres voando numa vassoura, segundo o Guinness World Records.</li>
<li><b>1797</b> Levi Dickinson, de Hadley, Massachusetts, faz de vinte a trinta vassouras com sorgo-vassoura plantado por ele. Em 1800, já são centenas por ano.</li>
<li><b>c. 1798</b> O Shaker Theodore Bates, de Watervliet (Nova York), inventa a prensa que achata e permite costurar as cerdas: nasce a vassoura achatada.</li>
<li><b>1810</b> Dickinson cria uma máquina de pedal para enrolar o sorgo no cabo, segundo a revista TATTER.</li>
<li><b>1850</b> O censo industrial registra 41 estabelecimentos de vassouras em Hadley.</li>
<li><b>Meados do século XIX</b> No Brasil, a fibra de piaçava, usada em cordas desde o fim do século XVI, passa a ser usada em vassouras, segundo a Embrapa.</li>
<li><b>Anos 1970</b> A produção de sorgo-vassoura dos Estados Unidos despenca diante da fibra importada do México.</li>
<li><b>2005–2025</b> A extração de piaçava no Brasil cai de 86.550 para 4.978 toneladas por ano (IBGE, PEVS), com uma quebra de série entre 2016 e 2017.</li>
<li><b>2024</b> A indústria brasileira produz 59,1 milhões de vassouras e vende 41,6 milhões (IBGE, PIA-Produto).</li>
</ol>
<h2 id="antes">Antes da vassoura de sorgo</h2>
<p>Por milênios, a vassoura foi o que havia à mão: feixes de galhos, capim, folhas de palmeira e raízes. É o que ainda se vê em boa parte do mundo, na walis tingting filipina, na igbale nigeriana, no besom inglês e na escoba de raíz mexicana. Veja <a href="/vassouras-do-mundo">Vassouras pelo mundo</a> e, em fotos e vídeos reais, <a href="/vassouras-de-verdade">Vassouras de verdade pelo mundo</a>.</p>
{{fig:museu-vassoura-antiga|Vassoura antiga de sorgo exposta numa vitrine de museu.}}
<h2 id="hadley">Hadley e o sorgo-vassoura</h2>
<p>O historiador Gregory Nobles conta que os vizinhos de Levi Dickinson riram da plantação estranha, que quase não servia de alimento. Em poucos anos, a fabricação de vassouras se tornou a segunda atividade de Hadley, depois da agricultura, e as vassouras do vale do Connecticut chegavam à Europa e à América do Sul.</p>
{{fig:oficina-sec19|Bancada de fabricante de vassouras com máquina de pedal e feixes de sorgo.}}
<h2 id="shakers">A vassoura achatada</h2>
<p>A vassoura redonda gastava o centro e deixava sujeira nos cantos. A prensa de Theodore Bates segurava as cerdas achatadas para que fossem costuradas em fileiras. Segundo o New York State Museum, o formato se tornou padrão nas casas. É, até hoje, a forma da maioria das vassouras de plástico.</p>
<h2 id="industria">A vassoura industrial</h2>
<p>No século XX, a vassoura de sorgo ganhou a concorrência das cerdas sintéticas, primeiro de nylon e polipropileno, hoje também de PET reciclado. O sorgo americano perdeu espaço para o mexicano, e depois para vassouras prontas importadas. No Brasil, a indústria de 2024 tinha 17 empresas fabricando vassouras na pesquisa do IBGE, que cobre as empresas industriais maiores. Veja <a href="/como-a-vassoura-e-feita">Como a vassoura é feita</a>.</p>
""",
 faq=[("Qual é a vassoura mais antiga conhecida?","Entre as datadas em coleções de museu estão vassourinhas de capim da tumba de Meketre, no Egito, de cerca de 1981 a 1975 a.C., no Metropolitan Museum of Art."),
      ("Quem inventou a vassoura?","Ninguém: a vassoura de feixe é anterior à escrita. A vassoura de sorgo comercial é atribuída a Levi Dickinson (1797) e a vassoura achatada, ao Shaker Theodore Bates (c. 1798)."),
      ("De onde vem a palavra vassoura?","Do latim vulgar versoria, ligado a verrere, varrer. Escoba e scopa vêm de scopae, ramos finos.")],
 fontes=[X['meketre'],X['museoegizio'],X['infopedia'],SRC['scopa-latim'],SRC['etym-broom'],X['guinness'],SRC['nobles'],X['iastate'],SRC['nysm'],X['wiki-vise'],X['tatter'],SRC['plainsman'],SRC['embrapa-piacava'],SRC['ibge289'],SRC['ibge10476']])

X.update({
 'collider-agatha': ("Collider, 'Agatha All Along' Episode 5 Recap (2024)", "https://collider.com/agatha-all-along-episode-5-recap/"),
 'wiki-thoh8': ("Wikipedia, Treehouse of Horror VIII", "https://en.wikipedia.org/wiki/Treehouse_of_Horror_VIII"),
 'futurama-aoi2': ("Futurama Wiki, Anthology of Interest II (transcrição)", "https://futurama.fandom.com/wiki/Anthology_of_Interest_II/Transcript"),
 'marvel-asm14': ("Marvel.com, The 8 Biggest Spider-Man Moments of the 1960s", "https://www.marvel.com/articles/comics/the-8-biggest-spider-man-moments-of-the-1960s"),
 'wiki-shrek4': ("Wikipedia, Shrek Forever After", "https://en.wikipedia.org/wiki/Shrek_Forever_After"),
 'wiki-wicked24': ("Wikipedia, Wicked (2024 film)", "https://en.wikipedia.org/wiki/Wicked_(2024_film)"),
 'wiki-bewitched': ("Wikipedia, Bewitched", "https://en.wikipedia.org/wiki/Bewitched"),
 'wiki-room': ("Wikipedia, Room on the Broom (film)", "https://en.wikipedia.org/wiki/Room_on_the_Broom_(film)"),
 'wiki-lwa': ("Wikipedia, Little Witch Academia", "https://en.wikipedia.org/wiki/Little_Witch_Academia"),
 'wiki-mary': ("Wikipedia, Mary and the Witch's Flower", "https://en.wikipedia.org/wiki/Mary_and_the_Witch%27s_Flower"),
 'wiki-trick': ("Wikipedia, Trick or Treat (1952 film)", "https://en.wikipedia.org/wiki/Trick_or_Treat_(1952_film)"),
 'wiki-quadball': ("Wikipedia, Quadball", "https://en.wikipedia.org/wiki/Quadball"),
 'met-goya68': ("The Metropolitan Museum of Art, Goya, Pretty Teacher! (Los Caprichos 68)", "https://www.metmuseum.org/art/collection/search/338500"),
 'letras-molejo': ("Letras, Dança da Vassoura (Molejo)", "https://www.letras.mus.br/molejo/47478/"),
 'letras-balao': ("Letras, A Bruxinha (A Turma do Balão Mágico)", "https://www.letras.mus.br/a-turma-do-balao-magico/1338035/"),
 'letras-janio': ("Letras, Varre, Varre, Vassourinha (jingle de Jânio Quadros, 1960)", "https://www.letras.mus.br/jingles/1540660/"),
 'letras-nobrega': ("Letras, Vassourinhas (Antonio Nóbrega)", "https://www.letras.mus.br/antonio-nobrega/68958/"),
 'letras-moraes': ("Letras, Vassourinha Elétrica (Moraes Moreira)", "https://www.letras.mus.br/moraes-moreira/476625/"),
 'letras-arylobo': ("Letras, Baião da Vassoura (Ary Lobo)", "https://www.letras.mus.br/ary-lobo/1577507/"),
 'cifra-nelson': ("Cifra Club, Cordão da Vassourinha (Nelson Ferreira)", "https://www.cifraclub.com.br/nelson-ferreira/cordao-da-vassourinha/letra/"),
 'letras-eduardo': ("Letras.com.br, A Vassourinha (Eduardo das Neves)", "https://www.letras.com.br/eduardo-das-neves/a-vassourinha"),
})

P3["vassouras-no-cinema"] = dict(
 h1="Vassouras no cinema, na TV, na arte e na música", crumb="Vassouras no cinema",
 title="Vassouras no cinema, na TV, na arte e na música: de Méliès a Kiki, de Goya ao Molejo",
 desc="As vassouras mais famosas das telas, da arte e da música, com imagens, vídeos e fontes: Méliès (1906), Häxan (1922), O Mágico de Oz, Fantasia, Kiki, Abracadabra, Castelo Rá-Tim-Bum, Harry Potter, Os Simpsons, Agatha, Goya e canções brasileiras com vassoura.",
 lead="A vassoura voa nas telas desde o cinema mudo. As principais, em ordem, com imagens, vídeos e o que cada uma acrescentou.",
 img="cinema-generico",
 html="""
<p>A vassoura voadora chegou ao cinema quase junto com o próprio cinema. Os truques de Georges Méliès já faziam bruxas voarem no começo do século XX; depois vieram a animação, a televisão e as sagas de fantasia. Os vídeos abaixo tocam no player oficial do YouTube ou do Bilibili, carregado só quando você toca na capa.</p>
<p class="cult-link">Quer mais? O <a href="/cultura">catálogo da vassoura na cultura</a> reúne filmes, séries, desenhos, anime, HQs, livros, música, arte e folclore de dezenas de países, com busca e filtros.</p><h2 id="mudo">O cinema mudo</h2>
<p><strong>1906, <i>La Fée Carabosse ou le Poignard fatal</i>.</strong> No curta de Georges Méliès, a bruxa Carabosse persegue um trovador voando numa vassoura. É uma das primeiras vassouras voadoras do cinema registradas.</p>
{{xi:melies-carabosse-1906|Desenho de Méliès para o cenário do cemitério de La Fée Carabosse (1906).}}
{{xv:melies-1906}}
<p><strong>1913, <i>A Noite de Natal</i>.</strong> Na adaptação do conto de Gógol dirigida por Ladislas Starewitch, o filme abre com o diabo e a bruxa Solokha voando numa vassoura, e é o diabo quem rouba a lua, segundo estudo da pesquisadora Delia Enyedi.</p>
{{xi:starewitch-noite-de-natal-1913|O diabo (Ivan Mozzhukhin) e a bruxa Solokha (Lidiya Tridenskaya) em A Noite de Natal (1913).}}
{{xv:starewitch-1913}}
<p><strong>1922, <i>Häxan</i>.</strong> No filme sueco-dinamarquês de Benjamin Christensen, dezenas de bruxas sobrevoam uma aldeia em vassouras. Segundo a TCM, cerca de 75 bruxas foram filmadas separadamente e combinadas numa copiadora óptica, sobre uma maquete de aldeia que girava.</p>
{{xi:haxan-1922|Cena de Häxan (1922), que recria a Idade Média. O filme está em domínio público.}}
{{xv:haxan-1922}}
<h2 id="oz">1939, O Mágico de Oz</h2>
<p>A Bruxa Má do Oeste, interpretada por Margaret Hamilton, voa numa vassoura e escreve no céu com fumaça. O Mágico exige a vassoura dela como prova antes de atender aos pedidos de Dorothy e dos amigos.</p>
{{xi:oz-margaret-hamilton-1939|Margaret Hamilton como a Bruxa Má do Oeste, em foto de divulgação de 1939.}}
{{xv:oz-bruxa}}
<h2 id="fantasia">1940, Fantasia: O Aprendiz de Feiticeiro</h2>
<p>O segmento mais famoso de <i>Fantasia</i> põe Mickey no papel do aprendiz que encanta uma vassoura para carregar baldes de água, dorme, acorda com a oficina inundada e, ao partir a vassoura com um machado, multiplica o problema. A música é o poema sinfônico de Paul Dukas, de 1897, baseado na balada <i>Der Zauberlehrling</i>, de Goethe, de 1797, que por sua vez se inspira num conto do grego Luciano. Foi o único segmento repetido em <i>Fantasia 2000</i>, e quatro das vassouras fazem uma ponta em <i>Uma Cilada para Roger Rabbit</i> (1988).</p>
{{xi:zauberlehrling-barth-1882|O aprendiz e a vassoura que carrega água, na ilustração de Ferdinand Barth para a balada de Goethe (1882).}}
{{xi:fantasia-1940-cartaz|Cartaz de Fantasia (1940).}}
{{xv:fantasia-trailer}}
<h2 id="bedknobs">1971, Se Minha Cama Voasse</h2>
<p><i>Bedknobs and Broomsticks</i>, da Disney, mistura atores e animação e adapta dois livros de Mary Norton, <i>The Magic Bed-Knob</i> (1943) e <i>Bonfires and Broomsticks</i> (1947). A aprendiz de bruxa de Angela Lansbury treina voo numa vassoura.</p>
{{xi:bedknobs-1971-cartaz|Cartaz de Se Minha Cama Voasse (1971).}}
{{xv:bedknobs-trailer}}
<h2 id="kiki">1989, O Serviço de Entregas da Kiki</h2>
<p>No filme de Hayao Miyazaki, do Studio Ghibli, adaptado do romance de Eiko Kadono (1985), uma bruxa de 13 anos sai de casa e abre um serviço de entregas voando de vassoura. O filme acrescenta ao livro a perda dos poderes e a cena de resgate do dirigível.</p>
{{xi:kiki-ghibli-voo|Kiki e o gato Jiji voando de vassoura à noite, em imagem oficial do Studio Ghibli.}}
{{xv:kiki-gkids}}
{{xv:kiki-bili}}
<h2 id="hocus">1993, Abracadabra</h2>
<p>Em <i>Hocus Pocus</i>, as irmãs Sanderson, sem as vassouras, improvisam: Winifred voa numa vassoura comum, Sarah num esfregão e Mary num aspirador de pó. Os objetos de cena estão no arquivo da Disney, segundo a D23.</p>
{{xi:hocus-pocus-1993-cartaz|Cartaz de Abracadabra (1993).}}
{{xv:hocus-trailer}}
<h2 id="castelo">1994, Castelo Rá-Tim-Bum</h2>
<p>Na série da TV Cultura, que estreou em 9 de maio de 1994, a bruxa Morgana, interpretada por Rosi Campos, tem 5.999 anos, conversa com a gralha Adelaide e prefere contar histórias a fazer bruxaria, segundo a Folha de S.Paulo da época. Aqui a vassoura é coadjuvante: a série entra na lista pela bruxa.</p>
{{xi:castelo-ra-tim-bum-maquete|A maquete do castelo usada na série, criada por Silvio Galvão.}}
{{xv:castelo-morgana}}
<h2 id="potter">Harry Potter: Nimbus 2000 e Firebolt</h2>
<p>Na série de J.K. Rowling, a vassoura é meio de transporte e equipamento esportivo do quadribol. Em <i>Harry Potter e a Pedra Filosofal</i> (livro de 1997, filme de 2001), Harry ganha uma Nimbus 2000; em <i>O Prisioneiro de Azkaban</i>, depois que ela é destruída, recebe uma Firebolt do padrinho, Sirius Black. É também a vassoura mais buscada do mundo: nas buscas de “melhor vassoura” em inglês, espanhol, português, japonês e coreano aparecem as vassouras do jogo Hogwarts Legacy.</p>
{{xi:nimbus-2000-replica|Réplica da Nimbus 2000.}}
{{xv:potter-quadribol}}
<h2 id="bela">E A Bela e a Fera?</h2>
<p>Em <i>A Bela e a Fera</i> (1991), não há vassoura entre os criados encantados: a criada de limpeza é um espanador de penas, a namorada de Lumière, chamada Fifi no desenho e Plumette no filme de 2017.</p>
{{xi:fifi-bela-e-a-fera|A criada-espanador de A Bela e a Fera (1991).}}
<h2 id="franquias">Simpsons, Futurama, Marvel e outras telas</h2>
<p><strong>1964 a 1972, <i>A Feiticeira</i>.</strong> A abertura animada de <i>Bewitched</i> mostra a bruxa Samantha cruzando o céu de vassoura.</p>
{{xv:feiticeira-abertura}}
<p><strong>1952, <i>Trick or Treat</i>.</strong> No curta da Disney, a bruxa Hazel ajuda os sobrinhos do Pato Donald a conseguir doces e, numa cena, toca a vassoura como se fosse um violão.</p>
{{xi:trick-or-treat-1952-cartaz|Cartaz do curta Trick or Treat (1952), com a bruxa Hazel.}}
<p><strong>1997, <i>Os Simpsons</i>, “Easy-Bake Coven”.</strong> No especial de Halloween <i>Treehouse of Horror VIII</i>, na Springfield de 1649, Marge é acusada de bruxaria e jogada de um penhasco com uma vassoura: se voar, é bruxa. Ela voa, de pele verde, e se junta às irmãs Patty e Selma, também bruxas de vassoura.</p>
{{xi:simpsons-easy-bake-coven|Título do segmento Easy-Bake Coven, de Os Simpsons (1997).}}
{{xv:simpsons-coven}}
<p><strong>2002, <i>Futurama</i>, “Anthology of Interest II”.</strong> No segmento “Wizzin'”, paródia de <i>O Mágico de Oz</i>, o zelador Scruffy passa voando de vassoura e chapéu pontudo pela janela da nave durante o tornado, como a Miss Gulch do filme de 1939.</p>
{{xi:futurama-wizzin-scruffy|Scruffy passa voando de vassoura na janela durante o tornado, em Futurama (2002).}}
<p><strong>1964, <i>O Espetacular Homem-Aranha</i> nº 14.</strong> O Duende Verde estreia nos quadrinhos da Marvel montado numa “vassoura voadora” motorizada, antes de trocá-la pelo planador que ficou famoso. A vassoura foi desenhada por Steve Ditko.</p>
{{xi:duende-verde-vassoura-1964|O Duende Verde na vassoura voadora, em The Amazing Spider-Man nº 14 (1964).}}
<p><strong>2010, <i>Shrek para Sempre</i>.</strong> O exército de Rumpelstiltskin é feito de bruxas que voam de vassoura; uma delas é creditada como “Broomsy Witch”.</p>
{{xi:shrek-bruxas-vassoura|Bruxas voando de vassoura em Shrek para Sempre (2010).}}
<p><strong>2012, <i>Room on the Broom</i>.</strong> O curta animado da Magic Light Pictures, adaptado do livro de Julia Donaldson e Axel Scheffler, conta a história de uma bruxa que vai dando carona na vassoura a um cachorro, um pássaro e um sapo, para ciúme do gato.</p>
{{xv:room-broom-trailer}}
<p><strong>2017, <i>Little Witch Academia</i> e <i>Mary e a Flor da Feiticeira</i>.</strong> Na série do estúdio Trigger, a aprendiz Akko tenta dominar o voo de vassoura numa escola de bruxas. No primeiro longa do Studio Ponoc, baseado no livro <i>The Little Broomstick</i> (1971), de Mary Stewart, uma vassoura ganha vida e leva Mary a uma faculdade de bruxas nas nuvens.</p>
{{xi:little-witch-academia-capa|Capa de Little Witch Academia.}}
{{xv:lwa-pv}}
{{xv:mary-trailer}}
<p><strong>2024, <i>Agatha Desde Sempre</i> e <i>Wicked</i>.</strong> No quinto episódio da série da Marvel, “Darkest Hour / Wake Thy Power”, o coven foge das Sete de Salem em vassouras feitas de raízes, depois de reclamar que vassoura é “básica” demais. No mesmo ano, no filme <i>Wicked</i>, Elphaba repete o feitiço de levitação numa vassoura, no sótão do palácio.</p>
{{xv:agatha-trailer}}
{{xv:wicked-voo}}
<h2 id="arte">Na pintura, na gravura e nos cartões-postais</h2>
<p>Antes do cinema, a bruxa de vassoura já era tema de iluminuras, gravuras e cartões. Em <i>Linda maestra!</i>, a gravura 68 dos <i>Caprichos</i> de Goya (1799), uma bruxa velha leva uma jovem nua na mesma vassoura. O americano William Holbrook Beard desenhou em 1870 uma revoada de bruxas, e no começo do século XX os cartões-postais de Halloween da Raphael Tuck & Sons espalharam a bruxa de vassoura com gato preto.</p>
{{xi:goya-linda-maestra-1799|Linda maestra!, gravura 68 dos Caprichos de Goya (1799).}}
{{xi:beard-witches-ride-1870|The Witches' Ride, de William Holbrook Beard (1870).}}
{{xi:cartao-halloween-tuck-1908|Cartão-postal de Halloween da Raphael Tuck & Sons, por volta de 1908.}}
<h2 id="quadribol">Quadribol de verdade</h2>
<p>O quadribol saiu dos livros. A versão jogada no chão, com um cabo entre as pernas, foi criada em 2005 no Middlebury College, nos Estados Unidos, e a primeira Copa do Mundo, em 2007, foi vencida pela própria Middlebury. Hoje o esporte se chama <i>quadball</i>.</p>
{{xi:quadribol-hyde-park|Partida de quadribol no Hyde Park, em Londres.}}
<h2 id="musica">Na música brasileira</h2>
<p>A vassoura também canta, do frevo ao pagode. Cada verso abaixo foi conferido na letra publicada; os vídeos são dos canais dos artistas ou das gravadoras sempre que existem.</p>
<p><strong>Molejo, “Dança da Vassoura”</strong> (pagode): <span class="musica-verso">“Agora todo mundo na dancinha da vassoura”</span>.</p>
{{xv:molejo-vassoura}}
<p><strong>A Turma do Balão Mágico, “A Bruxinha”</strong> (infantil): <span class="musica-verso">“Ô bruxinha bonitinha da vassoura de capim”</span>.</p>
{{xv:balao-bruxinha}}
<p><strong>Antonio Nóbrega, “Vassourinhas”</strong> (frevo de Mathias da Rocha e Joana Batista Ramos, hino do carnaval do Recife): <span class="musica-verso">“Com pedrinhas de brilhantes pra vassourinhas passar”</span>.</p>
{{xv:nobrega-vassourinhas}}
<p><strong>Nelson Ferreira, “Cordão da Vassourinha”</strong> (frevo): <span class="musica-verso">“Somos todos vassouras do cordão da Vassourinha”</span>.</p>
{{xv:nelson-cordao}}
<p><strong>Moraes Moreira, “Vassourinha Elétrica”</strong> (frevo baiano, 1995): <span class="musica-verso">“Varre, varre, varre vassourinhas, varreu um dia as ruas da Bahia”</span>.</p>
{{xv:moraes-vassourinha}}
<p><strong>Ary Lobo, “Baião da Vassoura”</strong> (baião, 1960): <span class="musica-verso">“Tem fé em Deus e no homem da vassoura”</span>. Em 1960, a vassoura era o símbolo da campanha de Jânio Quadros à Presidência.</p>
{{xv:ary-lobo-baiao}}
<p><strong>“Varre, Varre, Vassourinha”</strong> (jingle de Maugeri Neto para a campanha presidencial de Jânio Quadros, 1960): <span class="musica-verso">“Varre, varre, vassourinha, varre, varre a bandalheira”</span>. A vassoura virou o símbolo da campanha, que Jânio venceu.</p>
{{xv:janio-jingle}}
<p><strong>Risoleta e Eduardo das Neves, “A Vassourinha”</strong> (gravação de 1913): <span class="musica-verso">“Varre, varre, querida vassourinha”</span>.</p>
{{xv:eduardo-vassourinha}}
<h2 id="por-que">Por que as bruxas voam de vassoura?</h2>
<p>A imagem é uma invenção do fim da Idade Média europeia. O historiador Michael D. Bailey mostra que ela aparece em textos e imagens do século XV, como o manuscrito de 1451 de <i>Le Champion des Dames</i>, ao lado de autores que já duvidavam de que bruxas voassem. Veja <a href="/guias/vassoura-de-bruxa">vassoura de bruxa</a>.</p>
{{xi:champion-des-dames-1451|Duas mulheres voando, uma numa vassoura e outra num bastão, na margem de Le Champion des Dames (1451).}}
<h2 id="creditos">Créditos das imagens e dos vídeos</h2>
{{xcreditos}}
""",
 faq=[("Qual foi o primeiro filme com uma vassoura voadora?","Entre os primeiros registrados está La Fée Carabosse (1906), de Georges Méliès, em que a bruxa Carabosse voa numa vassoura."),
      ("De onde vem a história do Aprendiz de Feiticeiro?","Da balada Der Zauberlehrling (1797), de Goethe, inspirada num conto de Luciano. Paul Dukas a musicou em 1897, e a Disney a animou em Fantasia (1940)."),
      ("Qual é a vassoura do Harry Potter?","Uma Nimbus 2000 no primeiro livro e, a partir de O Prisioneiro de Azkaban, uma Firebolt dada por Sirius Black."),
      ("Tem vassoura em A Bela e a Fera?","Não entre os criados encantados: a personagem de limpeza é um espanador de penas, Fifi (1991) ou Plumette (2017)."),
      ("Como se chama a bruxa do Castelo Rá-Tim-Bum?","Morgana, interpretada por Rosi Campos na série da TV Cultura de 1994."),
      ("O Duende Verde já usou vassoura?","Sim. Na estreia dele, em The Amazing Spider-Man nº 14 (1964), o Duende Verde voa numa vassoura motorizada; o planador veio depois."),
      ("Qual música brasileira fala de vassoura?","Entre as mais conhecidas estão Dança da Vassoura, do Molejo, o frevo Vassourinhas e o jingle Varre, Varre, Vassourinha, de Jânio Quadros (1960).")],
 fontes=[X['melies'],X['enyedi'],X['tcm-haxan'],X['bbc-haxan'],X['wiki-oz'],X['wdfm'],X['wiki-apprentice'],X['wiki-dukas'],X['wiki-bedknobs'],X['ghibli'],X['wiki-kiki-novel'],X['d23-hocus'],X['folha-castelo'],X['hp-broom'],X['hp-lexicon'],X['wiki-batb'],
         X['wiki-bewitched'],X['wiki-trick'],X['wiki-thoh8'],X['futurama-aoi2'],X['marvel-asm14'],X['wiki-shrek4'],X['wiki-room'],X['wiki-lwa'],X['wiki-mary'],X['collider-agatha'],X['wiki-wicked24'],X['met-goya68'],X['wiki-quadball'],
         X['letras-molejo'],X['letras-balao'],X['letras-nobrega'],X['cifra-nelson'],X['letras-moraes'],X['letras-arylobo'],X['letras-janio'],X['letras-eduardo'],
         X['conversation'],X['guinness'],SRC['autocomplete']])

P3["supersticoes-com-vassoura"] = dict(
 h1="Superstições com vassoura no Brasil e no mundo", crumb="Superstições com vassoura",
 title="Superstições com vassoura: atrás da porta, à noite, nos pés e pelo mundo",
 desc="As crenças populares com vassoura no Brasil e em outros países, com fontes: vassoura atrás da porta, não varrer à noite, varrer os pés, o sakasa-bōki japonês, o Ano-Novo chinês, o Dhanteras indiano e o velório filipino.",
 lead="A vassoura atrás da porta não é só brasileira. As crenças com vassoura se repetem, com variações, em vários cantos do mundo.",
 img="vassoura-sal-porta",
 html="""
<p>Todas estas crenças são populares, sem comprovação. Mas são um retrato de como a vassoura, objeto de limpar, virou também objeto de “tirar” coisas de casa: a visita, a sorte, o azar.</p>
{{fig:vassoura-sal-porta|Vassoura de cabeça para baixo atrás da porta, com uma tigela de sal.}}
<h2 id="brasil">No Brasil</h2>
<ul><li><strong>Vassoura atrás da porta, de cabeça para baixo:</strong> para a visita demorada ir embora. Algumas famílias jogam sal nas cerdas. Veja <a href="/guias/vassoura-atras-da-porta">o guia</a>.</li>
<li><strong>Não varrer à noite:</strong> varreria a sorte, o dinheiro ou a tranquilidade para fora.</li>
<li><strong>Não varrer os pés de alguém:</strong> a pessoa solteira não casaria.</li>
<li><strong>Vassoura nova varre bem:</strong> ditado, não simpatia: quem chega se esforça mais no começo.</li></ul>
<p>No autocompletar em português, as variações aparecem uma atrás da outra: <em>atrás da porta para visita ir embora</em>, <em>de cabeça para baixo</em>, <em>com garfo</em>, <em>do quarto</em>, <em>funciona</em>, e também <em>vassoura caindo sozinha</em> e <em>sonhar com vassoura</em>.</p>
<h2 id="america-latina">Na América Latina</h2>
<p>No México e em boa parte da América Latina, quem tem os pés varridos não se casa, ou se casa com um viúvo, segundo o jornal Clarín e a imprensa mexicana. A <em>escoba detrás de la puerta</em>, inclusive com sal, está entre as buscas mais completadas em espanhol.</p>
<h2 id="japao">No Japão</h2>
<p>O <strong>sakasa-bōki</strong> é a mesma simpatia brasileira: uma vassoura de cabeça para baixo, fora da vista da visita, às vezes coberta com um pano, para “varrer para fora” quem não vai embora. A vassoura também era vista como objeto que afasta e atrai espíritos.</p>
<h2 id="china">Na China</h2>
<p>A casa é limpa antes do Ano-Novo chinês e as vassouras são guardadas na véspera. No primeiro dia do ano, não se varre, para não levar embora a sorte que chegou.</p>
<h2 id="india">Na Índia</h2>
<p>No Dhanteras, muitas famílias compram uma vassoura nova para receber Lakshmi, a deusa da prosperidade. A vassoura não deve ser tocada com os pés; se acontecer, toca-se a vassoura e depois a testa, pedindo desculpas.</p>
<h2 id="filipinas">Nas Filipinas</h2>
<p>Não se varre à noite, para não varrer a sorte, nem durante o velório, para não “varrer” o espírito de quem morreu ou atrair outra morte.</p>
<h2 id="casamento">No casamento</h2>
<p>Pular uma vassoura no casamento, o <em>jumping the broom</em>, é tradição das comunidades negras americanas, com raízes documentadas no País de Gales e entre comunidades romani britânicas.</p>
{{fig:pular-vassoura|Vassoura enfeitada com fitas e flores no chão de um casamento.}}
<h2 id="padrao">O padrão</h2>
<p>Em quase todas as tradições, a vassoura “tira” algo de casa. Por isso ela é usada para mandar embora a visita e evitada nos momentos em que se quer que algo fique: a sorte do ano novo, a prosperidade, o espírito de quem morreu.</p>
""",
 faq=[("Vassoura atrás da porta funciona?","Não existe comprovação. É uma simpatia do folclore doméstico, que também existe no México e no Japão."),
      ("Por que não se deve varrer a casa à noite?","Pela crença, no Brasil e nas Filipinas, de que varrer à noite leva a sorte para fora de casa."),
      ("O que acontece se varrerem meus pés?","Nada. Pela crença popular, no Brasil e na América Latina, a pessoa solteira não se casaria."),
      ("Existe vassoura atrás da porta no Japão?","Sim: o sakasa-bōki, a vassoura de cabeça para baixo para a visita demorada ir embora.")],
 fontes=[X['terra-sup'],SRC['clarin'],SRC['posta'],SRC['sakasa'],SRC['kotobank-hoki'],SRC['chinaculture'],SRC['nlb-cny'],SRC['mint-dhanteras'],SRC['toi-dhanteras'],SRC['rappler'],SRC['businessmirror'],SRC['aeon'],SRC['aaihs'],SRC['autocomplete']])

P3["o-que-o-mundo-pergunta"] = dict(
 h1="O que o mundo pergunta sobre vassoura", crumb="O que o mundo pergunta",
 title="O que o mundo pergunta sobre vassoura: buscas em 11 idiomas",
 desc="As sugestões do autocompletar do Google para vassoura em português, inglês, espanhol, japonês, chinês, coreano, hindi, vietnamita, francês, alemão e italiano, lidas lado a lado, e o que elas mostram.",
 lead="Lemos as sugestões do autocompletar do Google em 11 idiomas. O Brasil pergunta para que serve; a Índia, quando comprar; a China, onde guardar.",
 img="feira-livre",
 html="""
<p>Em 28 de novembro de 2026, consultamos as sugestões do autocompletar do Google para a palavra vassoura e para perguntas com ela em 11 idiomas. O autocompletar mostra buscas frequentes e relacionadas, <strong>não o volume de buscas</strong>; a ordem pode variar de pessoa para pessoa e de dia para dia. Por isso, a página descreve padrões, sem ranking nem números.</p>
<h2 id="pt">Português</h2>
<p>As dúvidas são de uso: vassoura <em>para lavar placa solar</em>, <em>para lavar carro</em>, <em>para porcelanato</em>, <em>para limpar teto</em>, <em>para forno de pizza</em>, <em>para tirar teia de aranha</em>, <em>para piso laminado</em>. A cultura aparece em <em>vassoura atrás da porta</em> e nas suas variações, em <em>vassoura de bruxa</em> (quase sempre a doença do cacau) e no ditado <em>vassoura nova varre bem</em>. Há ainda as charadas, como “por que a vassoura não luta karatê”, e a pergunta “por que Vassouras se chama Vassouras”.</p>
<h2 id="en">Inglês</h2>
<p>Comparações: <em>broom vs vacuum</em>, <em>vs mop</em>, <em>vs brush</em>, <em>vs Swiffer</em>. Pisos: <em>for hardwood</em>, <em>for tile</em>, <em>for pet hair</em>. Construção: <em>how to broom finish concrete</em>. Física: <em>is a broom a lever</em>. E crenças: <em>broom upside down meaning</em>, <em>broom falling superstition</em>, <em>broom behind door</em> e, entre os indianos que buscam em inglês, <em>why broom on Dhanteras</em>.</p>
<h2 id="es">Espanhol</h2>
<p><em>Escoba para barrer</em>, <em>para pelos de perro</em>, <em>escoba de mijo</em> (de sorgo, com 6, 7 ou 8 costuras), <em>escoba de palma</em> e muitas buscas por <em>escoba aspiradora</em>. A crença: <em>escoba detrás de la puerta</em>, <em>con sal</em>, <em>al revés</em>. O ditado: <em>escoba nueva barre bien</em>.</p>
<h2 id="ja">Japonês</h2>
<p><em>ほうき おすすめ</em>, a recomendação, sempre separada por lugar: <em>dentro de casa</em>, <em>fora</em>, <em>entrada</em>, <em>piso de madeira</em>, <em>varanda</em>. Depois, comprimento (<em>長さ 選び方</em>), material (<em>棕櫚</em>, a palmeira shuro; <em>竹</em>, bambu), quanto dura (<em>寿命</em>) e <em>ほうき 掃除機 どっち</em>, vassoura ou aspirador. E <em>逆さ箒</em>, a vassoura invertida. <em>ほうき星</em>, a estrela-vassoura, é o cometa.</p>
<h2 id="zh">Chinês</h2>
<p>Muitas buscas de escrita e pronúncia (<em>扫帚 怎么读</em>), de tradução e, sobretudo, de <em>fengshui</em>: <em>扫把 风水</em>, onde guardar a vassoura, se pode ficar na cozinha ou perto da porta. 扫把星, a estrela-vassoura, é o cometa.</p>
<h2 id="hi">Hindi</h2>
<p>A pergunta mais completada é <em>झाड़ू कब खरीदना चाहिए</em>, quando se deve comprar uma vassoura, seguida de <em>em que dia comprar</em>, <em>onde guardar</em> e <em>se deve ficar em pé</em>. É o reflexo das regras ligadas a Lakshmi e ao Dhanteras.</p>
<h2 id="ko-vi">Coreano e vietnamita</h2>
<p>Em coreano, <em>빗자루 종류</em> (tipos de vassoura), <em>vassoura e pá</em> e recomendações de vassoura de silicone. Em vietnamita, as perguntas sobre a chổi đót: de que planta é feita, se o cabo é de bambu, madeira ou plástico, e o modelo de cabo longo.</p>
<h2 id="eu">Francês, alemão e italiano</h2>
<p>Na Europa, “vassoura” virou quase sempre outra coisa: <em>balai vapeur</em> e <em>balai aspirateur</em> em francês, <em>scopa elettrica</em> em italiano. Em alemão, a palavra aparece em compostos: <em>Besenwirtschaft</em>, a taverna do vinho, e <em>Besenstrich</em>, o acabamento vassourado do concreto.</p>
<h2 id="harry">Uma vassoura em comum</h2>
<p>Em inglês, espanhol, português, japonês e coreano, a busca por “melhor vassoura” traz no topo as vassouras do jogo Hogwarts Legacy e de Harry Potter. Veja <a href="/vassouras-no-cinema">Vassouras no cinema</a>.</p>
<h2 id="foruns">Nos fóruns</h2>
<p>Em fóruns de limpeza em inglês, como o r/CleaningTips, as perguntas se repetem: qual vassoura dura mais, qual não prende pelo de gato, palha ou sintética. A vassoura de borracha aparece em muitas respostas pelo pelo de pet e porque pode ser lavada na pia; quem prefere a palha cita as cerdas mais firmes, que não abrem e não prendem cabelo.</p>
<h2 id="o-que-mostra">O que isso mostra</h2>
<ul><li>O Brasil pergunta <strong>para que serve</strong> (placa solar, carro, porcelanato).</li><li>O Japão pergunta <strong>para onde</strong> (dentro, fora, entrada, tatame).</li><li>A Índia pergunta <strong>quando</strong> (o dia certo de comprar).</li><li>A China pergunta <strong>onde guardar</strong> (fengshui).</li><li>Os Estados Unidos e a Europa perguntam <strong>se vale trocar</strong> por aspirador, mop ou vassoura elétrica.</li><li>A vassoura atrás da porta aparece em português, espanhol, inglês e japonês.</li></ul>
<p>As respostas a essas perguntas estão em <a href="/perguntas">Perguntas sobre vassoura</a>.</p>
""",
 faq=[("Qual é a pergunta mais comum sobre vassoura no Brasil?","No autocompletar, predominam as de uso: vassoura para placa solar, para carro, para porcelanato e para teto, ao lado de vassoura atrás da porta."),
      ("Os números de busca são exatos?","Não usamos números: o autocompletar mostra sugestões frequentes e relacionadas, não o volume de buscas.")],
 fontes=[SRC['autocomplete'],X['reddit1'],X['reddit2']])

P3["brasil-e-o-mundo"] = dict(
 h1="A vassoura no Brasil e no mundo", crumb="Brasil e o mundo",
 title="A vassoura no Brasil, nos EUA, no Japão, na China e na Índia: o que muda",
 desc="Como brasileiros, americanos, japoneses, chineses, indianos e outros escolhem, usam e pensam a vassoura: materiais, cabo curto ou longo, hábitos de limpeza e crenças, só com o que as fontes sustentam.",
 lead="A mesma ferramenta, cinco jeitos de pensar nela. Só o que as fontes sustentam, sem estatística inventada.",
 img="evolucao-vassouras",
 html="""
<p>A vassoura é universal, mas cada país escolhe a sua pelo material que tinha à mão, pelo piso da casa e pelo que acredita. A tabela resume; as páginas de cada país, em <a href="/vassouras-do-mundo">Vassouras pelo mundo</a>, trazem os detalhes e as fontes.</p>
<div class="table-wrap"><table><caption>A vassoura em seis países</caption><thead><tr><th scope="col">País</th><th scope="col">Materiais tradicionais</th><th scope="col">Cabo</th><th scope="col">O que as buscas perguntam</th><th scope="col">Crença marcante</th></tr></thead><tbody>
<tr><th scope="row"><a href="/mundo/brasil">Brasil</a></th><td data-label="Materiais">Piaçava, sorgo, nylon</td><td data-label="Cabo">Longo, rosca universal</td><td data-label="Buscas">Para que serve (placa solar, carro, porcelanato)</td><td data-label="Crença">Vassoura atrás da porta</td></tr>
<tr><th scope="row"><a href="/mundo/estados-unidos">Estados Unidos</a></th><td data-label="Materiais">Sorgo (broomcorn), sintéticos</td><td data-label="Cabo">Longo</td><td data-label="Buscas">Vassoura ou aspirador, piso, pelo de pet</td><td data-label="Crença">Jumping the broom</td></tr>
<tr><th scope="row"><a href="/mundo/japao">Japão</a></th><td data-label="Materiais">Sorgo, shuro, bambu</td><td data-label="Cabo">Curto, médio e longo</td><td data-label="Buscas">Para qual lugar, comprimento, material</td><td data-label="Crença">Sakasa-bōki</td></tr>
<tr><th scope="row"><a href="/mundo/china">China</a></th><td data-label="Materiais">Sorgo, bambu</td><td data-label="Cabo">Curto e longo</td><td data-label="Buscas">Escrita, fengshui</td><td data-label="Crença">Não varrer no Ano-Novo</td></tr>
<tr><th scope="row"><a href="/mundo/india">Índia</a></th><td data-label="Materiais">Capim-vassoura</td><td data-label="Cabo">Curto, sem cabo</td><td data-label="Buscas">Quando comprar, onde guardar</td><td data-label="Crença">Vassoura do Dhanteras</td></tr>
<tr><th scope="row"><a href="/mundo/mexico">México</a></th><td data-label="Materiais">Sorgo (mijo), zacatón, palma</td><td data-label="Cabo">Longo</td><td data-label="Buscas">Escoba de mijo, para pelo de cachorro</td><td data-label="Crença">Varrer os pés</td></tr>
</tbody></table></div>
<h2 id="brasil">O Brasil: duas vassouras e a fibra da Bahia</h2>
<p>A casa brasileira costuma ter uma vassoura macia para dentro e uma dura para fora, muitas vezes de piaçava, uma fibra que quase só o Brasil usa em escala. As buscas em português por vassoura de lavar, rodo e vassoura para banheiro mostram outro hábito: o de lavar o chão. Veja <a href="/guias/vassoura-boa-e-vassoura-ruim">A vassoura boa e a vassoura ruim</a>.</p>
<h2 id="eua">Os Estados Unidos: vassoura contra aspirador</h2>
<p>Foi nos Estados Unidos que a vassoura de sorgo virou indústria e ganhou o formato achatado. Hoje, as perguntas em inglês comparam a vassoura com o aspirador, o mop e o Swiffer, e as discussões em fóruns de limpeza giram em torno da vassoura de borracha para pelo de pet.</p>
<h2 id="japao">O Japão: a vassoura certa para cada lugar</h2>
<p>O japonês separa vassoura de tatame, de mesa, de entrada e de jardim, e escolhe o comprimento pelo jeito de varrer. Nas escolas, os próprios alunos varrem as salas, em turnos.</p>
<h2 id="china">A China: o ofício e o fengshui</h2>
<p>A vassoura de sorgo trançada é registrada como patrimônio cultural local na Mongólia Interior. Nas buscas, a pergunta é onde guardar a vassoura, segundo o fengshui, e no Ano-Novo ela fica guardada.</p>
<h2 id="india">A Índia: a vassoura sagrada</h2>
<p>A vassoura é ligada a Lakshmi: compra-se uma nova no Dhanteras e não se encosta o pé nela. A busca mais completada em hindi é sobre o dia certo de comprar.</p>
<h2 id="curto-longo">Cabo curto ou longo</h2>
<p>Nos países das Américas e da Europa Ocidental deste site, a vassoura doméstica é de cabo longo, usada em pé. Na Índia, na África Ocidental, na Coreia, na Rússia (o vénik) e em parte do Japão e da China, a vassoura tradicional de dentro de casa é curta, usada curvado ou agachado. Veja <a href="/guias/vassoura-de-cabo-curto-ou-longo">vassoura de cabo curto ou longo</a>.</p>
{{fig:vassoura-curta-longa|Vassoura curta de feixe e vassoura de cabo longo, lado a lado.}}
""",
 faq=[("As vassouras são iguais no mundo todo?","Não. Cada país usa o material que tinha à mão (palmeira, sorgo, capim, bambu, galhos, raiz), e o cabo muda: longo nas Américas e na Europa, curto em boa parte da Ásia e da África."),
      ("Por que muitas vassouras asiáticas não têm cabo?","A vassoura tradicional de dentro de casa na Índia, na Coreia e em outras regiões é um feixe curto, usado curvado ou agachado.")],
 fontes=S('ibge289','embrapa-piacava','nysm','plainsman','azuma','tjf-soji','chinadaily','chinaculture','mint-dhanteras','encykorea','hackney','ru-venik','botsci','autocomplete'))

LAB_SCIENCE = """
<p>Varrer parece simples, mas envolve alavanca, atrito, a forma da ponta da cerda e o tamanho da partícula. Esta página reúne o que se sabe, com fontes, e o <a href="#principio">método aberto</a> para comparar vassouras em casa.</p>
<p><strong>Ainda não testamos nenhuma vassoura.</strong> Esta página mostra como analisaríamos uma, com um método que qualquer pessoa pode repetir em casa. As cenas de bancada e de microscópio são ilustrações, não registros de teste. Quando houver resultados, eles entram aqui, com data.</p>
{{vid:lab-luz-poeira|Partículas de poeira suspensas num feixe de luz depois da passada da vassoura.}}
<h2 id="alavanca">A vassoura é uma alavanca</h2>
<p>Quem varre faz da vassoura uma <strong>alavanca de terceira classe</strong>: a mão de cima é o ponto de apoio, a mão de baixo faz a força e as cerdas, na ponta, movem a carga. É uma troca de força por amplitude: um movimento pequeno das mãos vira uma passada larga na base. Por isso, afastar as mãos dá mais controle, e um cabo do tamanho certo poupa as costas.</p>
<h2 id="pontas">A ponta da cerda</h2>
<p>As cerdas sintéticas podem ter a ponta <strong>aberta</strong> (flagged), dividida em vários filamentos finos, ou <strong>inteira</strong>. Segundo fabricantes de vassouras e escovas, a ponta aberta multiplica os pontos de contato e segura melhor a poeira fina e o pó em piso liso e seco; a ponta inteira, mais firme, empurra a sujeira grossa e aguenta melhor o piso molhado e áspero. Em fábricas de alimentos, prefere-se a ponta inteira, porque os filamentos finos podem se soltar.</p>
{{fig:macro-nylon-flag|Pontas de cerda sintética abertas em vários filamentos.}}
{{vid:macro-nylon-pontas|Cerdas sintéticas azuis vistas bem de perto.}}
<h2 id="fibras">As fibras naturais</h2>
<p>Piaçava, sorgo e capim são fibras de planta. A piaçava, tirada da base das folhas da palmeira, é dura e resiste à água; o sorgo-vassoura, das panículas secas, é firme e flexível; o capim e a fibra de shuro são macios e seguram o pó fino. Veja <a href="/guias/vassoura-de-piacava">piaçava</a> e <a href="/guias/vassoura-de-palha-de-sorgo">vassoura de palha de sorgo</a>.</p>
<div class="gallery">{{fig:micro-piacava|Corte transversal de fibra de palmeira ao microscópio.}}{{fig:micro-sorgo|Corte de fibra de sorgo ao microscópio, com feixes vasculares.}}{{fig:micro-nylon|Ponta de cerda sintética se abrindo em filamentos, vista ampliada.}}{{fig:micro-poeira|Poeira doméstica ao microscópio: fibras, grãos e pelos.}}</div>
{{vid:macro-sorgo|Fibras douradas de sorgo-vassoura vistas de perto.}}
<h2 id="flexao">Flexão e memória</h2>
<p>Toda cerda dobra quando a vassoura é empurrada e precisa voltar à posição. Quando é guardada apoiada nas cerdas, ou molhada e posta para secar de pé, a cerda perde essa memória e a vassoura passa a varrer torto. Água morna ajuda a recuperar parte das cerdas sintéticas. Veja <a href="/guias/como-recuperar-cerdas">como recuperar as cerdas</a>.</p>
{{vid:lab-flexao|Como seria um ensaio de flexão: uma placa pressiona as cerdas, que dobram e voltam.}}
<h2 id="poeira">Poeira no chão e no ar</h2>
<p>Uma passada rápida com cerdas duras lança no ar a poeira fina. Passadas curtas e lentas com cerdas macias e densas mantêm o pó no chão. É o que o teste de poeira fina, descrito abaixo, mediria.</p>
{{vid:lab-poeira|Como seria o teste de poeira: vassoura macia juntando pó e areia numa linha sobre um piso.}}
<div class="gallery">{{fig:lab-amostras|Fibras de vassoura em placas de Petri, como numa análise de bancada.}}{{fig:lab-corte-base|Base de vassoura cortada ao meio, com os tufos presos nos furos.}}{{fig:lab-balanca|Como seria a pesagem: sujeira recolhida sobre uma balança.}}{{fig:lab-microscopio|Cerdas de vassoura sobre uma lâmina de microscópio.}}</div>
"""
P3["_lab_science"] = LAB_SCIENCE
LAB_FONTES = [X['ck12'],X['rsquality'],X['fuller'],X['nelson'],SRC['embrapa-piacava']]
