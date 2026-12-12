"""Charts and maps added to existing pages. INSERTS[path] = [(h2 id after which to insert, html)].

All numbers come from the same sources the page already cites (IBGE SIDRA, UN Comtrade/WITS, Guinness, Google autocomplete counts).
"""
from vsite.config import MEDIA, STATIC
import json
from vsite.charts import bars, line, bubble_map, scale, timeline, br

M = MEDIA
_br = json.load(open(f'{M}/ibge_br.json')); _uf = json.load(open(f'{M}/ibge_N3.json'))
_q = _br[0]['resultados'][0]['series'][0]['serie']
PIACAVA = [(int(a), int(_q[a])) for a in sorted(_q)]
ESTADOS = sorted([(s['localidade']['nome'], int(s['serie']['2025'])) for s in _uf[0]['resultados'][0]['series'] if s['serie']['2025'].isdigit() and int(s['serie']['2025']) > 0], key=lambda r: -r[1])
_c = json.load(open(f'{STATIC}/dados/comercio-960310.json'))
EXPORT = [r for r in _c['linhas'] if r['reporter'] not in ('European Union', 'World')]
PT = {'China': 'China', 'Sri Lanka': 'Sri Lanka', 'Indonesia': 'Indonésia', 'Mexico': 'México', 'Serbia': 'Sérvia', 'Serbia, FR(Serbia/Montenegro)': 'Sérvia', 'Uzbekistan': 'Uzbequistão', 'India': 'Índia',
      'Netherlands': 'Países Baixos', 'Thailand': 'Tailândia', 'United States': 'Estados Unidos', 'Viet Nam': 'Vietnã', 'Vietnam': 'Vietnã', 'Brazil': 'Brasil', 'Germany': 'Alemanha',
      'Poland': 'Polônia', 'Spain': 'Espanha', 'Italy': 'Itália', 'Philippines': 'Filipinas', 'Colombia': 'Colômbia', 'Hungary': 'Hungria', 'Belgium': 'Bélgica'}
LL = {'China': (104, 35), 'Sri Lanka': (80.7, 7.8), 'Indonésia': (117, -2), 'México': (-102, 23), 'Sérvia': (21, 44), 'Uzbequistão': (64, 41), 'Índia': (79, 22),
      'Países Baixos': (5.3, 52.2), 'Tailândia': (101, 15), 'Estados Unidos': (-98, 39)}
SRC_IBGE = '<a href="https://sidra.ibge.gov.br/tabela/289" rel="noopener">IBGE, PEVS, tabela 289</a> (dados em <a href="/dados/piacava.json">piacava.json</a>)'
SRC_COM = '<a href="https://wits.worldbank.org/trade/comtrade/en/country/ALL/year/2024/tradeflow/Exports/partner/WLD/product/960310" rel="noopener">UN Comtrade via WITS</a>, código HS 9603.10, 2024 (dados em <a href="/dados/comercio-960310.json">comercio-960310.json</a>)'
_top = [(PT.get(r['reporter'], r['reporter']), r['valor_mil_usd']) for r in sorted(EXPORT, key=lambda r: -r['valor_mil_usd'])[:10]]
_topq = [(PT.get(r['reporter'], r['reporter']), r['quantidade'] / 1e6) for r in sorted([r for r in EXPORT if r.get('quantidade')], key=lambda r: -r['quantidade'])[:10]]

