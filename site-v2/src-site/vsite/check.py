"""Local checks on the built site: broken internal links/anchors, duplicate ids, forbidden wording."""
import os, re, collections
from vsite.config import OUT

FORBIDDEN = ['em breve', 'em pesquisa', 'próximos verbetes', 'ilustrativ', 'prévia', 'em construção', 'lorem', 'gerad[oa] por IA', 'inteligência artificial',
             'fotografad', 'R\\$ ?\\d', '★', 'nota \\d', 'avaliaç']

# One quiet disclosure per page with generated images or videos (issue #55).
NOTE_IMG = 'As imagens desta página são ilustrações.'
NOTE_VID = 'Os vídeos desta página são ilustrações.'
NOTE_BOTH = 'As imagens e os vídeos desta página são ilustrações.'
NOTE_RE = re.compile(
    r'(?:As imagens(?: e os vídeos)? desta página são ilustrações\.|Os vídeos desta página são ilustrações\.)'
)

def media_kind(html):
    """'img', 'vid', 'both', or None, looking only at visible content (not JSON-LD / OG in <head>)."""
    img = bool(re.search(r'/img/|hero__bg|hero-cine', html))
    vid = bool(re.search(r'/vid/|<video\b', html))
    if img and vid: return 'both'
    if vid: return 'vid'
    if img: return 'img'
    return None

def note_for(kind):
    return {'img': NOTE_IMG, 'vid': NOTE_VID, 'both': NOTE_BOTH}[kind]

def page_body(s):
    """<main> plus anything after it (scripts), so JS media prefixes count; <head> JSON-LD does not."""
    m = re.search(r'<main id="conteudo">(.*?)</main>(.*)</body>', s, re.S)
    return (m.group(1) + m.group(2)) if m else s

STORE_HOSTS = r'(?:www\.)?(?:amazon\.com\.br|amzn\.to|a\.co|mercadolivre\.com\.br|produto\.mercadolivre\.com\.br|magazineluiza\.com\.br|magazinevoce\.com\.br|meli\.la)'

def affiliate_problems(p, s):
    """Issue #48 house rules for affiliate links (fatal):
    - a buy link goes through /ir/<id> and carries rel="... sponsored" and noopener noreferrer;
    - a page with any /ir/ link shows the plain-language disclosure (one quiet footer line on /loja; the Amazon
      Associates sentence is checked by tests/test_afiliados.py);
    - no page links a store with an affiliate parameter directly (those IDs live only in content/loja/programs.json)."""
    from vsite import afiliados
    out = []
    ir = re.findall(r'<a\b[^>]*href="/ir/[^"]*"[^>]*>', s)
    for a in ir:
        rel = re.search(r'rel="([^"]*)"', a)
        rel = set(rel.group(1).split()) if rel else set()
        if not {'sponsored', 'noopener', 'noreferrer'} <= rel: out.append((p, 'affiliate link without rel="noopener noreferrer sponsored": ' + a[:120]))
    if ir:
        plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', s))
        if plain.count(afiliados.AVISO) < 1: out.append((p, 'affiliate links without the disclosure text'))
    for u in re.findall(r'href="(https?://' + STORE_HOSTS + r'/[^"]*)"', s):
        if re.search(r'[?&](?:amp;)?(tag|matt_word|matt_tool|partner_id)=', u): out.append((p, 'store link with an affiliate parameter outside /ir/: ' + u[:120]))
    return out

def check(out=OUT, verbose=True):
    files = {os.path.join(r, x)[len(out):] for r, d, f in os.walk(out) for x in f}
    from vsite import lock
    files |= set(lock.get('files')) if lock.CI else set()   # media served from KV, not rebuilt in CI
    pages = [p for p in files if p.endswith('.html')]
    from vsite import afiliados
    IR = afiliados.links()
    def tgt(u):
        u = u.split('#')[0].split('?')[0]
        if u.startswith('/ir/'): return u if u[4:] in IR else None
        if u in ('', '/'): return '/index.html'
        for c in (u, u + '.html'):
            if c in files: return c
    ids = {p: set(re.findall(r'id="([^"]+)"', open(out + p).read())) for p in pages}
    broken = []; warn = []
    for p in pages:
        s = open(out + p).read(); text = re.sub('<[^>]+>', ' ', s).replace('Nenhuma marca paga por avaliação', '')
        dup = [k for k, v in collections.Counter(re.findall(r' id="([^"]+)"', s)).items() if v > 1]
        if dup: warn.append(('DUP', p, dup))
        for w in FORBIDDEN:
            m = re.search(w, text, re.I)
            if m: warn.append(('WORD', p, w, text[max(0, m.start() - 60):m.end() + 40].replace('\n', ' ')))
        urls = re.findall(r'(?:href|src|poster|data-src)="(/[^"]*)"', s) + [v.strip().split(' ')[0] for x in re.findall(r'srcset="([^"]*)"', s) for v in x.split(',')]
        for u in urls:
            t = tgt(u)
            if not t: broken.append((p, u))
            elif '#' in u and u.split('#', 1)[1] and t in ids and u.split('#', 1)[1] not in ids[t]: warn.append(('ANCHOR', p, u))
        for u in re.findall(r'href="#([^"]+)"', s):
            if u not in ids[p]: warn.append(('LOCALANCHOR', p, u))
        broken += affiliate_problems(p, s)
        body = page_body(s)
        kind = media_kind(body)
        n = len(NOTE_RE.findall(re.sub('<[^>]+>', ' ', body)))
        if kind and n != 1:
            broken.append((p, f'illustration note: expected 1 ({kind}), found {n}'))
        if not kind and n:
            broken.append((p, 'illustration note on a page with no generated media'))
        for cap in re.findall(r'<figcaption(?![^>]*chart)[^>]*>(.*?)</figcaption>', s, re.S):
            plain = re.sub('<[^>]+>', '', cap)
            if re.search(r'(?:^Ilustração\b|em ilustração|\bIlustração\.\s*$)', plain, re.I):
                broken.append((p, 'caption still tagged Ilustração: ' + re.sub(r'\s+', ' ', plain)[:90]))
        for alt in re.findall(r'\b(?:alt|aria-label)="([^"]*)"', s):
            a = alt.strip()
            if re.match(r'^Ilustração(?:\.|:|\s+de)\b', a, re.I) or re.search(r'\bIlustração\.\s*$', a, re.I):
                broken.append((p, 'alt/aria-label still tagged: ' + a[:90]))
        if re.search(r'hero__credit', s) and re.search(r'hero__credit[^>]*>\s*Ilustração', s, re.I):
            broken.append((p, 'hero still has a per-image Ilustração credit'))
    # House rule: the site never mentions AI, in any served text file (fatal).
    AI = re.compile(r'\b(IA|I\.A\.|intelig[êe]ncia artificial|artificial intelligence|gerad[oa]s? por (IA|computador))\b')
    for p in files:
        if os.path.splitext(p)[1] in ('.html', '.md', '.txt', '.xml', '.json') and os.path.exists(out + p):
            m = AI.search(re.sub('<[^>]+>', ' ', open(out + p, encoding='utf-8', errors='ignore').read()))
            if m: broken.append((p, 'AI mention: ' + m.group(0)))
    if verbose:
        for w in warn: print(*w)
        for b in broken: print('BROKEN', *b)
    print('check: pages', len(pages), 'broken', len(broken), 'warnings', len(warn))
    return broken, warn
