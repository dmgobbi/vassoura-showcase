"""Writes the site to OUT: static assets, then each page (vsite/page.py), then the site-wide files (vsite/site_files.py)."""
import os, re, json, hashlib, shutil, collections
from vsite.config import ORIG, OUT, SRC, STATIC
from vsite.media import IMG, VIDS
from vsite import lock
from vsite.model import PAGES
from vsite.page import page_html, page_md
from vsite.site_files import site_files

MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']

class PageDates:
    """Honest per-page dates: src-site/dates.json keeps a hash of each page's content; the date changes only when it does."""
    PATH = os.path.join(SRC, 'dates.json')
    def __init__(self):
        import datetime, zoneinfo
        self.today = datetime.datetime.now(zoneinfo.ZoneInfo('America/Sao_Paulo')).date().isoformat()
        self.d = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}
        self.changed = []
    def apply(self, p):
        norm = re.sub(r'[Aa]tualizad[oa] em <time datetime="[^"]*">[^<]*</time>', '', p['main'])
        h = hashlib.sha256((p['title'] + '\n' + p['desc'] + '\n' + norm).encode()).hexdigest()[:16]
        e = self.d.get(p['path'])
        if not e or e['h'] != h:
            e = {'h': h, 'date': self.today}; self.d[p['path']] = e; self.changed.append(p['path'])
        dt = e['date']; y, m, dd = dt.split('-'); br = f'{int(dd)} de {MESES[int(m) - 1]} de {y}'
        p['main'] = re.sub(r'([Aa]tualizad[oa] em )<time datetime="[^"]*">[^<]*</time>', lambda m_: f'{m_.group(1)}<time datetime="{dt}">{br}</time>', p['main'])
        p['date'] = dt
        if p.get('published', dt) > dt: p['published'] = dt
    def save(self):
        if self.changed and os.environ.get('GITHUB_ACTIONS'):
            raise SystemExit(f'dates.json is out of date for {len(self.changed)} page(s) {self.changed[:5]}: run the build locally and commit src-site/dates.json')
        json.dump(dict(sorted(self.d.items())), open(self.PATH, 'w'), ensure_ascii=False, indent=0)

def strip_ilus_tag(t):
    """Remove the repetitive per-image 'Ilustração' tag from a caption or alt; keep useful wording."""
    t = (t or '').strip()
    if not t:
        return t
    t = re.sub(r'em ilustração de quadrinho', 'em estilo de quadrinho', t, flags=re.I)
    t = re.sub(r'\.\s*Ilustração:\s*', '. ', t, flags=re.I)
    t = re.sub(r'\.\s*Ilustração\.\s*', '. ', t, flags=re.I)
    t = re.sub(r'^Ilustração\s*[—–-]\s*', '', t, flags=re.I)
    t = re.sub(r'^Ilustração,\s*', '', t, flags=re.I)
    t = re.sub(r'^Ilustração:\s*', '', t, flags=re.I)
    def _art(m):
        w = m.group(1)
        return w[0].upper() + w[1:] + ' '
    t = re.sub(r'^Ilustração de (uma|um|umas|uns)\s+', _art, t, flags=re.I)
    t = re.sub(r'^Ilustração de\s+', '', t, flags=re.I)
    t = re.sub(r',?\s*em ilustração\.?\s*$', '.', t, flags=re.I)
    t = re.sub(r'\s+Ilustração\.\s*$', '', t, flags=re.I)
    t = re.sub(r'^Ilustração\.$', '', t, flags=re.I)
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\.{2,}', '.', t)
    t = re.sub(r'\.\s+([a-zà-ý])', lambda m: '. ' + m.group(1).upper(), t)
    if t and t[0].islower():
        t = t[0].upper() + t[1:]
    return t

def annotate_ilus(h, extra=''):
    """Strip per-image illustration tags. Return (html, footer_note) so pages with generated media
    get one quiet disclosure in the footer, not a band at the end of <main>."""
    from vsite.check import media_kind, note_for, NOTE_RE
    def cap(m):
        inner = m.group(2)
        plain = re.sub('<[^>]+>', '', inner)
        new = strip_ilus_tag(plain)
        if new == plain:
            return m.group(0)
        if '<' in inner and plain in inner:
            inner = inner.replace(plain, new, 1)
        else:
            inner = new
        return m.group(1) + inner + m.group(3)
    h = re.sub(r'(<figcaption(?![^>]*chart)[^>]*>)(.*?)(</figcaption>)', cap, h, flags=re.S)
    def attr(m):
        return m.group(1) + strip_ilus_tag(m.group(2)) + m.group(3)
    h = re.sub(r'\b((?:alt|aria-label)=")([^"]*)(")', attr, h)
    h = re.sub(r'\s*<p class="hero__credit">\s*Ilustração\s*</p>', '', h)
    kind = media_kind(h + extra)
    if not kind:
        return h, ''
    if NOTE_RE.search(re.sub('<[^>]+>', ' ', h)):
        return h, ''
    return h, note_for(kind)