piacava_line = line('Extração de piaçava no Brasil, em toneladas', PIACAVA, SRC_IBGE + '. A queda de 2016 para 2017 (45.662 para 9.783 t) não tem explicação do IBGE e pode ser mudança na coleta; compare os dois lados com cuidado.', notes=[(2017, 'quebra na série?')], unit=' t', ylabel='toneladas', head=('Ano', 'Toneladas'))
estados_bars = bars('Piaçava extraída em 2025, por estado', ESTADOS, SRC_IBGE, unit=' t', hl=('Bahia',), head=('Estado', 'Toneladas'))
export_map = bubble_map('Quem mais exporta vassouras de fibra vegetal (2024, em mil US$)', [(n, *LL[n], v) for n, v in _top if n in LL], SRC_COM, unit=' mil US$', fmt=lambda v: br(v), head=('País', 'Mil US$'))
export_units = bars('Vassouras e escovas de fibra vegetal exportadas em 2024, em milhões de unidades', _topq, SRC_COM + '. Alguns países declaram só valor e ficam de fora.', unit=' mi', fmt=lambda v: br(v, 1), hl=('Sri Lanka',), head=('País', 'Milhões de unidades'))
_sg = json.load(open(f'{STATIC}/dados/sugestoes-vassoura-2026-11-29.json'))['contagem_por_tipo']
_SGN = {'de grama/jardim': 'De grama ou jardim', 'de bruxa / mágica de filme': 'De bruxa (inclui a doença do cacau)', 'de teto': 'De teto', 'nylon': 'De nylon', 'piaçava': 'De piaçava',
        'vassourão / gari': 'Vassourão ou de gari', 'pelo': 'De pelo', 'mop': 'Mop', 'de vaso sanitário': 'De vaso sanitário', 'robô': 'Robô', 'emborrachada / borracha / silicone': 'De silicone ou borracha',
        'palha': 'De palha', 'elétrica': 'Elétrica', 'mágica': 'Mágica', 'de bambu': 'De bambu'}
SUGEST = sorted([(_SGN[k], v) for k, v in _sg.items()], key=lambda r: -r[1])
sugest_bars = bars('Sugestões de busca que citam cada tipo (Google, pt-BR, 29/11/2026)', SUGEST, 'Google Autocompletar, consulta de 29/11/2026 (dados em <a href="/dados/sugestoes-vassoura-2026-11-29.json">sugestoes-vassoura-2026-11-29.json</a>). Conta sugestões, não volume de busca.', fmt=str, head=('Tipo', 'Sugestões'))
recorde = scale('A maior vassoura do mundo, em escala', [('Cabo comum', 1.2), ('Cabo longo', 1.5), ('Cristo Redentor, só a estátua', 30.0), ('Maior vassoura (2006)', 32.65)],
                '<a href="https://www.guinnessworldrecords.com/world-records/largest-(continental)-broom" rel="noopener">Guinness World Records</a> (32,65 m), <a href="/guias/cabo-de-vassoura">guia do cabo</a> (1,20 m e 1,50 m) e <a href="https://pt.wikipedia.org/wiki/Cristo_Redentor" rel="noopener">Wikipédia, Cristo Redentor</a> (30 m de estátua, mais 8 m de pedestal).')
TL = [(1797, 'Sorgo de Hadley'), (1829, '1ª patente'), (1858, 'Varredeira'), (1893, 'Mop'), (1901, 'Aspirador'), (1940, 'Fantasia'), (1960, 'Vassourinha de Jânio'), (1970, 'Broom-Hilda'),
      (2002, 'Roomba'), (2005, 'Quadribol real'), (2006, 'Maior vassoura'), (2014, 'Swachh Bharat'), (2026, 'Muralha')]
historia_tl = timeline('Dois séculos de vassoura, em 13 pontos (em ordem, sem escala)', TL, 'a linha do tempo abaixo e as fontes desta página.')

INSERTS = {
    '/dados': [('piacava', piacava_line + estados_bars)],
    '/mercado-de-vassouras': [('brasil', piacava_line), ('mundo', export_map)],
    '/quantas-vassouras-existem': [('mundo', export_map + export_units)],
    '/vassouras-mais-populares': [('buscas', sugest_bars)],
    '/recordes-de-vassoura': [('maior', recorde)],
    '/historia-da-vassoura': [('linha-do-tempo', historia_tl)],
    '/guias/vassoura-de-piacava': [],
}
