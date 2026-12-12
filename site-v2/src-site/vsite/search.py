"""On-page search index for the home form: titles, body, games, songs, zoom, videos.

The matcher lives in static/js/busca.js (synonyms, accent folding, typos). This module only
builds the compact JSON embedded in the home page. Entries carry a short label, a thumbnail
and extra tokens from the page body so a query like "átomo" or "Harry Potter" can hit.
"""
import re, json, html, unicodedata
from vsite.media import IMG

# Pages always offered when the query is generic ("vassoura") or matches nothing well.
POPULAR = [
    '/zoom',
    '/jogos/qual-vassoura-voce-seria',
    '/jogos/equilibre-a-vassoura',
    '/jogos/varre-poeira',
    '/jogos/vassoura-3d',
    '/guias/tipos-de-vassoura',
    '/catalogo',
    '/galeria',
    '/musicas-sobre-vassouras',
    '/guias/como-varrer-a-casa',
]

# Mutual synonym groups, already without accents (folded at use). A token in a group
# is searchable by any other member of the same group.
SYN_GROUPS = [
    ['vassoura', 'vassouras', 'broom', 'brooms', 'escoba', 'escobas', 'balai', 'hoki', 'besom', 'broomstick'],
    ['rodo', 'rodos', 'squeegee', 'puxaagua', 'puxador'],
    ['pa', 'pas', 'dustpan', 'recolhedor', 'pazinha'],
    ['cerda', 'cerdas', 'fibra', 'fibras', 'fio', 'fios', 'tufo', 'tufos', 'bristle', 'bristles'],
    ['piacava', 'piassava', 'piacaba', 'attalea', 'piacaveira'],
    ['varrer', 'varre', 'varri', 'varrendo', 'varredura', 'varredoura', 'sweep', 'sweeping', 'sweeps'],
    ['pelo', 'pelos', 'pelame', 'pelucia'],
    ['nylon', 'nailon', 'sintetico', 'sinteticos'],
    ['porcelanato', 'porcelanatos', 'ceramica', 'ceramicas'],
    ['emborrachada', 'emborrachadas', 'borracha', 'silicone'],
    ['bruxa', 'bruxas', 'witch', 'witches', 'potter', 'hogwarts', 'nimbus'],
    ['jogo', 'jogos', 'game', 'games', 'brinquedo', 'brinquedos', 'quiz'],
    ['musica', 'musicas', 'cancao', 'cancoes', 'som', 'audio', 'forro', 'hino', 'song', 'songs'],
    ['zoom', 'atomo', 'atomos', 'quantum', 'quark', 'quarks', 'planck', 'celula', 'celulas', 'microscopio'],
    ['cabo', 'cabos', 'haste', 'hastes', 'handle'],
    ['mop', 'mops', 'esfregao', 'esfrego'],
    ['quintal', 'calcada', 'jardim', 'garagem', 'rua'],
    ['poeira', 'poeiras', 'dust', 'po'],
    ['loja', 'lojas', 'comprar', 'compra', 'compro', 'shop', 'buy', 'amazon', 'magalu', 'afiliado'],
    ['pet', 'cachorro', 'cachorros', 'gato', 'gatos', 'animal'],
]

STOP = set('a o os as um uma uns umas de da do das dos e ou mas em na no nas nos num numa por para pra com sem sob entre ate se sua seu suas seus que nao ja so isso isto esse essa esses essas aquele aquela aquilo muito pouco mais menos the of and to in is it on'.split())

# "vassoura" and friends are too common to be useful once the query has a more specific word.
GENERIC = set('vassoura vassouras broom brooms escoba escobas'.split())

SKIP = {'/', '/404'}


def fold(s):
    s = unicodedata.normalize('NFD', str(s))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()


def tokens(s):
    return [t for t in re.split(r'[^a-z0-9]+', fold(s)) if t]


def plain(src):
    t = re.sub(r'(?is)<script[^>]*>.*?</script>', ' ', src or '')
    t = re.sub(r'(?is)<style[^>]*>.*?</style>', ' ', t)
    t = re.sub(r'(?is)<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def label(path, kind=''):
    if path == '/zoom' or path.startswith('/zoom/'):
        return 'Zoom'
    if path == '/jogos':
        return 'Jogos'
    if path.startswith('/jogos/'):
        return 'Jogo'
    if path in ('/musicas-sobre-vassouras', '/voz-da-vassoura') or 'musica' in path:
        return 'Música'
    if path == '/galeria':
        return 'Vídeos'
    if path.startswith('/guias'):
        return 'Guia'
    if path.startswith('/catalogo'):
        return 'Catálogo'
    if path.startswith('/mundo') or path.startswith('/vassouras-do-mundo'):
        return 'Mundo'
    if path.startswith('/listas'):
        return 'Lista'
    return {
        'guide': 'Guia', 'item': 'Catálogo', 'collection': 'Coleção',
        'article': 'Página', 'faq': 'Perguntas', 'page': 'Página',
    }.get(kind, 'Página')


def thumb(key):
    m = IMG.get(key)
    if not m or not m.get('widths'):
        return '', 0, 0
    w = 480 if 480 in m['widths'] else m['widths'][0]
    h = max(1, round(m['h'] * w / m['w']))
    return f'/img/{key}-{w}.webp', w, h


def _faq_text(faq):
    parts = []
    for item in faq or []:
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            parts.append(item[0]); parts.append(item[1])
        elif isinstance(item, dict):
            parts.append(item.get('q') or item.get('name') or '')
            parts.append(item.get('a') or item.get('text') or '')
    return ' '.join(parts)


def _body_tokens(page):
    bits = [
        page.get('h1') or '',
        page.get('title') or '',
        page.get('desc') or '',
        plain(page.get('main') or ''),
        _faq_text(page.get('faq')),
        page.get('path') or '',
    ]
    seen, out = set(), []
    for t in tokens(' '.join(bits)):
        if t in STOP or t in seen or len(t) < 2:
            continue
        seen.add(t)
        out.append(t)
        if len(out) >= 70:
            break
    return out


def build_index(pages):
    idx = []
    for p in pages:
        path = p.get('path') or ''
        if path in SKIP:
            continue
        title = (p.get('h1') or p.get('title') or path).strip()
        desc = re.sub(r'\s+', ' ', (p.get('desc') or '')).strip()[:160]
        img, iw, ih = thumb(p.get('img') or '')
        rec = {
            't': title,
            'd': desc,
            'h': path,
            'k': label(path, p.get('kind') or ''),
            'i': img,
            'iw': iw,
            'ih': ih,
            'w': ' '.join(_body_tokens(p)),
        }
        if path in POPULAR:
            rec['p'] = POPULAR.index(path) + 1
        idx.append(rec)
    return idx


def index_script(pages):
    blob = json.dumps(build_index(pages), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return '<script type="application/json" data-index>' + blob + '</script>'


def inject_index(h, pages):
    script = index_script(pages)
    new, n = re.subn(
        r'<script type="application/json" data-index>.*?</script>',
        script, h, count=1, flags=re.S)
    if n != 1:
        raise SystemExit('search: data-index script not found on the home page')
    # A slightly broader hint than "ex.: porcelanato" — still inside the page form, not the header.
    new = new.replace(
        'placeholder="ex.: porcelanato"',
        'placeholder="ex.: piaçava, rodo, um jogo"',
        1)
    return new