def minify_js(src):
    """Whitespace-only minifier for our own hand-written JS: drops comments and indentation, and spaces next to
    punctuation outside string literals. Our files use no regex literals or template strings (checked here)."""
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    lines = [l.strip() for l in src.split('\n')]
    src = '\n'.join(l for l in lines if l and not l.startswith('//'))
    if '`' in src: raise SystemExit('minify_js: template literals are not supported')
    P = '=,(){}[];:+-*/<>!&|?'
    out = []; i = 0; n = len(src)
    while i < n:
        c = src[i]
        if c in '\'"':
            j = i + 1
            while src[j] != c: j += 2 if src[j] == '\\' else 1
            out.append(src[i:j + 1]); i = j + 1; continue
        if c == '/' and src[i + 1:i + 2] == '/':
            while i < n and src[i] != '\n': i += 1
            continue
        if c == ' ':
            a = out[-1][-1] if out else ''; b = src[i + 1] if i + 1 < n else ''
            if (a in P or b in P) and not (a == b == '+' or a == b == '-'): i += 1; continue
        out.append(c); i += 1
    return ''.join(out)

def minify_js_into(src_path, out_path):
    js = minify_js(open(src_path, encoding='utf-8').read())
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(js)
    return hashlib.sha256(js.encode()).hexdigest()[:8]

Assets = collections.namedtuple('Assets', 'css chao viva chrome graf busca inter')


def write_assets():
    """Copy static files, fonts and icons; write the CSS and our minified JS. Returns the tags pages link to."""
    if os.path.isdir(STATIC): shutil.copytree(STATIC, OUT, dirs_exist_ok=True)
    os.makedirs(f'{OUT}/assets', exist_ok=True)
    for f in os.listdir(f'{ORIG}/assets'):
        if f.endswith('.woff2'): shutil.copy(f'{ORIG}/assets/{f}', f'{OUT}/assets/{f}')
    for f in ('favicon.svg', 'favicon-48.png', 'apple-touch-icon.png'): shutil.copy(f'{ORIG}/{f}', f'{OUT}/{f}')
    css = open(f'{ORIG}/assets/site.CAMdfB-K.css').read() + '\n' + open(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'extra.css')).read() + '\n' + open(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'loja.css')).read()
    ch = hashlib.sha256(css.encode()).hexdigest()[:10]
    for f in os.listdir(f'{OUT}/assets'):
        if f.startswith('site.') and f.endswith('.css'): os.remove(f'{OUT}/assets/{f}')
    CSSNAME = f'/assets/site.{ch}.css'; open(OUT + CSSNAME, 'w').write(css)

    # the floor (static/js/chao.js) is DISABLED site-wide since 2026-11-29: on phones it fought touch scrolling
    # and the browser UI. The file stays in the repo, unused; see docs/adr/0004 (addendum).
    CHAO = ''
    # a vassoura viva: the ambient broom on every page (static/js/vassoura-viva.js, docs/adr/0005); shipped minified,
    # versioned by content hash
    VIVA = minify_js_into(os.path.join(STATIC, 'js', 'vassoura-viva.js'), f'{OUT}/js/vassoura-viva.js')
    VIVA = f'<script src="/js/vassoura-viva.js?v={VIVA}" defer></script>'
    CHROME = minify_js_into(os.path.join(STATIC, 'js', 'chrome.js'), f'{OUT}/js/chrome.js')
    CHROME = f'<script src="/js/chrome.js?v={CHROME}" defer></script>'
    # charts: tap/hover tooltips and a sort toggle (static/js/graficos.js), only on pages that have a chart
    GRAF = minify_js_into(os.path.join(STATIC, 'js', 'graficos.js'), f'{OUT}/js/graficos.js')
    GRAF = f'<script src="/js/graficos.js?v={GRAF}" defer></script>'
    # home search (static/js/busca.js): synonyms, typos, visual cards; only on /
    BUSCA = minify_js_into(os.path.join(STATIC, 'js', 'busca.js'), f'{OUT}/js/busca.js')
    BUSCA = f'<script src="/js/busca.js?v={BUSCA}" defer></script>'
    # compare / floor picker / list filter (static/js/interativos.js), only on pages with one of those blocks
    INTER = minify_js_into(os.path.join(STATIC, 'js', 'interativos.js'), f'{OUT}/js/interativos.js')
    INTER = f'<script src="/js/interativos.js?v={INTER}" defer></script>'
    return Assets(css=CSSNAME, chao=CHAO, viva=VIVA, chrome=CHROME, graf=GRAF, busca=BUSCA, inter=INTER)


def write_site():
    assets = write_assets()
    # ---- write pages
    SITEMAP = {}; MDS = {}
    dates = PageDates()
    for p in PAGES:
        p['main'], p['ilus_note'] = annotate_ilus(p['main'], p.get('scripts', ''))
        dates.apply(p)
        out, og = page_html(p, assets)
        f = f'{OUT}/index.html' if p['path'] == '/' else f'{OUT}{p["path"]}.html'
        os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(out)
        md = page_md(p); mdf = f'{OUT}/index.md' if p['path'] == '/' else f'{OUT}{p["path"]}.md'
        open(mdf, 'w', encoding='utf-8').write(md); MDS[p['path']] = md
        imgs = sorted(set(re.findall(r'<img src="/img/([a-z0-9-]+)-\d+\.webp"', p['main'])))
        SITEMAP[p['path']] = imgs

    site_files(PAGES, MDS, SITEMAP, assets)
    from vsite.audio import AUDIO
    from vsite.reels import REEL_META
    lock.write(IMG, VIDS, AUDIO, REEL_META)
    dates.save()
    print('rendered', len(PAGES), 'pages')
