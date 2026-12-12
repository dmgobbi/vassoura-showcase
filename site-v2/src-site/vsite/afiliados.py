"""Affiliate links for /loja: one config (content/loja/programs.json), one product list (content/loja/produtos.json).

Port of the Mão de Ofertas playbook (server/monetize.ts, server/clean.ts):
  1. the buy link is always the merchant's own product page, never an aggregator or short link;
  2. third-party tracking and affiliate params are ALWAYS stripped first (utm_*, gclid, srsltid, partner_id, matt_*,
     tag/ascsubtag/linkId on Amazon...); an Amazon product page becomes https://www.amazon.com.br/dp/{ASIN};
  3. only then our public ID is applied: Amazon ?tag=, Mercado Livre matt_word/matt_tool, Magalu -> the Magazine Você
     storefront magazinevoce.com.br/<store>/<product path>.
The site never links a store directly: every card points to /ir/<id>, which the Worker answers with a 302 to
`links()[id]` and counts the click (deploy/worker.tpl.js). Unknown ids are a 404, so /ir/ is not an open redirect.
"""
import json, os, re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from vsite.config import SRC

DIR = os.path.join(SRC, 'content', 'loja')
CONFIG = json.load(open(os.path.join(DIR, 'programs.json'), encoding='utf-8'))
PROGRAMS = {p['id']: p for p in CONFIG['programs']}
AVISO = CONFIG['aviso']

TRACKING = re.compile(r'^(utm_\w+|gclid|gbraid|wbraid|fbclid|msclkid|srsltid|mc_\w+|_ga|yclid|igshid|source|ref_src)$', re.I)
THIRD_PARTY = re.compile(r'^(matt_tool|matt_word|partner_id|promoter_id|aff_[\w-]+|afsmartredirect|linkcode|invitationcode|spreadcode|spreadtype|aw_affid|awc|epic_affiliate|forceinapp)$', re.I)
SCOPED = [
    (('amazon.com.br', 'amazon.com'), re.compile(r'^(tag|ascsubtag|linkid|ref|ref_|camp|creative|creativeasin|hv\w+|social_share|lv|plpredirect|pd_rd_\w+|pf_rd_\w+|content-id|dib|dib_tag|qid|sr|sprefix|crid|keywords|_encoding|sp_csd|spia|starsleft|skiptwisterog|ufe|channelid|source|fplfs)$', re.I)),
    (('mercadolivre.com.br', 'mercadolivre.com'), re.compile(r'^(forceinapp|tracking_id|matt_\w+|ref)$', re.I)),
    (('magazineluiza.com.br', 'magalu.com', 'magalu.com.br', 'magazinevoce.com.br'), re.compile(r'^(partner_id|promoter_id)$', re.I)),
]
MAGALU_KEEP = {'seller_id', 'sku', 'sku_id', 'skuid', 'variant', 'variant_id', 'variation', 'variation_id', 'variante', 'voltage', 'voltagem', 'color', 'cor', 'model', 'modelo'}
MAGALU_PATH = re.compile(r'^/(?:(?P<slug>[^/]+)/)?p/(?P<sku>[a-z0-9]+)(?:/(?P<cat>[a-z0-9]+)(?:/(?P<sub>[a-z0-9]+))?)?/?$', re.I)
ASIN_PATH = re.compile(r'(?:^|/)(?:dp|gp/product|gp/aw/d)/([a-z0-9]{10})(?=[/?#]|$)', re.I)
SIGNED = re.compile(r'^(signature|sig|hmac|token|expires|x-amz-[\w-]+|_hash|hash|checksum)$', re.I)


def host_matches(host, suffix):
    return host == suffix or host.endswith('.' + suffix)


def store_of(url):
    """'amazon' | 'mercadolivre' | 'magalu' | None, by hostname."""
    try: host = (urlsplit(url).hostname or '').lower()
    except ValueError: return None
    for p in CONFIG['programs']:
        if any(host_matches(host, h) for h in p['hosts']): return p['id']
    return None


