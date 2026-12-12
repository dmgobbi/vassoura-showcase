"""/zoom: Do cabo ao quantum. Um zoom contínuo de uma vassoura de piaçava ao comprimento de Planck.

Três caminhos, um por parte da vassoura: as cerdas, o cabo (madeira) e a virola (aço). O motor fica em src-site/zoom/
(three.js 0.170.0 fixado, empacotado com esbuild em static/assets/zoom/); os níveis abaixo são a única fonte dos
textos: viram a lista da página, o Markdown gêmeo e o JSON que o motor lê. ADR 0006.
"""
import json, os
from vsite.config import esc, STATIC
from vsite.media import IMG

# z = log10 do campo de visão em metros (o lado menor da tela) em que o nível fica no centro
NIVEIS = [
    dict(curto='Vassoura', nome='Uma vassoura de piaçava', z=0.2, escala='1,5 m', tipo='Modelo 3D',
         texto='Cabo de madeira envernizada, virola de aço e cerdas de piaçava, a fibra da palmeira Attalea funifera, nativa do sul da Bahia. Escolha por onde entrar: as cerdas, o cabo ou a virola. Toque na parte ou use os botões.',
         fonte=('Wikipédia: Attalea funifera', 'https://pt.wikipedia.org/wiki/Attalea_funifera')),
    dict(curto='Cerdas', nome='As cerdas', z=-0.95, escala='10 cm', tipo='Modelo 3D',
         texto='Cada cerda é uma fibra inteira tirada da base da folha da palmeira, dura e com cerca de 1 mm de diâmetro. Ficam presas em tufos, em furos no bloco de madeira.',
         fonte=('Ferreira, Ferreira e Monteiro (2018), Matéria', 'https://scielo.br/j/rmat/a/FfMJq3f3MmfhPjTCyTFNX7x/?lang=en')),
    dict(curto='Cerda', nome='A ponta de uma cerda', z=-2.4, escala='1 mm', tipo='Modelo 3D',
         texto='A ponta cortada de uma cerda de piaçava. A fibra é rica em lignina, o que a deixa rígida e resistente à água: por isso a piaçava aguenta quintal e calçada.',
         fonte=('Schuchardt e colegas (1995): composição química da piaçava', 'https://repositorio.usp.br/item/000900799')),
    dict(curto='Fibras', nome='Corte da cerda', z=-3.9, escala='100 µm', tipo='Visualização científica · esquemática',
         texto='Em corte, a cerda é um feixe de fibras: células de esclerênquima de parede muito grossa, mortas na maturidade, agrupadas em volta dos vasos que levavam água pela folha.',
         fonte=('Wikipédia: Esclerênquima', 'https://pt.wikipedia.org/wiki/Escler%C3%AAnquima')),
    dict(curto='Parede', nome='A parede da célula', z=-5.3, escala='5 µm', tipo='Visualização científica · esquemática',
         texto='A parede de cada fibra tem camadas: a lamela média, que cola uma célula na outra, a parede primária e as camadas S1, S2 e S3 da parede secundária. A S2 é a mais grossa e é ela que dá a resistência.',
         fonte=('Wikipedia: Secondary cell wall', 'https://en.wikipedia.org/wiki/Secondary_cell_wall')),
    dict(curto='Microfibrilas', nome='Microfibrilas de celulose', z=-7.2, escala='50 nm', tipo='Visualização científica · esquemática',
         texto='Dentro da S2 correm microfibrilas de celulose de uns 3 nm de diâmetro, quase paralelas ao eixo da célula, num cimento de hemicelulose e lignina. Vista lateral.',
         fonte=('Thomas e colegas (2013), Plant Physiology', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3532275/')),
    dict(curto='Celulose', nome='A molécula de celulose', z=-8.5, escala='2 nm', tipo='Visualização científica · esquemática',
         texto='Cada microfibrila junta de 18 a 24 cadeias de celulose. Cada cadeia é uma fila de glicoses, uma virada 180° em relação à vizinha, a cada 1,04 nm. Os pontos azuis são pontes de hidrogênio entre cadeias.',
         fonte=('Wikipédia: Celulose', 'https://pt.wikipedia.org/wiki/Celulose')),
    dict(curto='Átomos', nome='Carbono, oxigênio, hidrogênio', z=-9.35, escala='0,4 nm', tipo='Visualização científica · esquemática',
         texto='A celulose é (C₆H₁₀O₅)ₙ: cinza é carbono, vermelho é oxigênio, branco é hidrogênio. O mergulho segue para o carbono 1 de uma glicose.',
         fonte=('PubChem: Cellulose', 'https://pubchem.ncbi.nlm.nih.gov/compound/Cellulose')),
    dict(curto='Elétrons', nome='A nuvem de elétrons', z=-10.0, escala='100 pm', tipo='Visualização científica · esquemática',
         texto='Elétrons não giram em órbitas. A nuvem mostra onde é provável achá-los: dois perto do núcleo (1s) e quatro em lóbulos apontados para as quatro ligações do carbono (sp³). Calculada com orbitais hidrogenoides e cargas efetivas de Slater.',
         fonte=('Wikipédia: Orbital atômico', 'https://pt.wikipedia.org/wiki/Orbital_at%C3%B4mico')),
    dict(curto='Vazio', nome='O átomo é quase todo vazio', z=-11.8, escala='1 pm', tipo='Escala real',
         texto='O núcleo é umas 100 mil vezes menor que o átomo. Se o átomo tivesse o tamanho do Maracanã, o núcleo seria do tamanho de uma semente de gergelim no meio do campo. O ponto de luz marca onde ele está.',
         fonte=('Wikipédia: Átomo', 'https://pt.wikipedia.org/wiki/%C3%81tomo')),
    dict(curto='Núcleo', nome='O núcleo do carbono-12', z=-14.1, escala='5 fm', tipo='Visualização científica · esquemática',
         texto='Seis prótons (quentes) e seis nêutrons (frios), num raio de carga de cerca de 2,5 fm, ou 2,5 × 10⁻¹⁵ m. Prótons e nêutrons não são bolinhas duras: as esferas são só uma forma de mostrar onde estão.',
         fonte=('Angeli e Marinova (2013): raios de carga nucleares', 'https://doi.org/10.1016/j.adt.2011.12.006')),
    dict(curto='Próton', nome='Dentro de um próton', z=-15.1, escala='1 fm', tipo='Visualização científica · esquemática',
         texto='O próton tem raio de carga de cerca de 0,84 fm. Dentro dele, três quarks de valência (dois up e um down) presos por glúons num tubo de força em Y, e pares de quark e antiquark que aparecem e somem. As cores são o nome da carga de cor, não cores de verdade.',
         fonte=('NIST CODATA: raio de carga do próton', 'https://physics.nist.gov/cgi-bin/cuu/Value?rp')),
    dict(curto='Quarks', nome='Um quark', z=-17.6, escala='3 am', tipo='Visualização científica · esquemática',
         texto='Nenhum experimento achou tamanho para o quark. Se ele tiver um, é menor que 0,43 × 10⁻¹⁸ m, o limite medido no acelerador HERA. Até onde se sabe, é um ponto.',
         fonte=('ZEUS Collaboration (2016): limite para o raio do quark', 'https://arxiv.org/abs/1604.01280')),
    dict(curto='Deserto', nome='Sem medida', z=-26.0, escala='10⁻²⁶ m', tipo='Escala sem medida',
         texto='Daqui para baixo, nenhum experimento enxerga. São 16 ordens de grandeza entre o menor limite medido e o comprimento de Planck. O que você vê é só a escala passando.',
         fonte=None),
    dict(curto='Planck', nome='Comprimento de Planck', z=-34.6, escala='1,6 × 10⁻³⁵ m', tipo='Hipótese · esquemática',
         texto='1,616 × 10⁻³⁵ m. Nessa escala, a ideia de John Wheeler (1955) é que o próprio espaço-tempo borbulhe: a espuma quântica. É hipótese, não observação. Fim da linha: uma vassoura tem 34 ordens de grandeza a mais que isso.',
         fonte=('NIST CODATA: comprimento de Planck', 'https://physics.nist.gov/cgi-bin/cuu/Value?plkl')),
]
# os outros dois caminhos: começam na mesma vassoura e terminam na mesma cauda (próton, quark, deserto, Planck)
_V = {n['curto']: n for n in NIVEIS}
CAUDA = [_V['Próton'], _V['Quarks'], _V['Deserto'], _V['Planck']]
_AE = 'https://repositorio.unesp.br/server/api/core/bitstreams/e0bdbd25-867b-4963-8b05-d586a2e3622f/content'
CABO = [_V['Vassoura'],
    dict(curto='Cabo', nome='O cabo', z=-1.55, escala='3 cm', tipo='Modelo 3D',
         texto='Cabos de vassoura são torneados de madeira de reflorestamento, quase sempre pinus ou eucalipto, e depois lixados e envernizados. Este é de eucalipto: o mergulho segue por ele.',
         fonte=('WoodFlow: o que são cabos de madeira', 'https://woodflow.com.br/blog/o-que-sao-cabos-de-madeira')),
    dict(curto='Verniz', nome='Verniz e veio', z=-2.6, escala='2,5 mm', tipo='Visualização científica · esquemática',
         texto='O verniz é uma película fina e transparente que protege a madeira da água e do desgaste. Através dele se vê o veio: faixas de crescimento e os vasos, como tracinhos escuros.',
         fonte=('Wikipédia: Verniz', 'https://pt.wikipedia.org/wiki/Verniz')),
    dict(curto='Fibras', nome='Fibras, vasos e raios', z=-3.75, escala='200 µm', tipo='Visualização científica · esquemática',
         texto='Sem o verniz, a madeira vista de lado, num corte tangencial: fibras compridas (no eucalipto, cerca de 1,1 mm por 20 µm), um vaso de uns 120 µm com a parede cheia de pontuações, e raios de uma célula só de largura.',
         fonte=('Revista Árvore: fibras e vasos do Eucalyptus grandis', 'https://www.scielo.br/j/rarv/a/QFRydZZvmMf93NctG6fyrGS/?lang=pt')),
    dict(curto='Parede', nome='A parede de uma fibra', z=-5.2, escala='6 µm', tipo='Visualização científica · esquemática',
         texto='Cada fibra é uma célula morta: uma parede de 3,5 a 4 µm em volta de um lume vazio. Na face da parede correm as microfibrilas da camada S2, quase paralelas ao eixo da célula.',
         fonte=('Anatomia da madeira de Eucalyptus grandis (Unesp)', _AE)),
    dict(curto='Lignina', nome='Celulose, hemicelulose e lignina', z=-7.2, escala='50 nm', tipo='Visualização científica · esquemática',
         texto='Na parede, microfibrilas de celulose de uns 3 nm correm num cimento de hemicelulose e lignina. No eucalipto, a lignina é cerca de 27% da madeira; celulose e hemiceluloses somam uns 69%. A lignina é o que deixa a madeira dura.',
         fonte=('Revista Árvore: composição química do Eucalyptus grandis', 'https://www.scielo.br/j/rarv/a/rCGGZHhB3LjZd8cfmkkhQhk/?lang=pt')),
    _V['Celulose'], _V['Átomos'], _V['Elétrons'], _V['Vazio'], _V['Núcleo']] + CAUDA
VIROLA = [_V['Vassoura'],
    dict(curto='Virola', nome='A virola', z=-1.5, escala='3 cm', tipo='Modelo 3D',
         texto='O anel de metal que prende o cabo ao bloco. Aqui, uma chapa fina de aço como a folha de flandres: aço de baixo carbono com uma película de estanho dos dois lados, contra a ferrugem. O mergulho segue pelo aço.',
         fonte=('Wikipédia: Folha de flandres', 'https://pt.wikipedia.org/wiki/Folha_de_flandres')),
    dict(curto='Superfície', nome='A superfície da chapa', z=-2.7, escala='2 mm', tipo='Visualização científica · esquemática',
         texto='De perto, o metal liso mostra as marcas da laminação, que afinou a chapa entre rolos, e riscos do uso. O estanho tem frações de micrômetro; daqui para baixo, o que se vê é o aço.',
         fonte=('Wikipédia: Laminação', 'https://pt.wikipedia.org/wiki/Lamina%C3%A7%C3%A3o')),
    dict(curto='Grãos', nome='Os grãos do aço', z=-3.9, escala='130 µm', tipo='Visualização científica · esquemática',
         texto='Lixada, polida e atacada com ácido, como se faz em metalografia, a chapa mostra seus grãos: cristais de ferrita (ferro alfa) de algumas dezenas de micrômetros, separados por contornos escuros. Cada grão é um cristal só, com a própria orientação.',
         fonte=('Wikipédia: Metalografia', 'https://pt.wikipedia.org/wiki/Metalografia')),
    dict(curto='Defeitos', nome='Discordâncias', z=-5.6, escala='2,5 µm', tipo='Visualização científica · esquemática',
         texto='Dentro de um grão, no microscópio eletrônico de transmissão, aparecem as discordâncias: linhas onde uma fileira de átomos está fora do lugar. É o deslizar delas que deixa o aço dobrar sem quebrar, e dobrar a chapa a frio multiplica as discordâncias e endurece o metal.',
         fonte=('Wikipedia: Dislocation', 'https://en.wikipedia.org/wiki/Dislocation')),
    dict(curto='Colunas', nome='Colunas de átomos', z=-8.3, escala='5 nm', tipo='Visualização científica · esquemática',
         texto='Longe dos defeitos, o cristal é perfeito. Visto ao longo de uma aresta do cubo, como numa microscopia eletrônica de alta resolução, os átomos de ferro se alinham em colunas, num quadriculado com 0,2 nm entre vizinhas.',
         fonte=('Wikipedia: High-resolution transmission electron microscopy', 'https://en.wikipedia.org/wiki/High-resolution_transmission_electron_microscopy')),
    dict(curto='Cristal', nome='Ferro alfa: cúbico de corpo centrado', z=-9.3, escala='5 Å', tipo='Visualização científica · esquemática',
         texto='Abaixo de 912 °C, o ferro se arruma em cubos com um átomo em cada canto e um no centro. A aresta do cubo (em amarelo) mede cerca de 0,29 nm. O mergulho segue para o átomo do centro.',
         fonte=('Wikipedia: Allotropes of iron', 'https://en.wikipedia.org/wiki/Allotropes_of_iron')),
    dict(curto='Elétrons', nome='Os 26 elétrons do ferro', z=-10.0, escala='100 pm', tipo='Visualização científica · esquemática',
         texto='A nuvem mostra onde é provável achar cada elétron: as camadas internas apertadas perto do núcleo, seis elétrons 3d em lóbulos (laranja) e os dois 4s mais de fora (azul), que no metal circulam entre os átomos. Calculada com cargas efetivas de Slater.',
         fonte=("Wikipedia: Slater's rules", 'https://en.wikipedia.org/wiki/Slater%27s_rules')),
    dict(curto='Vazio', nome='O átomo é quase todo vazio', z=-11.8, escala='1 pm', tipo='Escala real',
         texto='O núcleo do ferro tem uns 9 fm de diâmetro: quase 30 mil vezes menos que o átomo. O ponto de luz marca onde ele está.',
         fonte=('Wikipédia: Ferro', 'https://pt.wikipedia.org/wiki/Ferro')),
    dict(curto='Núcleo', nome='O núcleo do ferro-56', z=-13.8, escala='16 fm', tipo='Visualização científica · esquemática',
         texto='26 prótons (quentes) e 30 nêutrons (frios), num raio de carga de cerca de 3,7 fm. O ferro-56 é um dos núcleos mais firmemente ligados que existem. As esferas são só uma forma de mostrar onde estão.',
         fonte=('Wikipedia: Iron-56', 'https://en.wikipedia.org/wiki/Iron-56'))] + CAUDA
CAMINHOS = [('cerdas', 'Cerdas', 'Pelas cerdas', NIVEIS), ('cabo', 'Cabo', 'Pelo cabo', CABO), ('virola', 'Virola', 'Pela virola', VIROLA)]
def _com_from(ns):
    out = []
    for i, n in enumerate(ns):
        n = dict(n); n['from'] = 99 if i == 0 else round((ns[i - 1]['z'] + n['z']) / 2, 3); out.append(n)
    return out
_JSON = dict(paths={k: [{c: n[c] for c in ('curto', 'nome', 'z', 'from', 'tipo', 'texto', 'fonte')} for n in _com_from(ns)] for k, _, _, ns in CAMINHOS},
             names={k: t for k, _, t, _ in CAMINHOS})
_MAN = json.load(open(os.path.join(STATIC, 'assets', 'zoom', 'manifest.json')))

def _poster():
    """A still of the same 3D scene, shown at once while the engine loads (hidden when the first frame is drawn)."""
    if 'zoom-poster' not in IMG: return ''
    d = IMG['zoom-poster']; km = 'zoom-poster-m' if 'zoom-poster-m' in IMG else 'zoom-poster'; m = IMG[km]
    sset = lambda k, mm, ext: ', '.join(f'/img/{k}-{w}.{ext} {w}w' for w in mm['widths'])
    return ('<picture class="zx__poster">'
            f'<source media="(max-aspect-ratio: 4/5)" type="image/avif" srcset="{sset(km, m, "avif")}" sizes="100vw">'
            f'<source media="(max-aspect-ratio: 4/5)" type="image/webp" srcset="{sset(km, m, "webp")}" sizes="100vw">'
            f'<source type="image/avif" srcset="{sset("zoom-poster", d, "avif")}" sizes="100vw">'
            f'<source type="image/webp" srcset="{sset("zoom-poster", d, "webp")}" sizes="100vw">'
            f'<img src="/img/zoom-poster-{d["widths"][-1]}.webp" width="{d["w"]}" height="{d["h"]}" alt="" fetchpriority="high" decoding="async"></picture>')

ICON_X = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
ICON_PLAY = '<svg class="zx__ico zx__ico--play" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M8 5.5v13l10-6.5z" fill="currentColor"/></svg>'
ICON_BACK = '<svg class="zx__ico zx__ico--back" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" hidden><path d="M7 10.2V6.2h4" stroke="currentColor" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.1 6.5a6.2 6.2 0 1 1-1.5 6.8" stroke="currentColor" stroke-width="1.7" fill="none" stroke-linecap="round"/></svg>'
ICON_PREV = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M20 6l-9 6 9 6M6 5.5v13" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NEXT = '<svg class="zx__ico zx__ico--fwd" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 6l9 6-9 6M18 5.5v13" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_START = '<svg class="zx__ico zx__ico--start" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" hidden><path d="M11 6l-6 6 6 6M19 6l-6 6 6 6" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HEAD = f'''<section class="zx" id="zx" aria-labelledby="zx-h1">
{_poster()}<canvas class="zx__gl" aria-label="Uma vassoura de piaçava em 3D, girando devagar num estúdio escuro."></canvas>
<div class="zx__intro wrap">
  <p class="zx__crumb"><a href="/">vassoura.com.br</a> / <a href="/do-big-bang-a-vassoura">Ciência</a></p>
  <h1 id="zx-h1" class="zx__title">Do cabo<br>ao quantum</h1>
  <p class="zx__lead">Uma vassoura de piaçava, aproximada 35 ordens de grandeza, por três caminhos: pela cerda, pelo cabo de madeira ou pela virola de aço. Da célula à molécula, do átomo ao próton, até o comprimento de Planck.</p>
  <p class="zx__go"><button type="button" class="zx__btn" data-act="open">{ICON_PLAY}<span>Explorar</span></button><span class="zx__note">Tela cheia. Belisque, role ou use as setas.</span></p>
  <p class="zx__fallback">Seu navegador não abriu o 3D (WebGL 2). Os níveis estão descritos logo abaixo.</p>
</div>
<div class="zx__hud" hidden>
  <div class="zx__top">
    <button type="button" class="zx__exit" data-act="close" aria-label="Sair do zoom">{ICON_X}</button>
    <div class="zx__parts" role="group" aria-label="Por onde entrar"><span class="zx__parts-l">Entrar por</span>{''.join(f'<button type="button" data-part="{k}" aria-pressed="false">{b}</button>' for k, b, _, _ in CAMINHOS)}</div>
    <p class="zx__scale" aria-live="off"><span class="zx__num">1,62 m</span><span class="zx__pow">10⁰ m</span><span class="zx__lbl">campo de visão</span></p>
  </div>
  <div class="zx__ruler" aria-label="Escala, em potências de dez"><div class="zx__ticks"></div><div class="zx__lvls"></div><div class="zx__mark"></div></div>
  <div class="zx__bottom">
    <div class="zx__card" aria-live="polite"><p class="zx__idx"></p><h2 class="zx__name"></h2><p class="zx__txt"></p><p class="zx__meta"><span class="zx__tag"></span><a class="zx__src" target="_blank" rel="noopener"></a></p></div>
    <div class="zx__ctl" role="group" aria-label="Controles do zoom">
      <button type="button" data-act="out" aria-label="Afastar"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 12h12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
      <button type="button" data-act="prev" aria-label="Nível anterior" title="Nível anterior" disabled>{ICON_PREV}</button>
      <button type="button" data-act="tour" aria-pressed="false" class="zx__tour">{ICON_PLAY}{ICON_BACK}<span>Viagem</span></button>
      <button type="button" data-act="next" aria-label="Pular para o próximo nível" title="Próximo nível">{ICON_NEXT}{ICON_START}</button>
      <button type="button" data-act="in" aria-label="Aproximar"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 12h12M12 6v12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
    </div>
  </div>
</div>
<script type="application/json" id="zx-niveis">{json.dumps(_JSON, ensure_ascii=False).replace('</', '<\\/')}</script>
</section>'''

def _lista(ns):
    return '<ol class="zx-list">' + ''.join(
        f'<li><p class="zx-list__scale">{esc(n["escala"])}</p><h3>{esc(n["nome"])}</h3><p>{esc(n["texto"])}</p>'
        f'<p class="zx-list__meta">{esc(n["tipo"])}' + (f' · <a href="{n["fonte"][1]}" rel="noopener">{esc(n["fonte"][0])}</a>' if n['fonte'] else '') + '</p></li>' for n in ns) + '</ol>'
_FIM = {id(n) for n in CAUDA} | {id(NIVEIS[0])}
LISTA = (f'<h2 id="niveis">Pelas cerdas: {len(NIVEIS)} níveis</h2>' + _lista(NIVEIS)
         + f'<h2 id="cabo">Pelo cabo: {len(CABO)} níveis</h2><p>Começa na mesma vassoura. Da celulose para baixo, o caminho é o mesmo das cerdas: a madeira também é feita de celulose. Os níveis próprios do cabo:</p>' + _lista([n for n in CABO if id(n) not in _FIM and n not in NIVEIS])
         + f'<h2 id="virola">Pela virola: {len(VIROLA)} níveis</h2><p>Começa na mesma vassoura e, depois do núcleo de ferro, termina no mesmo próton, no mesmo quark e no mesmo comprimento de Planck. Os níveis próprios da virola:</p>' + _lista([n for n in VIROLA if id(n) not in _FIM]))

SOBRE = ('<h2 id="como">Como foi feito</h2>'
         '<p>Cada nível é desenhado na unidade dele (metro, micrômetro, nanômetro, ångström, picômetro, fentômetro), a partir do mesmo campo de visão, e um nível se dissolve no outro quando as escalas se encontram. A vassoura, a celulose, o cristal de ferro e os núcleos são modelos 3D com luz física; o corte da cerda, a madeira, o aço, as microfibrilas, o próton e o vácuo são desenhados pixel a pixel na placa de vídeo. As nuvens de elétrons usam orbitais hidrogenoides com as cargas efetivas de Slater do carbono e do ferro.</p>'
         '<p>Abaixo da vassoura, tudo é visualização esquemática: as proporções e as escalas seguem as fontes, mas a aparência é uma escolha de desenho. Nenhum microscópio fotografa um próton. A ideia vem de <a href="https://en.wikipedia.org/wiki/Powers_of_Ten_(film)" rel="noopener">Powers of Ten</a> (1977), de Charles e Ray Eames.</p>'
         '<p>Quer a vassoura inteira, cerda por cerda? Veja a <a href="/jogos/vassoura-3d">vassoura 3D</a>. A história do outro lado da escala está em <a href="/do-big-bang-a-vassoura">Do Big Bang à vassoura</a>.</p>')

PAGE = dict(path='/zoom', crumb='Do cabo ao quantum', img='j5-piacava', order=5, toc=False, meta='Ciência', foot='Curiosidades',
            title='Do cabo ao quantum: zoom de uma vassoura até o comprimento de Planck',
            h1='Do cabo ao quantum',
            desc='Um zoom contínuo de 35 ordens de grandeza, pela cerda, pelo cabo de madeira ou pela virola de aço: da célula à celulose, do cristal de ferro ao átomo, ao próton, aos quarks e ao comprimento de Planck, com escala e fonte em cada nível.',
            lead='Uma vassoura, aproximada 35 ordens de grandeza.',
            head_html=HEAD,
            html=LISTA + SOBRE,
            scripts=f'<script type="module" src="{_MAN["js"]}"></script>',
            faq=[('Dá para ver um átomo de verdade num microscópio?', 'Dá para ver a posição de átomos com microscópios de tunelamento e microscópios eletrônicos de transmissão de alta resolução, mas não a nuvem de elétrons como ela é desenhada aqui. Abaixo do átomo, tudo é medido de forma indireta, com aceleradores.'),
                 ('Quantas ordens de grandeza há entre uma vassoura e o comprimento de Planck?', 'Cerca de 35: uma vassoura tem 1,5 m, e o comprimento de Planck é 1,6 × 10⁻³⁵ m.'),
                 ('Por que três caminhos?', 'Porque a vassoura é feita de três materiais: a fibra da palmeira nas cerdas, madeira no cabo e aço na virola. A fibra e a madeira são de celulose e lignina e terminam no carbono; o aço termina no ferro. Abaixo do núcleo, os três caminhos se juntam no mesmo próton.'),
                 ('O quark tem tamanho?', 'Não se sabe. Nenhum experimento achou tamanho; se houver, é menor que 0,43 × 10⁻¹⁸ m, segundo a colaboração ZEUS, no acelerador HERA.')],
            fontes=list(dict.fromkeys((n['fonte'][0], n['fonte'][1]) for ns in (NIVEIS, CABO, VIROLA) for n in ns if n['fonte'])) + [
                ('Leinweber: visualizações de QCD na rede (Universidade de Adelaide)', 'https://www.physics.adelaide.edu.au/theory/staff/leinweber/VisualQCD/Nobel/'),
                ('Wikipedia: Quantum foam', 'https://en.wikipedia.org/wiki/Quantum_foam'),
                ('Wikipedia: Powers of Ten (1977)', 'https://en.wikipedia.org/wiki/Powers_of_Ten_(film)')])