def blocked(url):
    host = (urlsplit(url).hostname or '').lower()
    return any(host_matches(host, h) for h in CONFIG['bloqueados'])


def is_third_party(name, host):
    if TRACKING.match(name) or THIRD_PARTY.match(name): return True
    return any(any(host_matches(host, h) for h in hs) and rx.match(name) for hs, rx in SCOPED)


def monetize(url):
    """Merchant product URL -> the same page with our public affiliate ID. Never invents an ID; unknown host = only cleaned."""
    parts = urlsplit(url)
    if parts.scheme not in ('http', 'https'): return url
    host = (parts.hostname or '').lower()
    store = store_of(url)
    q = parse_qsl(parts.query, keep_blank_values=True)
    signed = any(SIGNED.match(k) for k, _ in q)
    path = parts.path
    if store == 'magalu':
        p = PROGRAMS['magalu']
        raw = re.sub(r'^/[^/]+', '', path) if host_matches(host, 'magazinevoce.com.br') else path
        m = MAGALU_PATH.match(raw)
        if m and re.fullmatch(r'[a-z0-9][a-z0-9_-]*', p.get('store', ''), re.I):
            g = m.groupdict()
            prod = f'/{g["slug"]}/p/{g["sku"]}/{g["cat"]}/{g["sub"]}/' if g['slug'] and g['slug'].lower() != 'produto' and g['cat'] and g['sub'] else f'/p/{g["sku"]}/'
            keep = [(k, v) for k, v in q if k.lower() in MAGALU_KEEP]
            return urlunsplit(('https', 'www.magazinevoce.com.br', f'/{p["store"]}{prod}', urlencode(keep), ''))
    if not signed:
        q = [(k, v) for k, v in q if not is_third_party(k, host)]
    netloc = parts.netloc
    if store == 'amazon':
        m = ASIN_PATH.search(path)
        if m: netloc, path = 'www.amazon.com.br', '/dp/' + m.group(1).upper()
        q = [(k, v) for k, v in q if k != 'tag'] + [('tag', PROGRAMS['amazon']['tag'])]
    elif store == 'mercadolivre':
        p = PROGRAMS['mercadolivre']
        q = q + [('matt_word', p['matt_word']), ('matt_tool', p['matt_tool'])]
    return urlunsplit(('https', netloc, path, urlencode(q), ''))


def products():
    P = json.load(open(os.path.join(DIR, 'produtos.json'), encoding='utf-8'))
    seen = set()
    for p in P:
        if p['id'] in seen: raise SystemExit(f'loja: duplicate product id {p["id"]}')
        seen.add(p['id'])
        if not re.fullmatch(r'[a-z0-9-]{3,80}', p['id']): raise SystemExit(f'loja: bad id {p["id"]}')
        if blocked(p['url']) or not store_of(p['url']): raise SystemExit(f'loja: {p["id"]}: not a merchant product page: {p["url"]}')
        if store_of(p['url']) != p['loja']: raise SystemExit(f'loja: {p["id"]}: loja={p["loja"]} but the URL is {store_of(p["url"])}')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', p.get('visto') or ''): raise SystemExit(f'loja: {p["id"]}: no verification date')
        # store photos only where the program allows them: Mercado Livre listing pictures, as served by mlstatic.com.
        # Amazon images need its API (Associates IP License 2(b)); Magalu's program gives no image feed.
        if p.get('foto') and not (p['loja'] == 'mercadolivre' and re.fullmatch(r'https://http2\.mlstatic\.com/D_[A-Za-z0-9_-]+(-[a-z0-9-]+)?\.(webp|jpg)', p['foto'])):
            raise SystemExit(f'loja: {p["id"]}: foto only for Mercado Livre, hotlinked from http2.mlstatic.com: {p["foto"]}')
    return P


def links():
    """/ir/<id> -> monetized merchant URL (embedded in the Worker at deploy)."""
    return {p['id']: monetize(p['url']) for p in products()}
